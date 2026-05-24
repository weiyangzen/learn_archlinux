# Research: sources/base-system/glibc/nss/tst-nss-malloc-failure-getlogin_r.c

Source group: `group-002489-64f386d647d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/nss/test-netdb.c`
- **Purpose:** Broad smoke test for legacy netdb/NSS lookups across `services`, `hosts`, `networks`, and `protocols`.
- **Key symbols/config:** `test_services`, `test_hosts`, `test_network`, `test_protocols`; `setdb` helper uses `__nss_configure_lookup`; global `error_count`.
- **Dependencies:** libc netdb APIs (`gethostby*`, `getservby*`, `getnetby*`, `getproto*`), `support/test-driver.c`.
- **Integration role:** Validates basic resolver/database behavior against host-backed NSS data and prints diagnostic records.
- **Risks/study notes:** Environment-sensitive (actual `/etc/*` contents and NSS config), uses non-reentrant legacy APIs, mostly “visible errors” not strict assertions.

### `sources/base-system/glibc/nss/test-rpcent.c`
- **Purpose:** RPC database counterpart of `test-netdb.c` for `getrpcent` APIs.
- **Key symbols/config:** `output_rpcent`, `test_rpc`, `do_test`; checks `getrpcbyname`, `getrpcbynumber`, enumeration.
- **Dependencies:** `<rpc/netdb.h>`, `../test-skeleton.c`.
- **Integration role:** Keeps SunRPC NSS path covered where SunRPC is built.
- **Risks/study notes:** Compiled conditionally by build config; typo in output label (`getrpcyname`) is cosmetic.

### `sources/base-system/glibc/nss/testgrp.c`
- **Purpose:** Simple runtime probe of passwd/group lookup for current user.
- **Key symbols/config:** `main`, `getuid`, `getpwuid`, `getgrgid`, member iteration.
- **Dependencies:** POSIX passwd/group APIs.
- **Integration role:** Minimal end-to-end NSS sanity binary.
- **Risks/study notes:** Not hermetic; output depends on host account/group state.

### `sources/base-system/glibc/nss/tst-cancel-getpwuid_r.c`
- **Purpose:** Regression for cancellation safety/lock consistency in `getpwuid_r`.
- **Key symbols/config:** worker thread loop, semaphore handoff (`started`), `pthread_cancel`, post-cancel `getpwuid_r` check; `__nss_configure_lookup("passwd","files")`.
- **Dependencies:** pthreads, semaphores, NSS internal config API, `support/test-driver.c`.
- **Integration role:** Verifies cancellation does not leave internal NSS state locked.
- **Risks/study notes:** Timing-sensitive by design; explicit `pthread_testcancel` bounds runtime.

### `sources/base-system/glibc/nss/tst-default-domain.c`
- **Purpose:** Tests `__nss_get_default_domain` behavior and caching.
- **Key symbols/config:** network/UTS namespace setup, `setdomainname/getdomainname`, repeated `__nss_get_default_domain`.
- **Dependencies:** internal `nss_compat/nisdomain.h`, support namespace/root helpers.
- **Integration role:** Guards domain-name caching semantics inside `libnss_compat`.
- **Risks/study notes:** Requires namespace privileges; checks empty domain non-cached then cached non-empty behavior.

### `sources/base-system/glibc/nss/tst-fgetsgent_r.c`
- **Purpose:** Stress-tests `fgetsgent_r` parsing and ERANGE-resize behavior.
- **Key symbols/config:** `inputs[]` corpus (valid, comments, long fields), `run_test`, `format_ent`.
- **Dependencies:** gshadow APIs, glibc support temp/memstream/check helpers.
- **Integration role:** Regression coverage for parser robustness and buffer growth handling.
- **Risks/study notes:** Heap allocation per read intentionally helps memory checkers catch misuse.

### `sources/base-system/glibc/nss/tst-field.c`
- **Purpose:** Verifies NSS field validation/rewrite helpers for invalid delimiters/newlines.
- **Key symbols/config:** `__nss_valid_field`, `__nss_valid_list_field`, `__nss_rewrite_field`, `check_rewrite`.
- **Dependencies:** hidden/internal NSS functions; static link requirement.
- **Integration role:** Contract test for sanitization used by `put*ent` and similar emitters.
- **Risks/study notes:** Tight oracle of accepted/rejected characters and rewrite mapping.

