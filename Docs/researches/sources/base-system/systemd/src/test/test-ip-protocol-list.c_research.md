# Research: sources/base-system/systemd/src/test/test-ip-protocol-list.c

Source group: `group-008854-11379c4d5e6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/test/test-install-root.c`
- **Purpose:** End-to-end install-state test matrix for unit files under a fake root (`root`), covering `enable/disable/mask/unmask/link/reenable/revert/preset/default` plus template/alias/drop-in semantics.
- **Important symbols/config:** `root` temp tree + `intro()` directory scaffold; `UnitFileState`; `InstallChange` + `n_changes`; heavy use of `SYSTEM_CONFIG_UNIT_DIR`, `RUNTIME_SCOPE_SYSTEM`, and expected `INSTALL_CHANGE_*` ordering.
- **Dependencies:** `install.h` APIs (`unit_file_*` family), filesystem helpers (`write_string_file`, `mkdir_p`, `symlink`, `unlink`), test harness macros.
- **Integration role:** Primary behavioral contract test for systemd install logic; validates symlink resolution, instance propagation, preset policy behavior, and state reporting.
- **Risks:** High brittleness to internal change-list ordering and exact path formatting; assumes specific alias/mask normalization and state transitions.
- **Study notes:** Focus first on `basic_mask_and_enable`, `template_enable`, `preset_and_list`, `verify_alias`—they encode most policy edge cases.

## `sources/base-system/systemd/src/test/test-install.c`
- **Purpose:** Legacy/interactive-style smoke test of install operations on real system scope.
- **Important symbols/config:** `dump_changes()`, sequential operations on `avahi-daemon.service` and `/home/lennart/test.service`.
- **Dependencies:** `unit_file_*` APIs, live unit inventory via `unit_file_get_list`.
- **Integration role:** Validates user-facing idempotency expectations (`enable2`, `mask2`, `unmask2`, etc.) outside fake-root harness.
- **Risks:** Environment-dependent (requires specific unit names/paths, host mutability), not hermetic.
- **Study notes:** Useful for behavior intuition, weaker for CI portability than `test-install-root.c`.

## `sources/base-system/systemd/src/test/test-io-util.c`
- **Purpose:** Verifies `sparse_write()` correctness with mixed zero/non-zero buffers.
- **Important symbols/config:** `test_sparse_write_one()`, hole threshold `4`, explicit `lseek/ftruncate/read` roundtrip checks.
- **Dependencies:** `io-util.h`, low-level fd syscalls.
- **Integration role:** Guards sparse-file write optimization without data corruption.
- **Risks:** Low; mostly syscall semantics.
- **Study notes:** Test patterns `test_b`..`test_e` capture leading/interleaved/trailing zero regions.

## `sources/base-system/systemd/src/test/test-iovec-util.c`
- **Purpose:** Unit tests for `iovec` primitive operations (shift/increment/compare/append/dup/validity).
- **Important symbols/config:** `IOVEC_SHIFT`, `iovec_inc_many` (including abort-on-overrun), `iovec_memcmp`, `iovec_done_and_memdup`.
- **Dependencies:** `iovec-util`, `iovec-wrapper`, test signal assertions.
- **Integration role:** Core correctness layer for higher-level message/buffer assembly code.
- **Risks:** Semantics around “empty vs invalid” and mutation-in-place can regress silently.
- **Study notes:** `iovec_inc_many` test documents expected terminal behavior and defensive abort path.

## `sources/base-system/systemd/src/test/test-iovec-wrapper.c`
- **Purpose:** Comprehensive tests for `iovec_wrapper` ownership, append/extend/consume semantics, string-field helpers, merge/split framing.
- **Important symbols/config:** `iovw_put*` (no copy) vs `iovw_extend*` (copy) vs `iovw_consume*` (take ownership), `iovw_merge`/`iovec_split` with 8/16/32-bit length prefixes.
- **Dependencies:** `iovec-wrapper.h`, `iovec-util.h`, `random-util.h`.
- **Integration role:** Validates a central container abstraction used in journaling/protocol serialization paths.
- **Risks:** Ownership confusion (`iovw_done` vs `iovw_done_free`) can leak/double-free if contracts drift.
- **Study notes:** The “with empty entries”, “truncated”, and “too long” cases define wire-format robustness expectations.

## `sources/base-system/systemd/src/test/test-ip-protocol-list.c`
- **Purpose:** Tests protocol name/number mapping and parsing behavior.
- **Important symbols/config:** `ip_protocol_to_name/from_name`, `parse_ip_protocol`, `parse_ip_protocol_full`.
- **Dependencies:** `<netinet/in.h>` protocol constants, `ip-protocol-list.h`.
- **Integration role:** Input validation layer for network-related configuration parsing.
- **Risks:** Platform protocol table variance (new constants like `MPTCP`) may affect portability.
- **Study notes:** Empty string maps to `IPPROTO_IP`; failure taxonomy (`-EINVAL`, `-ERANGE`, `-EPROTONOSUPPORT`) is explicit.

