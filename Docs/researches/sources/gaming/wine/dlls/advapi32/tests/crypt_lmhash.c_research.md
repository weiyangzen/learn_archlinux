# Research: sources/gaming/wine/dlls/advapi32/tests/crypt_lmhash.c

Source group: `group-018426-45bb233c7868`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/advapi32/tests/Makefile.in`
- **Purpose:** Build manifest for `advapi32` Wine tests.
- **Important symbols/config:** `TESTDLL = advapi32.dll`; `IMPORTS = advapi32 user32`; `SOURCES` enumerates credential, crypto, eventlog, LSA, perf, registry/security/service test units plus `rsrc.rc`.
- **Dependencies:** Wine test build system + imported DLLs.
- **Integration role:** Defines the test matrix compiled into the advapi32 test module.
- **Risks:** Missing source entry silently drops coverage; import list constrains link/runtime expectations.
- **Study notes:** Use as the index for navigating coverage breadth and missing test areas.

## `sources/gaming/wine/dlls/advapi32/tests/cred.c`
- **Purpose:** Validates Credential Manager APIs (read/write/delete/enumerate/domain creds/marshal/unmarshal/classification).
- **Important symbols/config:** Dynamic API pointers (`pCred*`), test targets (`TEST_TARGET_NAME*`), `TEST_PASSWORD`, helper `check_blob()`, scenario functions (`test_generic`, `test_domain_password`, marshal/unmarshal suites).
- **Dependencies:** `advapi32` credential exports, `wincred.h`, Wine test macros (`ok`, `todo_wine`, `broken`, `skip`).
- **Integration role:** Encodes expected Windows-compatible error codes, persistence behavior, and marshaled credential string formats.
- **Risks:** Heavily environment/session dependent (`ERROR_NO_SUCH_LOGON_SESSION`, policy-disabled cred types), version-specific result branching, intentionally skipped crash cases (`if(0)`).
- **Study notes:** Marshaling test vectors are strong regression anchors; persistence gating via `CredGetSessionTypes` is key to avoid false failures.

## `sources/gaming/wine/dlls/advapi32/tests/crypt.c`
- **Purpose:** Broad CryptoAPI conformance suite (context/provider lifecycle, invalid usage, provider enumeration/defaults, key import behavior, RNG/signature edge cases).
- **Important symbols/config:** Keyset names (`wine_test_keyset`, `wine_test_bad_keyset`), provider constants (`MS_DEF_PROV_A`, `PROV_RSA_FULL`, `NON_DEF_PROV_TYPE`), dynamic pointers (`pCrypt*`, `pSystemFunction036`), setup/teardown (`init_environment`, `clean_up_environment`).
- **Dependencies:** `advapi32` crypto exports + registry (`winreg.h`) for provider/type/default-provider checks.
- **Integration role:** Acts as compatibility contract for many real-world misuse paths (explicitly documented app behaviors), plus provider registry interaction semantics.
- **Risks:** Touches persistent key containers and machine-level provider settings; some tests require admin rights and can fail under virtualization/policy; many OS-version branches (`broken`, `win_skip`).
- **Study notes:** `test_incorrect_api_usage()` and `test_rc2_keylen()` are high-value for app-compat regressions; registry helper functions reflect expected Windows registry schema.

## `sources/gaming/wine/dlls/advapi32/tests/crypt_lmhash.c`
- **Purpose:** Tests undocumented/legacy `SystemFunction00x` crypt helpers (LM/NTLM-style transforms, DES block helpers, memcmp-like helpers).
- **Important symbols/config:** Function pointer table for `SystemFunction001..032`; `ustring` struct; fixed known-answer vectors (`des_plaintext`, `des_ciphertext`, challenge/response data).
- **Dependencies:** `advapi32` ordinal/name exports, NTSTATUS conventions (`ntstatus.h`), Winternl-compatible structures.
- **Integration role:** Preserves behavior of legacy auth/crypto primitives heavily relied on by older protocols/apps.
- **Risks:** Many null-arg tests are disabled due to native crashes; undocumented APIs can vary subtly across Windows versions.
- **Study notes:** Repeated encrypt/decrypt function families (012–023, 024–027) are useful for mapping alias/equivalence behavior.

## `sources/gaming/wine/dlls/advapi32/tests/crypt_md4.c`
- **Purpose:** Verifies MD4 context API and related system hash wrappers.
- **Important symbols/config:** Local `MD4_CTX` layout, function pointers (`MD4Init/Update/Final`, `SystemFunction007/010/011`), `ctxcmp` using `FIELD_OFFSET`.
- **Dependencies:** `advapi32` exports + NTSTATUS-style return checks.
- **Integration role:** Ensures internal state transitions and final digest outputs match Windows behavior.
- **Risks:** Assumes specific context memory layout; layout drift would invalidate state-comparison tests.
- **Study notes:** Includes both state-step checks (after each update) and final known-answer digest validation.

## `sources/gaming/wine/dlls/advapi32/tests/crypt_md5.c`
- **Purpose:** MD5 context regression tests for init/update/final semantics.
- **Important symbols/config:** Local `MD5_CTX`, function pointers loaded at runtime, expected intermediate contexts and final digest.
- **Dependencies:** `advapi32` MD5 exports.
- **Integration role:** Guards ABI/algorithm compatibility of legacy MD5 entrypoints in advapi32.
- **Risks:** Same struct-layout sensitivity as MD4 tests.
- **Study notes:** Minimal but high-signal: validates both internal state snapshots and output digest.

## `sources/gaming/wine/dlls/advapi32/tests/crypt_sha.c`
- **Purpose:** Tests SHA-1 style `A_SHAInit/A_SHAUpdate/A_SHAFinal` path.
- **Important symbols/config:** `SHA_CTX` definition, doubled message update pattern, expected final 5-word digest.
- **Dependencies:** `advapi32` SHA exports loaded via `GetProcAddress`.
- **Integration role:** Confirms classic SHA helper behavior used by legacy components.
- **Risks:** Context struct is partially opaque (`Unknown[6]`), so behavioral coverage is output-focused.
- **Study notes:** Good baseline test for hash stability with repeated updates.

## `sources/gaming/wine/dlls/advapi32/tests/eventlog.c`
- **Purpose:** Extensive Event Log API coverage: parameter validation, open/read/count/backup/clear semantics, custom log/source lifecycle, ETW entrypoints, trace session start behavior.
- **Important symbols/config:** Dynamic pointers (`GetEventLogInformation`, `EventRegister/WriteString/Unregister`, WOW64 FS redirection helpers), custom log constants (`eventlogname = "Wine"`), `read_write[]` scripted event matrix.
- **Dependencies:** `advapi32`, `kernel32`, registry (`HKLM\\...\\Services\\Eventlog`), filesystem, eventlog service/RPC availability, optional admin privileges.
- **Integration role:** Core behavioral reference for Wine’s eventlog service emulation, including record structure checks and version-specific quirks.
- **Risks:** High side effects (writes/clears logs, creates registry keys, schedules log file deletion at reboot), privilege-sensitive operations, many `todo_wine`/version branches.
- **Study notes:** `test_readwrite()` + `test_eventlog_start()` are the deepest semantic checks; `test_start_trace()` covers ETW control-plane validation.

## `sources/gaming/wine/dlls/advapi32/tests/lsa.c`
- **Purpose:** LSA policy/query/lookup API compatibility tests.
- **Important symbols/config:** `LsaOpenPolicy` access fallback logic; tests for `LsaQueryInformationPolicy`, `LsaLookupNames2`, `LsaLookupSids`, `LsaLookupPrivilegeName`, dynamic `LsaGetUserName`; helper `check_unicode_string`.
- **Dependencies:** `advapi32` LSA APIs, token APIs, SID conversion/account lookup, locale/language APIs.
- **Integration role:** Validates name↔SID translation, domain data retrieval, privilege-name lookup, and user/domain identity retrieval semantics.
- **Risks:** Locale-sensitive expectations (explicit English gating for some name tests), privilege-dependent policy queries, machine/domain topology differences.
- **Study notes:** Translation behavior for well-known SIDs across UI languages is explicitly modeled; unknown SID mapping behavior is clearly asserted.

## `sources/gaming/wine/dlls/advapi32/tests/perf.c`
- **Purpose:** Tests Perflib provider APIs and query APIs (provider lifecycle, counterset definitions, instance/counter updates, query timestamp/header semantics).
- **Important symbols/config:** Runtime pointers (`PerfOpenQueryHandle`, `PerfAddCounters`, `PerfQueryCounterData`, `PerfCloseQueryHandle`), provider init tests (`PerfStartProvider/Ex`, `PerfSetCounterSetInfo`), counter templates (`BY_REFERENCE`, DWORD vs LARGE).
- **Dependencies:** `advapi32` perflib exports, timing APIs (`QueryPerformanceCounter`, `NtQuerySystemTime`), performance data structures (`perflib.h`, `winperf.h`).
- **Integration role:** Defines expected API contract for custom performance providers and consumer queries.
- **Risks:** Handle semantics are non-kernel-object/pointer-like; strict type rules for counter setters; provider callback unexpected invocation flagged as failure.
- **Study notes:** Strong negative testing around parameter validation and counter-type mismatch; timestamp checks in `test_perf_counters()` validate metadata coherence.

