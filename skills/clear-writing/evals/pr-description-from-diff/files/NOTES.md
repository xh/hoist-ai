Branch notes: the trade source takes 8 to 12 seconds per desk under load, and the blotter calls it
on every refresh. This change caches trades per desk on the server for a configurable number of
minutes, shared across the cluster. It needs the replicated cache fix in hoist-core 45.1, which is
not released yet. To test, run against a local hoist-core checkout on the `cache-replicate-fix`
branch, open the blotter, refresh twice, and confirm the second refresh is fast.