### `sources/base-system/glibc/nss/tst-getaddrinfo.c`
- **Purpose:** Ensures `getaddrinfo(NULL, service)` returns addresses matching requested family.
- **Key symbols/config:** family loop over `AF_INET`/`AF_INET6`, `SOCK_STREAM`.
- **Dependencies:** netdb/socket APIs, `../test-skeleton.c`.
- **Integration role:** Basic address-family filtering check.
- **Risks/study notes:** Error handling minimal (`gai_strerror` call not printed).

### `sources/base-system/glibc/nss/tst-getaddrinfo2.c`
- **Purpose:** Regression for IPv4 + numeric service with unspecified socktype (`BZ #358`).
- **Key symbols/config:** `getaddrinfo(NULL,"583",AF_INET)`, expects both TCP/UDP entries and matching port/address fields.
- **Dependencies:** netdb/socket APIs.
- **Integration role:** Ensures protocol expansion behavior for wildcard socktype.
- **Risks/study notes:** Assumes standard libc behavior returning multiple socktypes.

### `sources/base-system/glibc/nss/tst-getaddrinfo3.c`
- **Purpose:** Matrix test for textual IPv4/IPv6 literals, mapped addresses, and family constraints.
- **Key symbols/config:** macro `T(...)` asserts result code/family/address string; cases cover `AI_V4MAPPED`, `EAI_ADDRFAMILY`, optional `IPPROTO_MPTCP`.
- **Dependencies:** netdb, inet conversion APIs, `mtrace`.
- **Integration role:** Validates literal parsing and family conversion semantics in resolver front-end.
- **Risks/study notes:** Macro-heavy test logic; one-result expectation may fail if behavior changes.

### `sources/base-system/glibc/nss/tst-getaddrinfo4.c`
- **Purpose:** Checks acceptable return classes for external lookup (`BZ #15339`).
- **Key symbols/config:** `try(service,family,flags)` accepts `0`, `EAI_AGAIN`, `EAI_NONAME`.
- **Dependencies:** DNS/network availability impacts outcome.
- **Integration role:** Prevents regressions in error-code mapping for common invocation patterns.
- **Risks/study notes:** Non-hermetic; tolerates transient resolver outcomes.

### `sources/base-system/glibc/nss/tst-getaddrinfo5.c`
- **Purpose:** Ensures hostnames with trailing double dot do not resolve (`BZ #16469`).
- **Key symbols/config:** probes `localhost.`/`www.gnu.org.` first, then tests `..` failure.
- **Dependencies:** host/DNS environment.
- **Integration role:** Parser correctness for FQDN syntax edge case.
- **Risks/study notes:** Skips hosts that cannot resolve with single dot; returns `2` if no usable host.

### `sources/base-system/glibc/nss/tst-gethnm.c`
- **Purpose:** Regression around numeric hostnames and alias expectations.
- **Key symbols/config:** `gethostbyaddr(127.0.0.1)` then `gethostbyname("127.0.0.1")`; expects `h_name` literal and no aliases.
- **Dependencies:** legacy host APIs.
- **Integration role:** Documents old `gethostbyname` numeric-literal behavior.
- **Risks/study notes:** Assumptions may vary by backend policy.

### `sources/base-system/glibc/nss/tst-getpw.c`
- **Purpose:** Tests `getpw` success/miss/error behavior over UID scan.
- **Key symbols/config:** flags `seen_hit/seen_miss/seen_oom`, explicit NULL-buffer EINVAL check.
- **Dependencies:** passwd DB presence.
- **Integration role:** Covers old non-reentrant `getpw` contract.
- **Risks/study notes:** Iterates up to 65535 UIDs; can be slow on unusual NSS setups.

### `sources/base-system/glibc/nss/tst-gshadow.c`
- **Purpose:** Round-trip `putsgent`/`fgetsgent` for multiple shadow-group shapes.
- **Key symbols/config:** static `data[]` with varying admin/member lists; deep field-by-field compare.
- **Dependencies:** gshadow stdio APIs.
- **Integration role:** Parser/formatter consistency test.
- **Risks/study notes:** Uses `tmpfile`; assumes deterministic order and exact tokenization.

### `sources/base-system/glibc/nss/tst-initgroups1.c`
- **Purpose:** Regression test that secondary groups are included (`getgrouplist` path via wrapper).
- **Key symbols/config:** expected gids `{20,30,50,51}` for user `"dj"`.
- **Dependencies:** test NSS dataset/config in harness.
- **Integration role:** Validates initgroups-style aggregation semantics.
- **Risks/study notes:** Tight coupling to fixture user/group definitions.

