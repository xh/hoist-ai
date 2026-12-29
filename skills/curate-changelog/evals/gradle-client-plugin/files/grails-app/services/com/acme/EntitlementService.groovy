package com.acme

import io.xh.hoist.BaseService

class EntitlementService extends BaseService {

    boolean canAccess(String username, String resource) {
        return true
    }

    List<String> listResources(String username) {
        return []
    }
}
