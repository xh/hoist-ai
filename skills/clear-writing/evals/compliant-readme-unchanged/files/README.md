# Reports

The reports module builds the daily position and P&L reports and serves them to the client.

## Use it

1. Start the app with `xh-server start`.
2. Open the Reports tab.
3. Pick a date and a report, then click Run.

A report with more rows than the `reportsMaxRows` config stops early and shows a warning. The
default is 50000.

## Admin tasks

Users with the `REPORTS_ADMIN` role can rerun a report for a past date and clear the report cache.
A job builds the reports for the previous business day every night at 2am.

## Dependencies

The module reads positions from the risk database and prices from the market data service. If
either source is down, the report shows the last good values and marks them as stale.