## `sources/base-system/systemd/src/test/test-ipcrm.c`
- **Purpose:** CLI-style test entry for `clean_ipc_by_uid`.
- **Important symbols/config:** Resolves target user (`argv[1]` or `nobody`), then cleans IPC.
- **Dependencies:** `get_user_creds`, `clean_ipc_by_uid`, privilege error helpers.
- **Integration role:** Exercises privileged cleanup path with graceful skip behavior.
- **Risks:** Requires system privileges/capabilities; heavily environment-bound.
- **Study notes:** Good example of “positive failure” test main and skip-on-privilege policy.

## `sources/base-system/systemd/src/test/test-job-type.c`
- **Purpose:** Algebraic consistency checks for job-type merge/collapse rules.
- **Important symbols/config:** `job_type_is_mergeable`, `job_type_merge_and_collapse`; checks transitivity and associativity across all mergeable enums and two service states.
- **Dependencies:** `service.h`, `unit.h`.
- **Integration role:** Protects scheduler correctness by asserting combinatorial invariants.
- **Risks:** O(n³) loops grow with enum size; relies on internal merge lattice assumptions.
- **Study notes:** Fake `Service` object setup shows minimum unit state needed for collapse logic.

## `sources/base-system/systemd/src/test/test-journal-importer.c`
- **Purpose:** Validates journal text importer parsing and EOF behavior.
- **Important symbols/config:** `JournalImporter`, `journal_importer_process_data`, fixture `journal-data/journal-1.txt`.
- **Dependencies:** `journal-importer.h`, testdata locator.
- **Integration role:** Ensures multiline field/group handling and importer state transitions.
- **Risks:** Tight coupling to fixture format and exact entry count.
- **Study notes:** `bad_input` asserts return `0` for incomplete trailing input at EOF (important API contract).

## `sources/base-system/systemd/src/test/test-kbd-util.c`
- **Purpose:** Enumerates keymaps and validates each with `keymap_exists`.
- **Important symbols/config:** `get_keymaps`, logging-only loop over discovered maps.
- **Dependencies:** `kbd-util.h`, `strv`.
- **Integration role:** Runtime probe smoke test for keyboard map discovery.
- **Risks:** Environment/package dependent; returns success even when listing fails.
- **Study notes:** More diagnostic than strict correctness test.

## `sources/base-system/systemd/src/test/test-kexec.c`
- **Purpose:** Tests kernel decompression/extraction pipeline, including passthrough, gzip, synthetic ZBOOT, and host kernel probing.
- **Important symbols/config:** `kexec_maybe_decompress_kernel`, `find_kernel_image`, synthetic header fields (`MZ`, `zimg`, offsets, `gzip` tag), optional zlib loading.
- **Dependencies:** `compress.h`, `reboot-util.h`, `dlopen_zlib`, temp file helpers.
- **Integration role:** Verifies kexec pre-processing across common kernel image packaging variants.
- **Risks:** Environment variability (`/boot` access, kernel formats), optional compression backend availability.
- **Study notes:** `system_kernel` is a broad integration smoke test; synthetic test is strongest deterministic coverage.

## `sources/base-system/systemd/src/test/test-label.c`
- **Purpose:** Exercises pluggable `LabelOps` pre/post hooks and wrapper call paths.
- **Important symbols/config:** `LabelOps` with custom `pre_labelling_func/post_labelling_func`, simulated path policy errors, global `buf` via `fstatat`.
- **Dependencies:** `label-util.h`, fs helpers.
- **Integration role:** Contract test for hook registration/reset and error propagation.
- **Risks:** Uses synthetic policy logic (not SELinux/AppArmor real behavior); directory/file naming in tests is somewhat ad hoc.
- **Study notes:** Good for API semantics, not policy-engine correctness.

## `sources/base-system/systemd/src/test/test-libcrypt-util.c`
- **Purpose:** Tests salt generation, password hashing, and multi-hash verification behavior.
- **Important symbols/config:** `make_salt`, `hash_password`, `test_password_one/many`; conditional handling for yescrypt on non-glibc.
- **Dependencies:** `libcrypt-util.h`, libc crypt backend capabilities.
- **Integration role:** Guards auth utility correctness and algorithm fallback handling.
- **Risks:** Backend-dependent algorithm support; locale/UTF-8 edge behavior for password inputs.
- **Study notes:** Includes Unicode password sample and mixed-validity hash list behavior.

