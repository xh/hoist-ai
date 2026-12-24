# Caching

## Overview

The `TradeService` leverages a robust, cluster-aware cache in order to facilitate fast access to trades — without it, every blotter refresh would hit the trade source, which is slow under load.

## Configuration

The cache TTL is controlled by the `cacheTtlMins` config. It should be noted that changes to this value are picked up by the service on the next cache expiry; a restart is not required.

## Clearing the cache

Admins can clear the cache from the Admin Console. When the Clear Caches button has been clicked by an admin, `clearCaches()` is called on every instance in the cluster (this happens via the cluster messaging layer, which you don't need to worry about).

## Gotchas

The trade source must be reachable at startup. If it is not, the service logs an error and retries every minute.