### `sources/base-system/glibc/nss/tst-initgroups2.c`
- **Purpose:** Reuses `tst-initgroups1.c` logic for files-module built-in initgroups path.
- **Key symbols/config:** compile-time include of previous test.
- **Dependencies:** different harness nsswitch/module wiring.
- **Integration role:** Ensures both wrapper and built-in implementations satisfy same expectations.
- **Risks/study notes:** Behavior split is in build/test config, not code here.

### `sources/base-system/glibc/nss/tst-nss-action-parse.c`
- **Purpose:** Verifies nsswitch action parsing is locale-agnostic (`BZ #33519`).
- **Key symbols/config:** sets `tr_TR.UTF-8`, triggers NSS parsing via `getgrgid(0)`.
- **Dependencies:** locale availability and group lookup path.
- **Integration role:** Guards against locale-sensitive ASCII case-conversion bugs in parser.
- **Risks/study notes:** Requires Turkish locale installed in test environment.

### `sources/base-system/glibc/nss/tst-nss-compat1.c`
- **Purpose:** Validates compat backend interactions for passwd/shadow/group.
- **Key symbols/config:** `_nss_test1_init_hook` seeds passwd/shadow tables; checks `getpwuid`, `getspnam`, `getgrgid`.
- **Dependencies:** `nss_test` synthetic module + compat mappings.
- **Integration role:** Cross-database compat correctness and default config fallback check.
- **Risks/study notes:** Strong dependency on test harness module wiring.

### `sources/base-system/glibc/nss/tst-nss-db-endgrent.c`
- **Purpose:** Regression (`BZ #24696`) that `endgrent` must not set `errno` after empty db init.
- **Key symbols/config:** removes `/var/db/group.db`, calls `getgrent`, then `endgrent` with `errno=0`.
- **Dependencies:** nss_db behavior and testroot nsswitch.
- **Integration role:** Prevents spurious error propagation on cleanup path.
- **Risks/study notes:** Assumes db backend selected by environment.

### `sources/base-system/glibc/nss/tst-nss-db-endpwent.c`
- **Purpose:** Regression (`BZ #24695`) for crash-free repeated `getpwent` iteration without `setpwent`.
- **Key symbols/config:** builds db via `makedb`, `try_it` loops `getpwent` then `endpwent`, called twice.
- **Dependencies:** helper tool `makedb`, nss_db.
- **Integration role:** Lifecycle/state-machine stability for passwd enumeration.
- **Risks/study notes:** Primary oracle is “no crash”.

### `sources/base-system/glibc/nss/tst-nss-files-alias-leak.c`
- **Purpose:** Detects FD leaks in aliases `:include:` processing (`bug 23521`), with varying buffer sizes.
- **Key symbols/config:** chroot fixture aliases files, `getaliasbyname_r` loop size 1..1000, FD baseline via repeated `dup(0)`.
- **Dependencies:** `libnss_files`, chroot/root support, alias APIs.
- **Integration role:** Stresses parser + recursive include paths + resource cleanup.
- **Risks/study notes:** Complex leak-probe logic; any environmental FD noise can affect diagnostics.

### `sources/base-system/glibc/nss/tst-nss-files-alias-truncated.c`
- **Purpose:** Ensures alias parsing handles missing final newline/continuation (`bug 24059`).
- **Key symbols/config:** chroot with truncated `aliases`, subprocess lookup of `user1`.
- **Dependencies:** `libnss_files`, chroot isolation.
- **Integration role:** EOF/line-join parser robustness.
- **Risks/study notes:** Uses subprocess to isolate potential parser aborts/crashes.

### `sources/base-system/glibc/nss/tst-nss-files-hosts-erange.c`
- **Purpose:** Regression for long trailing line in `/etc/hosts` with `multi on` (`bug 21915`).
- **Key symbols/config:** chroot hosts fixture with huge comment line; checks `gethostbyname`, `gethostbyname2`, `getaddrinfo`.
- **Dependencies:** `libnss_files`, check helpers.
- **Integration role:** Confirms ERANGE recovery doesn’t corrupt subsequent lookups.
- **Risks/study notes:** Resets `errno/h_errno` before calls to detect improper propagation.

