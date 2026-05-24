# Research: sources/gaming/wine/dlls/wldap32/tests/Makefile.in

Source group: `group-019812-e21b1bce0ce9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/wldap32/tests/Makefile.in`

**Purpose**  
Build definition for `wldap32` test DLL in Wine’s test framework.

**Important symbols/configuration**  
- `TESTDLL = wldap32.dll`: associates tests with the `wldap32` module.  
- `IMPORTS = crypt32 wldap32 netapi32`: links test binary against certificate, LDAP, and NetAPI functionality used by tests.  
- `SOURCES = ber.c parse.c`: two test units compiled into this test target.

**Dependencies**  
- Wine test build system conventions (`TESTDLL`, `IMPORTS`, `SOURCES` variables).  
- Runtime dependencies implied by imported DLLs.

**Integration role**  
- Entry point for compiling and linking LDAP/BER API conformance tests into Wine’s automated test suite.

**Risks**  
- Minimal build-level risk; failures mostly come from runtime/network assumptions in source files, not this Makefile.

**Study notes**  
- Keep `IMPORTS` aligned with APIs used in `parse.c` (notably cert and NetAPI paths).


## FILE: `sources/gaming/wine/dlls/wldap32/tests/ber.c`

**Purpose**  
Validates BER encode/decode behavior exposed via WinLDAP/WinBER wrappers.

**Important symbols/configuration**  
- `test_ber_printf()`:
  - Verifies `ber_alloc_t(0)` fails and `ber_alloc_t(LBER_USE_DER)` succeeds.
  - Encodes `"{i}"` with `-1`, flattens via `ber_flatten`, checks expected DER bytes/length.
- `test_ber_scanf()`:
  - Initializes from a fixed BER blob and decodes integer with `ber_scanf`.
- `START_TEST(ber)`: runs both tests.
- `todo_wine` markers indicate known Wine/Windows behavior gaps (expected currently failing assertions).

**Dependencies**  
- `winldap.h`, `winber.h` BER/LDAP APIs.
- `wine/test.h` assertion macros (`ok`, `todo_wine`).

**Integration role**  
- Low-level regression coverage for BER serialization/parsing correctness, foundational for LDAP message handling.

**Risks**  
- Hardcoded expected byte layout can break if implementation changes encoding details while still remaining interoperable.
- Assumes specific integer encoding width/sign behavior for `-1`.

**Study notes**  
- `todo_wine` assertions are key parity targets; compare against native Windows outputs when updating BER internals.


## FILE: `sources/gaming/wine/dlls/wldap32/tests/parse.c`

**Purpose**  
Broad API-behavior test suite for LDAP parsing, options, bind/search flows, CRUD-like calls, controls, paging, SSL, and environment-dependent directory discovery.

**Important symbols/configuration**  
- Compatibility defines:
  - `LDAP_AUTH_SIMPLE` and `LDAP_OPT_SERVER_CONTROLS` guarded for header variance.
- Core test clusters:
  - `test_ldap_parse_sort_control`: sort control creation/search/result parsing and control-not-found paths.
  - `test_ldap_search_extW`, `test_opt_referrals`, `test_opt_protocol_version`: search/options semantics.
  - `test_ldap_bind_sA`: SSL init/connect/bind expectations on `db.debian.org`.
  - `test_ldap_add`, `test_ldap_modify`, `test_ldap_compare`, `test_ldap_delete`: parameter validation and return-code contracts across async/sync/ext variants.
  - `test_ldap_server_control`: unsupported server control handling.
  - `test_ldap_paged_search`: page API, entry counting, attribute iteration.
  - `test_opt_ssl`, `test_opt_server_certificate`, `verify_certificate`: SSL option interactions and cert callback behavior.
  - `test_opt_auto_reconnect`, `test_ldap_host_name`, `test_ldap_search_dc`: option semantics and AD/domain-controller-based local search.
- `START_TEST(parse)` orchestrates execution order and shared `LDAP *ld` session for grouped tests.

**Dependencies**  
- LDAP/BER APIs: `winldap.h`, `winber.h`.
- Domain discovery: `dsgetdc.h`, `lmcons.h`, `lmapibuf.h` (`DsGetDcNameW`, `NetApiBufferFree`).
- Crypto cert context handling (`CERT_CONTEXT`, `CertFreeCertificateContext`), matching Makefile import of `crypt32`.
- External LDAP servers and network reachability, especially `db.debian.org:389/636`.

**Integration role**  
- High-value behavioral contract suite for `wldap32`, especially Windows return-code parity and option semantics.
- Exercises cross-DLL integration (`wldap32` + `crypt32` + `netapi32`) under realistic call patterns.

**Risks**  
- Flaky/environment-dependent behavior:
  - External network/server availability and server-side policy drift.
  - Local machine AD domain membership requirements in `test_ldap_search_dc`.
- Numerous `todo_wine` expectations indicate known parity gaps; test outcomes may differ from native.
- Tests rely heavily on exact return codes; backend/server changes can cause fragile failures.
- `verify_certificate` intentionally rejects certs; useful for negative-path coverage but can mask other TLS issues if over-relied on.

**Study notes**  
- Separate “pure API contract” tests from “live server integration” tests when diagnosing CI instability.
- Track `todo_wine` sites as prioritized compatibility debt.
- If expanding coverage, add deterministic local/mock LDAP scenarios to reduce dependency on public infrastructure.

