#!/usr/bin/env python3
"""Run the eval cases of one or more skills with `claude plugin eval`, with Hoist Docs connected.

Apps supply the Hoist Docs server, so the plugin does not declare it, and a plain
`claude plugin eval .` has no Hoist Docs tools. It also runs every skill's cases at once. This
script builds a copy of the plugin in .eval-workspace/ that holds the chosen cases and declares
the server, then runs the evals there.

Each run uses your own Claude credential and costs money. The runner prints the cost.

Run from the repo root:
  python3 .github/scripts/run-evals.py <skill> [<skill> ...] [options]
  python3 .github/scripts/run-evals.py --all
  python3 .github/scripts/run-evals.py using-hoist-reference --case service-caching --runs 3

Needs `claude`, Node and npm. The first run downloads Hoist Docs and the indexes of the newest
hoist-react and hoist-core releases. Use --refresh to get newer ones.
"""

import argparse
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import time
import urllib.request
from fnmatch import fnmatch
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WORK = ROOT / '.eval-workspace'
DOCS = WORK / 'hoist-docs'
INDEXES = DOCS / 'indexes'
SERVER = DOCS / 'node_modules/@xh/hoist-docs/bin/hoist-docs.mjs'
MAVEN = 'https://repo1.maven.org/maven2/io/xh/hoist-core'


def fetch(url):
    with urllib.request.urlopen(url, timeout=60) as response:
        return response.read()


def install_hoist_docs():
    """Install the server, and the index that each library ships with its newest release."""
    print('Downloading Hoist Docs and its indexes ...')
    shutil.rmtree(DOCS, ignore_errors=True)
    INDEXES.mkdir(parents=True)
    (DOCS / 'package.json').write_text('{"private": true}\n')
    subprocess.run(
        ['npm', 'install', '--no-audit', '--no-fund', '--loglevel=error', '@xh/hoist-docs'],
        cwd=DOCS,
        check=True,
    )

    meta = json.loads(fetch('https://registry.npmjs.org/@xh/hoist/latest'))
    with tarfile.open(fileobj=io.BytesIO(fetch(meta['dist']['tarball']))) as tar:
        package = json.load(tar.extractfile('package/package.json'))
        index = tar.extractfile('package/' + package['hoistDocs']['index']).read()
    (INDEXES / f'react-{meta["version"]}.json.gz').write_bytes(index)

    version = re.search(r'<release>(.+?)</release>', fetch(f'{MAVEN}/maven-metadata.xml').decode())[1]
    index = fetch(f'{MAVEN}/{version}/hoist-core-{version}-docs-index.json.gz')
    (INDEXES / f'core-{version}.json.gz').write_bytes(index)


def hoist_docs_command():
    return [shutil.which('node'), str(SERVER), '--index-dir', str(INDEXES)]


def hoist_docs_tools():
    """Ask the server for its tool names. The runner does not accept a wildcard for MCP tools."""
    hello = {'protocolVersion': '2025-06-18', 'capabilities': {}, 'clientInfo': {'name': 'run-evals', 'version': '1'}}
    with subprocess.Popen(
        hoist_docs_command(),
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        text=True,
    ) as server:
        def send(message):
            server.stdin.write(json.dumps({'jsonrpc': '2.0', **message}) + '\n')
            server.stdin.flush()

        send({'id': 1, 'method': 'initialize', 'params': hello})
        for line in server.stdout:
            reply = json.loads(line)
            if reply.get('id') == 1:
                send({'method': 'notifications/initialized'})
                send({'id': 2, 'method': 'tools/list'})
            elif reply.get('id') == 2:
                server.terminate()
                return [tool['name'] for tool in reply['result']['tools']]
    sys.exit('ERROR: Hoist Docs did not start. Run again with --refresh.')


def build_plugin(plugin, cases):
    """Copy the plugin with only the chosen cases, in evals/ where the runner looks for them."""
    shutil.copytree(ROOT / '.claude-plugin', plugin / '.claude-plugin')
    shutil.copytree(ROOT / 'skills', plugin / 'skills', ignore=shutil.ignore_patterns('evals', '*-workspace'))
    for case in cases:
        shutil.copytree(case, plugin / 'evals' / case.name)
    command, *args = hoist_docs_command()
    config = {'mcpServers': {'hoist-docs': {'type': 'stdio', 'command': command, 'args': args}}}
    (plugin / '.mcp.json').write_text(json.dumps(config, indent=2) + '\n')


def main():
    available = sorted({case.parents[2].name for case in ROOT.glob('skills/*/evals/*/case.yaml')})

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('skills', nargs='*', metavar='skill', help=', '.join(available))
    parser.add_argument('--all', action='store_true', help='run every skill')
    parser.add_argument('--case', action='append', metavar='GLOB', help='run only the cases that match. Repeat for more')
    parser.add_argument('--runs', default='1', help='runs per case (default 1)')
    parser.add_argument('--concurrency', default='4', help='agent runs at once, 1 to 8 (default 4)')
    parser.add_argument('--keep-temp', action='store_true', help='keep the sandbox folders, for debugging')
    parser.add_argument('--refresh', action='store_true', help='download Hoist Docs and its indexes again')
    args = parser.parse_args()

    skills = available if args.all else args.skills
    unknown = set(skills) - set(available)
    if not skills or unknown:
        parser.error(f'name one or more of these skills, or pass --all: {", ".join(available)}')

    cases = [
        case.parent
        for skill in dict.fromkeys(skills)
        for case in sorted(ROOT.glob(f'skills/{skill}/evals/*/case.yaml'))
        if not args.case or any(fnmatch(case.parent.name, glob) for glob in args.case)
    ]
    if not cases:
        parser.error('no case matches --case')

    if args.refresh or not SERVER.exists() or len(list(INDEXES.glob('*.json.gz'))) < 2:
        install_hoist_docs()
    # A folder per run, so that two runs at once do not overwrite each other.
    run = WORK / 'runs' / f'{time.strftime("%Y%m%d-%H%M%S")}-{os.getpid()}'
    plugin = run / 'plugin'
    build_plugin(plugin, cases)
    tools = [f'mcp__plugin_xh_hoist-docs__{name}' for name in hoist_docs_tools()]

    command = [
        'claude', 'plugin', 'eval', str(plugin),
        '--trust-plugin', '--scaffold', '--mocks', 'off', '--ablation', 'none', '--no-publish',
        '--runs', args.runs, '--concurrency', args.concurrency,
        '--output-dir', str(run), '--report', str(run / 'report.html'),
    ]
    if args.keep_temp:
        command += ['--keep-temp']
    command += ['--allow-tools', 'Bash', 'Write', 'Edit', *tools]
    code = subprocess.run(command, cwd=run).returncode
    shutil.rmtree(plugin)
    sys.exit(code)


if __name__ == '__main__':
    main()
