### Bug Fixes

* Fixed `AcmeUserService.syncUsers` failing when a user had no email. The null check ran after the
  call to `toLowerCase()`.