### `sources/base-system/glibc/nss/tst-nss-files-hosts-getent.c`
- **Purpose:** Exhaustive hosts enumeration/lookup stress with long alias lines and varying state modes.
- **Key symbols/config:** variable `name_count` (40..850), `sethostent`/`endhostent` combinations, subprocess isolation, plus `gethostbyname`/`getaddrinfo` multi-mode checks.
- **Dependencies:** chroot `hosts` + `host.conf multi on`, `libnss_files`.
- **Integration role:** Major coverage for hosts parser resizing and enumeration correctness.
- **Risks/study notes:** Large runtime; intentionally broad matrix may be flaky on constrained systems.

### `sources/base-system/glibc/nss/tst-nss-files-hosts-long.c`
- **Purpose:** Reproduces old crash by running `getent ahostsv4/ahostsv6` over very long hosts lines.
- **Key symbols/config:** `system("getent --no-addrconfig ...")`.
- **Dependencies:** external `getent` command and test-provided host data.
- **Integration role:** Black-box regression around command-line consumer path.
- **Risks/study notes:** Depends on external binary and shell status only (coarse assertions).

### `sources/base-system/glibc/nss/tst-nss-files-hosts-multi.c`
- **Purpose:** Deep test of `multi on` behavior with many addresses/aliases, merging and family filtering.
- **Key symbols/config:** generated hosts with up to `22222` entries; expected builders `expected_ghbn/expected_gai`; checks `gethostbyname*` and `getaddrinfo`; memory capped via `RLIMIT_AS`.
- **Dependencies:** chroot + `libnss_files`, check helpers.
- **Integration role:** Validates scaling, ordering, canonical name behavior, and no mis-merge under heavy data.
- **Risks/study notes:** High complexity and heavy resource use; strongest regression target for parser/memory issues.

### `sources/base-system/glibc/nss/tst-nss-files-hosts-v4mapped.c`
- **Purpose:** Verifies reverse lookup of IPv4-mapped IPv6 addresses in files DB (`bug 25457`).
- **Key symbols/config:** `getnameinfo` on `::ffff:192.168.0.1` with `NI_NAMEREQD`.
- **Dependencies:** name service setup for mapped address.
- **Integration role:** Ensures mapped-address normalization in `getnameinfo`.
- **Risks/study notes:** Sensitive to fixture presence of corresponding host mapping.

### `sources/base-system/glibc/nss/tst-nss-files-network.c`
- **Purpose:** Tests `/etc/networks` parser with long invalid entries and truncated-number handling (`bugs 32573/32575`).
- **Key symbols/config:** huge generated entry (`STRING_SIZE` tied to stack limit), expected success for `net1`, failure for `net2`.
- **Dependencies:** chroot networks file, `libnss_files`, stack `setrlimit`.
- **Integration role:** Hardens network DB parsing against oversized/invalid input.
- **Risks/study notes:** Alters stack soft limit; relies on parser rejecting malformed extended numeric forms.

### `sources/base-system/glibc/nss/tst-nss-gai-actions.c`
- **Purpose:** Validates NSS action semantics (`[SUCCESS=continue]` vs `[SUCCESS=merge]`) for `getaddrinfo`.
- **Key symbols/config:** dynamic `__nss_configure_lookup("hosts","files [SUCCESS=...] files")`, formatted output checks for duplicates/success.
- **Dependencies:** NSS action parser, `support_format_addrinfo`.
- **Integration role:** Ensures action-policy engine influences GAI path as documented.
- **Risks/study notes:** Merge case expected to fail here; test asserts behavior of a specific two-module pipeline.

### `sources/base-system/glibc/nss/tst-nss-gai-hv2-canonname.c`
- **Purpose:** Regression for plugins implementing only `gethostbyname2` and `AI_CANONNAME` path (`#30843`).
- **Key symbols/config:** PREPARE writes dense `/etc/hosts`; lookup backend `test_gai_hv2_canonname`; expects `ai_canonname == QUERYNAME`.
- **Dependencies:** custom NSS test plugin + header constant.
- **Integration role:** Confirms canonname propagation in hv2-only module query path.
- **Risks/study notes:** Uses `mtrace`; behavior tightly coupled to custom backend implementation.

### `sources/base-system/glibc/nss/tst-nss-gai-hv2-canonname.h`
- **Purpose:** Shared constant definition (`QUERYNAME`) for hv2 canonname test.
- **Key symbols/config:** `#define QUERYNAME "test.example.com"`.
- **Dependencies:** included by corresponding `.c` test/plugin code.
- **Integration role:** Keeps query string synchronized across components.
- **Risks/study notes:** Minimal; change affects expected canonical-name assertions.

