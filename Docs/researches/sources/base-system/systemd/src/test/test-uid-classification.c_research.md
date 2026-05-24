# Research: sources/base-system/systemd/src/test/test-uid-classification.c

Source group: `group-008859-95b9f12dc0aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/test/test-time-util.c`
- **Purpose:** Exhaustive regression suite for `time-util` parsing/formatting, timezone handling, timestamp conversions, clock mapping, and calendar/birth-date parsing.
- **Important symbols/config:** `TRIAL` fuzz loop count; `USEC_*`/`NSEC_*` constants; `SAVE_TIMEZONE`; `slow_tests_enabled()` gates full timezone sweeps; `SIZEOF_TIME_T` branches expected max timestamp strings.
- **Dependencies:** `time-util.h` plus `env-util`, `random-util`, `serialize`, `string/strv`, and the `tests.h` assertion framework.
- **Integration role:** Protects core time behavior used broadly by systemd components (timer parsing, logging timestamps, unit scheduling, serialization/deserialization).
- **Risks:** Environment-sensitive expectations (tzdata revisions, libc timezone behavior, DST transitions, wall-clock drift); special-case tolerances already encoded for known one-hour discrepancies.
- **Study notes:** Key semantic differences are tested (`parse_sec` vs `parse_sec_fix_0` vs `parse_sec_def_infinity`), RFC3339 coverage is deep, and pre-epoch handling is intentionally rejected in selected paths.

### `sources/base-system/systemd/src/test/test-tmpfile-util.c`
- **Purpose:** Validates temporary filename generation and linkable/unlinkable tmpfile workflows, including atomic replacement behavior.
- **Important symbols/config:** `tempfn_xxxxxx`, `tempfn_random`, `tempfn_random_child`; `open_tmpfile_unlinkable`, `open_tmpfile_linkable`, `link_tmpfile`; `LINK_TMPFILE_REPLACE`; extensive `PATH_MAX`/`NAME_MAX` boundary tests.
- **Dependencies:** `tmpfile-util.h` with filesystem/path/file I/O helpers (`fs-util`, `fileio`, `path-util`, `fd-util`).
- **Integration role:** Verifies primitives used by safe-write/atomic-update paths across systemd.
- **Risks:** `/tmp` and `/proc/<pid>/fd` assumptions, path-length edge handling, and behavior differences on unusual filesystems.
- **Study notes:** Test matrix is strong on invalid path inputs and suffix format guarantees (hex random tail length, literal `XXXXXX` template tail).

### `sources/base-system/systemd/src/test/test-tpm2.c`
- **Purpose:** Large TPM2 utility validation set: PCR naming/parsing, digest/policy math, key conversions, SRK templates, capability probing, and optional live seal/unseal flows.
- **Important symbols/config:** Compile gates `HAVE_TPM2`, `HAVE_OPENSSL`; helpers for `TPMS/TPML_PCR_SELECTION`; deterministic digest/policy vectors; parsing checks for `tpm2_parse_pcr_argument*`.
- **Dependencies:** `tpm2-util.h`, crypto helpers, architecture/virtualization detection, optional OpenSSL and TPM2 ESAPI stack.
- **Integration role:** Guards security-critical code paths used for TPM-backed policies/secrets and measured boot integrations.
- **Risks:** Hardware/library variability (no TPM, old `libtss2`, virtualization differences), slow-path gating, CI-specific skip on s390x/GitHub Actions.
- **Study notes:** File is split between pure deterministic logic tests and environment-dependent integration tests; the deterministic sections are ideal entry points for understanding TPM2 policy construction semantics.

### `sources/base-system/systemd/src/test/test-udev-util.c`
- **Purpose:** Tests whitespace normalization used in udev string sanitization.
- **Important symbols/config:** `udev_replace_whitespace()` behavior across trimming, collapsing runs to `_`, and output-length truncation limits.
- **Dependencies:** Minimal (`udev-util.h`, `tests.h`).
- **Integration role:** Ensures stable device property/value normalization semantics.
- **Risks:** Low; primarily boundary correctness around `len` truncation.
- **Study notes:** The `*_one_len` helper captures contract details better than a prose spec: output length return value and explicit null-terminated expected strings.

