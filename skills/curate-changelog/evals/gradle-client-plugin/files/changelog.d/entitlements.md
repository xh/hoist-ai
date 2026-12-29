### Breaking Changes

* Renamed `AcmeAccessService` to `EntitlementService`, because the old name was often confused with
  the directory service. Apps must update their injected services.
* Renamed `AcmeAccessService.hasAccess` to `EntitlementService.canAccess`.

### New Features

* Added `EntitlementService.listResources`, which queries the Acme entitlement API with a page size
  of 500 and caches the result for 300 seconds, as before.