### `sources/base-system/glibc/nss/tst-nss-getpwent.c`
- **Purpose:** Ensures passwd enumeration remains stable when interleaving `getpwent` with `getpwnam/getpwuid`.
- **Key symbols/config:** captures first/last entries, recounts with interleaved lookups, `__nss_configure_lookup("passwd","files")`.
- **Dependencies:** files backend passwd DB.
- **Integration role:** Guards iterator state isolation from point lookups.
- **Risks/study notes:** Works with host DB size variability; only requires consistency, not fixed content.

### `sources/base-system/glibc/nss/tst-nss-hash.c`
- **Purpose:** Differential test of optimized `__nss_hash` vs reference `__simple_nss_hash`.
- **Key symbols/config:** randomized and fill-pattern buffers across lengths (`0..99`) and many iterations.
- **Dependencies:** internal hash symbol exposure, `simple-nss-hash.h`.
- **Integration role:** Algorithm equivalence guard for performance-oriented hash code.
- **Risks/study notes:** Expensive loop count; randomness is unseeded libc `random()` but comparison is same-input deterministic.

### `sources/base-system/glibc/nss/tst-nss-malloc-failure-getlogin_r.c`
- **Purpose:** Fault-injection test for allocation-failure handling in NSS path behind `getlogin_r` (`bug 28940`).
- **Key symbols/config:** overrides `malloc/calloc/realloc`, shared allocation counters, subprocess probes, optional CLI `--failing-allocation`/`--override`.
- **Dependencies:** NSS config, subprocess harness, shared memory helpers.
- **Integration role:** Verifies graceful ENOMEM or expected fallback errors, and no persistent corruption after failure.
- **Risks/study notes:** Complex and intentionally intrusive; known caveat mentions bug 22041/dlopen error mapping.

### `sources/base-system/glibc/nss/tst-nss-static.c`
- **Purpose:** Basic static-NSS linkage sanity check.
- **Key symbols/config:** `getpwuid(0)` non-NULL expectation.
- **Dependencies:** static build configuration.
- **Integration role:** Minimal smoke test ensuring NSS functionality in static context.
- **Risks/study notes:** Very coarse oracle.

### `sources/base-system/glibc/nss/tst-nss-test1.c`
- **Purpose:** Baseline test for custom `test1` NSS passwd backend.
- **Key symbols/config:** `_nss_test1_init_hook`, `pwd_table`, enumeration + `getpwnam/getpwuid` hit/miss checks, `hook_called`.
- **Dependencies:** `nss_test.h` helpers and test module infra.
- **Integration role:** Validates harness backend wiring and core passwd operations.
- **Risks/study notes:** Strongly fixture-driven; names encode UIDs (`name<uid>`).

### `sources/base-system/glibc/nss/tst-nss-test2.c`
- **Purpose:** Tests composition of two passwd NSS backends (`test1 test2`) with overlaps.
- **Key symbols/config:** two init hooks, merged expected table, targeted name/uid checks for overlap semantics.
- **Dependencies:** same custom NSS test infra.
- **Integration role:** Ensures service-order and merge behavior across modules.
- **Risks/study notes:** Assumes deterministic combined enumeration order.

### `sources/base-system/glibc/nss/tst-nss-test3.c`
- **Purpose:** Negative-test harness for group comparison diagnostics; expects specific mismatch count.
- **Key symbols/config:** intentionally inconsistent `group_table_data` vs `group_table`, `EXPECTED 18`.
- **Dependencies:** compare helpers from `nss_test.h`.
- **Integration role:** Validates test framework catches all targeted group-field mismatch classes.
- **Risks/study notes:** “Success” means errors are detected; counter drift indicates checker logic changes.

### `sources/base-system/glibc/nss/tst-nss-test4.c`
- **Purpose:** Group merge stress test with large member lists and alignment/ERANGE edge cases (`BZ#33361` context).
- **Key symbols/config:** lookup chain `"test1 [SUCCESS=merge] test2 files"`, dynamic `group_2`/`merge_1`, alignment checks.
- **Dependencies:** custom NSS modules + files backend + `NSS_BUFLEN_GROUP`.
- **Integration role:** Exercises merge semantics, no dedup behavior, and struct/member alignment under resized buffers.
- **Risks/study notes:** High combinatorial loop; memory ownership carefully managed each iteration.