## `sources/base-system/systemd/src/test/test-libmount.c`
- **Purpose:** Verifies mountinfo parsing/unescaping behavior via libmount shim.
- **Important symbols/config:** `libmount_parse_mountinfo`, `sym_mnt_*`, `may_fail` compatibility mode for known older libmount behaviors.
- **Dependencies:** libmount wrapper, escape/unescape helpers.
- **Integration role:** Compatibility guard between kernel mountinfo escaping and libmount parser output.
- **Risks:** Version-sensitive expectations (`empty source`, CR handling).
- **Study notes:** `may_fail=true` cases document historical libmount quirks explicitly.

## `sources/base-system/systemd/src/test/test-limits-util.c`
- **Purpose:** Tests physical memory/task count discovery and scaling helpers.
- **Important symbols/config:** `physical_memory_scale`, `system_tasks_max_scale`, page-size tolerance checks, overflow-to-`UINT64_MAX`.
- **Dependencies:** `limits-util.h`, `format-util.h`.
- **Integration role:** Protects resource-default calculations used by cgroup/rlimit policy code.
- **Risks:** Host/kernel dependent totals; rounding behavior may vary slightly.
- **Study notes:** Half-page tolerance explains intended quantization handling.

## `sources/base-system/systemd/src/test/test-list.c`
- **Purpose:** Exhaustive macro-level test for intrusive doubly linked list helpers.
- **Important symbols/config:** `LIST_*` operations (`PREPEND/APPEND/INSERT/REMOVE/JOIN/POP/CLEAR/FIND`), pointer topology assertions after each mutation.
- **Dependencies:** `list.h` macro suite.
- **Integration role:** Validates foundational container macros heavily reused across codebase.
- **Risks:** Very verbose, tightly coupled to exact macro semantics; easy to break with refactors.
- **Study notes:** Treat as executable specification for `list.h` behavior.

## `sources/base-system/systemd/src/test/test-load-fragment.c`
- **Purpose:** Large parser/integration testbed for unit fragment parsing and related helper logic.
- **Important symbols/config:** Covers `config_parse_exec`, log extra fields, capability/rlimit parsing, env file parsing, memory limits, template recursion checks, regex filter patterns, open-file parsing, refresh-on-reload flags, install printf specifiers.
- **Dependencies:** Broad: manager/unit lifecycle, parser modules, pcre2 optional, install/specifier/user/cgroup helpers.
- **Integration role:** Central regression net for unit-file syntax/semantics and parse-side invariants.
- **Risks:** High complexity and environmental gates (`cgroupfs`, pcre2, runtime dir, manager startup); failures can be noisy and cross-cutting.
- **Study notes:** Prioritize `config_parse_exec` and `install_printf` for parser semantics; `intro()` sets fake runtime/cgroup context.

## `sources/base-system/systemd/src/test/test-local-addresses.c`
- **Purpose:** Tests local address/gateway/outbound discovery; includes synthetic dummy-interface netlink setup.
- **Important symbols/config:** `local_addresses/local_gateways/local_outbounds`, `has_local_address`, netlink route/address message construction, preferred source (`RTA_PREFSRC`) replacement checks.
- **Dependencies:** `sd-netlink`, rtnetlink message APIs, sysctl helper (`disable_ipv6`).
- **Integration role:** Validates address-selection logic and route interpretation under controlled topology.
- **Risks:** Requires capabilities/kernel features (`dummy` link, netlink ops); timing/state sensitivity.
- **Study notes:** `local_addresses_with_dummy` is the deterministic core; plain `local_addresses` test is observational.

## `sources/base-system/systemd/src/test/test-locale-util.c`
- **Purpose:** Tests locale/keymap enumeration and validation helpers; dumps glyph mapping behavior.
- **Important symbols/config:** `get_locales`, `locale_is_valid/installed`, `get_keymaps`, `keymap_is_valid`, `glyph()` outputs.
- **Dependencies:** locale and keyboard data availability on host.
- **Integration role:** Sanity checks for localization and terminal-glyph utility layers.
- **Risks:** Host package/locale variability; some checks are intentionally permissive.
- **Study notes:** Keymap test skips on `-ENOENT`; glyph test is primarily diagnostic coverage.

## `sources/base-system/systemd/src/test/test-lock-util.c`
- **Purpose:** Tests lock-file creation/release semantics and generic lock timeout behavior.
- **Important symbols/config:** `make_lock_file_at`, `release_lock_file`, `lock_generic_with_timeout`, expected `-EBUSY/-EWOULDBLOCK/-ETIMEDOUT`.
- **Dependencies:** flock/fcntl lock implementation via `lock-util.h`, monotonic clock timing.
- **Integration role:** Verifies synchronization primitives used by state/transaction guards.
- **Risks:** Potential timing flakiness around timeout threshold; lock semantics can vary by filesystem.
- **Study notes:** `test_lock_generic_with_timeout_for_type()` currently exercises BSD path; intended type parameterization is present but underused.