### `sources/base-system/systemd/src/test/test-uid-classification.c`
- **Purpose:** Validates reading UID/GID allocation boundaries from `login.defs` and system-account classification helpers.
- **Important symbols/config:** `UGIDAllocationRange`, `read_login_defs()`, `acquire_ugid_allocation_range()`, `uid_is_system()`, `gid_is_system()`, `ENABLE_COMPAT_MUTABLE_UID_BOUNDARIES`.
- **Dependencies:** `uid-classification.h` plus temp-file and file I/O helpers.
- **Integration role:** Protects account classification/allocation assumptions used by user/group management logic.
- **Risks:** Host-dependent `/etc/login.defs` content and compile-time compatibility flag may alter expected values.
- **Study notes:** Includes explicit fallback/default behavior checks (`/dev/null`, generated file), which clarifies precedence rules.

### `sources/base-system/systemd/src/test/test-uid-range.c`
- **Purpose:** Comprehensive algebra tests for `UIDRange`: add/merge, containment/coverage, coalescing, clipping, partitioning, removal, copy/equality, translation, and user namespace mapping load.
- **Important symbols/config:** `uid_range_*` API family; `UID_RANGE_USERNS_INSIDE`; many overflow/edge checks (`UINT32_MAX`, empty/null ranges).
- **Dependencies:** `uid-range.h`, namespace/virtualization helpers, temp file utilities.
- **Integration role:** Validates fundamental range math used in namespace mapping and identity translation.
- **Risks:** Behavior varies when user namespaces are unsupported or differently configured; careful overflow semantics are critical.
- **Study notes:** `uid_range_translate` and `uid_range_remove` tests are especially valuable for reasoning about nontrivial split/offset behavior.

### `sources/base-system/systemd/src/test/test-umask-util.c`
- **Purpose:** Verifies scoped umask restoration (`WITH_UMASK`) and process umask introspection.
- **Important symbols/config:** `WITH_UMASK(...)` macro, `get_process_umask()`, manual `umask()` probes, `break` inside scoped block to verify cleanup behavior.
- **Dependencies:** `umask-util.h`, `process-util.h`, test logging setup.
- **Integration role:** Ensures temporary umask changes do not leak and process-level reads stay accurate.
- **Risks:** Global process state mutation; test relies on strict restoration sequence.
- **Study notes:** Small but high-signal RAII-style correctness test for macro-based scope cleanup.

### `sources/base-system/systemd/src/test/test-unaligned.c`
- **Purpose:** Tests endian-aware unaligned read/write helpers for 16/32/64-bit values.
- **Important symbols/config:** `unaligned_read_*` / `unaligned_write_*` for `be`, `le`, and native-endian aliases (`ne`).
- **Dependencies:** `unaligned.h`, `memory-util.h`, `tests.h`.
- **Integration role:** Guards low-level serialization/deserialization correctness used across protocol and binary parsing code.
- **Risks:** Low; architecture dependence mainly in `ne` aliasing.
- **Study notes:** `be`/`le` paths test true offset access; `ne` explicitly checks mapping semantics rather than misalignment stress.

### `sources/base-system/systemd/src/test/test-unit-file.c`
- **Purpose:** Tests unit-file alias validation, unit name-map cache building/removal, and runlevel-to-target mapping behavior (including initrd mode).
- **Important symbols/config:** `unit_validate_alias_symlink_or_warn`, `unit_file_build_name_map`, `unit_file_remove_from_name_map`, `unit_file_find_fragment`, `runlevel_to_target`, `in_initrd_force`.
- **Dependencies:** `unit-file.h`, `path-lookup`, `initrd-util`, hash/set/strv helpers, filesystem helpers.
- **Integration role:** Validates unit discovery/cache coherence and compatibility mapping logic used by system manager startup and unit resolution.
- **Risks:** Potential nondeterminism from concurrent filesystem changes is acknowledged; test includes retry logic for map-removal trail.
- **Study notes:** The cache timestamp/hash behavior and path-cache consistency checks are key for understanding incremental rebuild semantics.