### `sources/base-system/glibc/nss/tst-nss-test5.c`
- **Purpose:** Negative test for passwd mismatch detection; expected mismatch count `9`.
- **Key symbols/config:** malformed `pwd_table` entries against `exp_table`, uses `compare_passwds`.
- **Dependencies:** custom test module infra.
- **Integration role:** Confirms passwd comparator/test harness catches missing/wrong fields.
- **Risks/study notes:** Like test3, pass condition is exact expected error total.

### `sources/base-system/glibc/nss/tst-nss-test_errno.c`
- **Purpose:** Regression for errno clobbering around `getpwent`/module load (`bug 28953`).
- **Key symbols/config:** lookup `"files test_errno"`, `errno` checks around `setpwent/getpwent/endpwent`, env markers `_nss_test_errno_*`.
- **Dependencies:** custom `test_errno` NSS module side effects.
- **Integration role:** Ensures errno stability and module lifecycle calls executed.
- **Risks/study notes:** Potential logic bug: `root_seen` is set when name is *not* `"root"` (likely intentional loose check or typo).

### `sources/base-system/glibc/nss/tst-putgrent.c`
- **Purpose:** Validates `putgrent` output formatting and rejection of invalid field/list data (`BZ #18724`).
- **Key symbols/config:** `check` helper with `open_memstream`, good and bad test vectors.
- **Dependencies:** group APIs, errno semantics (`EINVAL`).
- **Integration role:** Serialization hardening for group entries.
- **Risks/study notes:** Exact-string oracle includes newline enforcement.

### `sources/base-system/glibc/nss/tst-putpwent.c`
- **Purpose:** Same as above for `putpwent`, including rewrite behavior for embedded `:`/`\n` in gecos.
- **Key symbols/config:** `check`, good/bad vectors, expected normalized field output.
- **Dependencies:** passwd APIs, errno checks.
- **Integration role:** Guards passwd entry serialization and field sanitization.
- **Risks/study notes:** Distinguishes reject-vs-rewrite cases depending on field.

### `sources/base-system/glibc/nss/tst-putsgent.c`
- **Purpose:** Serializer validation for gshadow entries (`putsgent`) with invalid field/member handling.
- **Key symbols/config:** checks name/passwd/admin/member fields; comma/newline/colon invalid set.
- **Dependencies:** gshadow APIs.
- **Integration role:** Enforces safe emission rules for shadow-group database lines.
- **Risks/study notes:** Mirrors `tst-putgrent` patterns with dual list fields.

### `sources/base-system/glibc/nss/tst-putspent.c`
- **Purpose:** Serializer validation for shadow password entries (`putspent`).
- **Key symbols/config:** tests default numeric fields, `-1` elision behavior (`:::::::`), invalid string rejection.
- **Dependencies:** shadow APIs.
- **Integration role:** Protects shadow line emission correctness and input validation.
- **Risks/study notes:** Numeric formatting semantics are part of compatibility contract.

### `sources/base-system/glibc/nss/tst-reload1.c`
- **Purpose:** Verifies live `nsswitch.conf` reload behavior and consistency across passwd/hosts APIs.
- **Key symbols/config:** two synthetic NSS datasets (`test1/test2`), file renames swapping `/etc/nsswitch.conf`, `test_cross_switch_consistency`.
- **Dependencies:** custom NSS modules, numerous lookup APIs (`getpw*`, `gethostby*`, `getaddrinfo`, `getnameinfo`).
- **Integration role:** End-to-end validation that config reload affects new lookups while ongoing enumerations stay consistent.
- **Risks/study notes:** Sensitive to filesystem operations on `/etc/nsswitch.conf` within test root.

### `sources/base-system/glibc/nss/tst-reload2.c`
- **Purpose:** Ensures NSS config reloading is disabled after `chroot`.
- **Key symbols/config:** preloads modules, chroots into subdir containing alternate config/module, verifies old config remains active.
- **Dependencies:** chroot/root capability, test modules, files module copy.
- **Integration role:** Security/correctness boundary test for post-chroot NSS behavior.
- **Risks/study notes:** Requires `/proc` for helper path creation; validates both module and nsswitch source pinning.

