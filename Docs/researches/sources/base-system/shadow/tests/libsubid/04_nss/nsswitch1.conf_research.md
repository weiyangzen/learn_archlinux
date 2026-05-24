# Research: sources/base-system/shadow/tests/libsubid/04_nss/nsswitch1.conf

Source group: `group-006306-08be43b0a15e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/libsubid/04_nss/Makefile`
- **Purpose:** Builds the NSS parser test binary (`test_nss`) and a mock subid NSS backend shared library (`libsubid_zzz.so`) used by tests.
- **Important symbols/config:** `BUILD_BASE_DIR` defaults via `git rev-parse`; links against `$(basedir)/lib/.libs/libshadow.a`; produces `all`, `clean` targets.
- **Dependencies:** `gcc`, project static library `libshadow.a`, headers in `lib/` and `libsubid/`, dynamic loading support via `-ldl`.
- **Integration role:** Provides artifacts consumed by `subidnss.test` and runtime NSS module loading behavior.
- **Risks:** Hardcoded `gcc` and in-tree `.libs` paths can break in nonstandard build environments; static+shared mixing may hide ABI issues until runtime.
- **Study notes:** Verify `libsubid_zzz.so` naming aligns with loader expectations for `subid: zzz`.

## `sources/base-system/shadow/tests/libsubid/04_nss/empty`
- **Purpose:** Empty placeholder file used to bind-mount over `/etc/subuid`.
- **Important symbols/config:** None.
- **Dependencies:** Shell test logic in `test_range`.
- **Integration role:** Simulates “no subuid data” when NSS `subid` entry is absent.
- **Risks:** Relies on mount namespace behavior; semantics differ if bind mount fails.
- **Study notes:** Useful sentinel for fallback-path testing.

## `sources/base-system/shadow/tests/libsubid/04_nss/libsubid_zzz.c`
- **Purpose:** Mock implementation of subid NSS operations for deterministic functional testing.
- **Important symbols/config:** Exports `shadow_subid_has_any_range`, `shadow_subid_has_range`, `shadow_subid_find_subid_owners`, `shadow_subid_list_owner_ranges`, `shadow_subid_free`; status codes include success, unknown user, generic error, connection error.
- **Dependencies:** `<subid.h>` API contracts, glibc `getpwnam`, project allocator `malloc_T` from `alloc/malloc.h`.
- **Integration role:** Loaded when `nsswitch.conf` has `subid: zzz`, driving `check_subid_range` and NSS init behavior under controlled cases.
- **Risks:** Uses test-specific identity fallbacks (`ubuntu`=>1000, others=>1001), which can mask host passwd differences; single-range assumptions may not match production complexity.
- **Study notes:** Owner/type matrix is central: `user1` for UID flows, `group1` for GID flows, `ubuntu` has special larger range.

## `sources/base-system/shadow/tests/libsubid/04_nss/nsswitch1.conf`
- **Purpose:** Baseline NSS config with **no `subid:` stanza**.
- **Important symbols/config:** Standard entries only (`passwd`, `group`, etc.).
- **Dependencies:** Consumed by `test_nss` and `test_range`.
- **Integration role:** Validates parser behavior when subid NSS is unspecified (expect no subid NSS handle).
- **Risks:** If parser defaults change, this case may silently change expected semantics.
- **Study notes:** Negative-control config for NSS subid initialization.

## `sources/base-system/shadow/tests/libsubid/04_nss/nsswitch2.conf`
- **Purpose:** NSS config with `subid: files`.
- **Important symbols/config:** Explicitly routes subid lookup to file backend.
- **Dependencies:** Consumed by `test_nss`.
- **Integration role:** Ensures `subid: files` does not trigger dynamic custom backend load.
- **Risks:** Assumes project logic treats `files` as builtin/non-dlopen path.
- **Study notes:** Second negative control: subid exists, but not plugin-backed.

## `sources/base-system/shadow/tests/libsubid/04_nss/nsswitch3.conf`
- **Purpose:** NSS config with `subid: zzz`.
- **Important symbols/config:** `subid` service token matches mock shared object naming (`libsubid_zzz.so`).
- **Dependencies:** `test_nss`, `test_range`, dynamic loader search path.
- **Integration role:** Positive case for plugin-backed subid operations.
- **Risks:** Loader naming/path coupling is brittle; runtime depends on `LD_LIBRARY_PATH`.
- **Study notes:** Core fixture for exercising dlopen-backed subid provider path.

## `sources/base-system/shadow/tests/libsubid/04_nss/subidnss.test`
- **Purpose:** Top-level test driver for this directory.
- **Important symbols/config:** Sources `../../common/config.sh` and `log.sh`; sets `LD_LIBRARY_PATH`; runs `./test_nss 1/2/3`; runs `unshare -Urm ./test_range`.
- **Dependencies:** Built artifacts from `make`, namespace support (`unshare`), `build_path` from common config.
- **Integration role:** Orchestrates parser checks plus isolated system-level range checks.
- **Risks:** Requires user/mount namespace capabilities; environment-sensitive due to dynamic linker and mount operations.
- **Study notes:** Uses `set -e`, so first failing command aborts suite.

## `sources/base-system/shadow/tests/libsubid/04_nss/test_nss.c`
- **Purpose:** Validates NSS config parsing and subid NSS handle initialization idempotency.
- **Important symbols/config:** Calls `nss_init(path)`, checks `nss_is_initialized()`, `get_subid_nss_handle()`; test cases 1/2/3 map to the three nsswitch fixtures.
- **Dependencies:** Internal APIs from project (`prototypes.h`, `lib/nss.c` linkage via build), runtime env for loader in case 3.
- **Integration role:** Unit-style guard for parser state transitions and “second run should change nothing” behavior.
- **Risks:** `if (argc < 1)` is effectively dead guard (should usually be `< 2`), so malformed invocation may read `argv[1]` unsafely; minimal diagnostics (just exit 1).
- **Study notes:** Main assertion pattern is handle presence/absence, not deep backend function calls.

## `sources/base-system/shadow/tests/libsubid/04_nss/test_range`
- **Purpose:** Integration shell test for `check_subid_range` against different NSS/subid backing setups.
- **Important symbols/config:** Bind-mounts `nsswitch3.conf` then `nsswitch1.conf` onto `/etc/nsswitch.conf`; bind-mounts `empty` onto `/etc/subuid`; checks expected success/failure exit codes.
- **Dependencies:** `check_subid_range` binary in `${build_path}/src`, mount namespace privileges, `build_path` exported by parent harness, `LD_LIBRARY_PATH`.
- **Integration role:** Confirms mock NSS backend behavior for valid/invalid/unknown/error owners and fallback behavior when `subid` NSS is absent and `/etc/subuid` is empty.
- **Risks:** Uses global paths (`/etc/*`) even though typically isolated with `unshare`; trap is reassigned mid-script (correct but easy to break on edits); no `set -e`, relies on manual `$?` checks.
- **Study notes:** First phase validates plugin (`subid: zzz`) logic; second phase validates non-plugin failure path with empty local files.