### `sources/base-system/glibc/nss/tst-rfc3484-2.c`
- **Purpose:** Unit-like test of `rfc3484_sort` ordering with IPv4 vs IPv6 candidates.
- **Key symbols/config:** includes `getaddrinfo.c` directly with many internal stubs; two-order scenarios ensure stable preference.
- **Dependencies:** internal resolver sorting logic, stubbed libc internals.
- **Integration role:** Isolates address selection policy without real network environment.
- **Risks/study notes:** Brittle to internal `getaddrinfo.c` refactors; heavy compile-time coupling.

### `sources/base-system/glibc/nss/tst-rfc3484-3.c`
- **Purpose:** Tests sorting order under custom scope table for multiple IPv4 addresses.
- **Key symbols/config:** `new_scopes[]`, `expected[]`, synthetic source/destination setup and `qsort_r(rfc3484_sort)`.
- **Dependencies:** same internal include/stub strategy.
- **Integration role:** Regression for policy-table-based address ranking behavior.
- **Risks/study notes:** Expected order is precise and policy-sensitive.

### `sources/base-system/glibc/nss/tst-rfc3484.c`
- **Purpose:** Baseline RFC3484 sorting test using default scopes/labels/precedence.
- **Key symbols/config:** ten IPv4 candidates, expected permutation, synthetic source address.
- **Dependencies:** included `getaddrinfo.c` internals and stubs.
- **Integration role:** Core guard for default destination ordering algorithm.
- **Risks/study notes:** Internal algorithm changes will require expected-order updates.

### `sources/base-system/glibc/nss/tst-sgetsgent.c`
- **Purpose:** Large-input regression for `sgetsgent` (`bug 30151`) with 1000 members.
- **Key symbols/config:** generated input string via memstream, full member verification, round-trip `putsgent`.
- **Dependencies:** gshadow parser/emitter, support helpers.
- **Integration role:** Confirms dynamic parsing scales and preserves data.
- **Risks/study notes:** Validates both parse correctness and serialization equality (minus trailing newline).

### `sources/base-system/glibc/nss/tst-shadow.c`
- **Purpose:** Round-trip test for shadow entries via `putspent`/`fgetspent`.
- **Key symbols/config:** `data[]` includes varied `-1` and large flag values; macro `T` checks numeric fields.
- **Dependencies:** shadow stdio APIs.
- **Integration role:** Serializer/parser consistency for shadow DB lines.
- **Risks/study notes:** Uses `~0ul` for `sp_flag` boundary behavior.

### `sources/base-system/glibc/nss/tst_fgetgrent.c`
- **Purpose:** File-based regression for `fgetgrent` with optional oversized member list placement.
- **Key symbols/config:** temp file generator (`write_group`), parameter selects which entry is “large”.
- **Dependencies:** group file parser, stdio/temp file APIs.
- **Integration role:** Ensures parsing survives long member lines regardless of position.
- **Risks/study notes:** Legacy standalone `main` test, not check-macro-based.

### `sources/base-system/glibc/nss/tst_fgetgrent.sh`
- **Purpose:** Driver script running `tst_fgetgrent` with all large-line positions `0..3`.
- **Key symbols/config:** uses `common_objpfx`, `test_program_prefix`, aggregates output and status.
- **Dependencies:** shell environment and built test binary.
- **Integration role:** Expands coverage matrix without duplicating C test logic.
- **Risks/study notes:** `set -e` with manual `result` handling still relies on command wrappers behaving predictably.

### `sources/base-system/glibc/nss/valid_field.c`
- **Purpose:** Implements `__nss_valid_field` predicate for forbidden characters in NSS scalar fields.
- **Key symbols/config:** exported `__nss_invalid_field_characters = NSS_INVALID_FIELD_CHARACTERS`, `strpbrk` check.
- **Dependencies:** `nss.h` macro contract.
- **Integration role:** Shared validation primitive used by NSS entry serializers/sanitizers.
- **Risks/study notes:** Very small but central; macro definition in headers controls policy globally.

### `sources/base-system/glibc/nss/valid_list_field.c`
- **Purpose:** Implements `__nss_valid_list_field` for string-list fields, additionally forbidding commas.
- **Key symbols/config:** `invalid_characters = NSS_INVALID_FIELD_CHARACTERS ","`; iterates null-terminated list.
- **Dependencies:** `nss.h`, `strpbrk`.
- **Integration role:** Common validator for member/admin alias-like list fields in NSS emitters.
- **Risks/study notes:** Accepts `NULL` list as valid; rejects any element containing separators/newlines.

