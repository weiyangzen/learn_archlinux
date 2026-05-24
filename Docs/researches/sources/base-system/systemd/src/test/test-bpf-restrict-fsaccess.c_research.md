# Research: sources/base-system/systemd/src/test/test-bpf-restrict-fsaccess.c

Source group: `group-008849-4060c5f220af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/test/generate-sym-test.py`
- **Purpose:** Generates a C test program that cross-checks exported symbols from `.sym` files, headers, and source definitions.
- **Important symbols/config:** `process_sym_file`, `process_header_file`, `process_source_file`; special-case handling for `sd_bus_object_vtable_format`; regex-based extraction of `_public_` symbols and macro-generated refs/unrefs.
- **Dependencies:** Python stdlib (`os`, `re`, `sys`, `pathlib`), input paths from argv (`sym file`, `source dir`, `headers...`).
- **Integration role:** Produces `test-libsystemd-sym.c` / `test-libudev-sym.c` used by Meson custom targets and symbol consistency tests.
- **Risks/study notes:** Heuristic regex parsing can miss unusual declarations/macros or formatting; behavior is tightly coupled to systemd coding patterns.

### `sources/base-system/systemd/src/test/meson.build`
- **Purpose:** Defines test build graph for `src/test`, including generated sources, test environment, and hundreds of test executables.
- **Important symbols/config:** `test_env`, `generate_sym_test_py`, `test_libsystemd_sym_c`, `test_libudev_sym_c`, `simple_tests`, `executables`, conditional blocks for static symbol tests.
- **Dependencies:** Meson options (`want_tests`, `want_slow_tests`, feature flags), many libs (`libseccomp`, `libselinux`, `openssl`, etc.), generated headers/sources.
- **Integration role:** Central orchestration point mapping source files to test binaries/suites and feature-gated execution behavior.
- **Risks/study notes:** Large declarative file is easy to regress via misplaced conditions/dependencies; symbol tests depend on generator assumptions and correct input path variables.

### `sources/base-system/systemd/src/test/nss-test-util.c`
- **Purpose:** Utility helpers for NSS-related tests: stringify `enum nss_status` and `dlopen` NSS modules.
- **Important symbols/config:** `nss_status_to_string`, `nss_open_handle`; fallback module path resolution (`dir/libnss_*.so.2` then system lookup).
- **Dependencies:** `dlopen/dlerror`, `access`, systemd helpers (`strjoina`, logging).
- **Integration role:** Shared support code for NSS tests that load modules dynamically and print readable status.
- **Risks/study notes:** Hardcoded `.so.2` suffix and path assumptions; runtime behavior depends on host NSS module layout.

### `sources/base-system/systemd/src/test/nss-test-util.h`
- **Purpose:** Public header for NSS test utilities.
- **Important symbols/config:** Declarations for `nss_status_to_string` and `nss_open_handle`.
- **Dependencies:** `<nss.h>`, shared type forward declarations.
- **Integration role:** Interface consumed by NSS tests (e.g., hosts/users tests).
- **Risks/study notes:** Minimal; API surface is intentionally small.

### `sources/base-system/systemd/src/test/test-acl-util.c`
- **Purpose:** Validates ACL helper behavior for adding UID ACL entries and toggling read-only/writable ACL/mode state.
- **Important symbols/config:** `fd_add_uid_acl_permission`, `fd_acl_make_read_only`, `fd_acl_make_writable`; uses temp files and shell tools for inspection.
- **Dependencies:** ACL support, external binaries (`capsh`, `getfacl`, `ls`, `stat`), user namespace behavior.
- **Integration role:** Regression coverage for file ACL manipulation used by systemd file handling paths.
- **Risks/study notes:** Environment-sensitive (ACL support on `/tmp`, privilege/userns conditions); heavy reliance on external commands.

### `sources/base-system/systemd/src/test/test-af-list.c`
- **Purpose:** Tests AF (address family) name↔number conversion tables.
- **Important symbols/config:** `af_to_name`, `af_from_name`, `af_names`, gperf-generated includes.
- **Dependencies:** Generated files `af-from-name.inc` / `af-to-name.inc`.
- **Integration role:** Guards correctness of protocol family mapping helpers used by parser/config code.
- **Risks/study notes:** Depends on generated table freshness and alignment with kernel AF constants.

### `sources/base-system/systemd/src/test/test-alloc-util.c`
- **Purpose:** Broad test suite for allocation macros/utilities, cleanup attributes, zeroing behavior, and size macros.
- **Important symbols/config:** `GREEDY_REALLOC*`, `memdup_*_multiply`, `MALLOC_ELEMENTSOF`, `MALLOC_SIZEOF_SAFE`, cleanup callback ordering tests.
- **Dependencies:** allocator behavior (`malloc_usable_size`), random bytes, compiler builtins, cleanup macro machinery.
- **Integration role:** Core validation for low-level allocation abstractions used across systemd.
- **Risks/study notes:** Some checks are allocator/compiler optimization dependent; intended to catch subtle UB/regression patterns.

### `sources/base-system/systemd/src/test/test-architecture.c`
- **Purpose:** Verifies architecture string conversions and runtime architecture/virtualization detection invariants.
- **Important symbols/config:** `architecture_from_string/to_string`, `uname_architecture`, `native_architecture`, `detect_virtualization`.
- **Dependencies:** host kernel/virtualization visibility, filename validity helper.
- **Integration role:** Confirms architecture naming contracts used in image/unit/path logic.
- **Risks/study notes:** Partial skips on privilege-limited virtualization probing.

### `sources/base-system/systemd/src/test/test-argv-util.c`
- **Purpose:** Tests process renaming behavior and CLI help-option detection.
- **Important symbols/config:** `rename_process`, `pid_get_comm`, `pid_get_cmdline`, `argv_looks_like_help`.
- **Dependencies:** forked subprocesses, privilege/container effects, optional Valgrind handling.
- **Integration role:** Validates process title manipulation and argument parsing utilities.
- **Risks/study notes:** `cmdline` verification is environment-dependent; kernel/task name length truncation is expected.

### `sources/base-system/systemd/src/test/test-arphrd-util.c`
- **Purpose:** Tests ARPHRD name↔number mapping utilities.
- **Important symbols/config:** `arphrd_to_name`, `arphrd_from_name`, boundary checks around `ARPHRD_VOID`.
- **Dependencies:** Linux `<linux/if_arp.h>` constants.
- **Integration role:** Ensures stable parsing/formatting for hardware type names.
- **Risks/study notes:** Kernel constant drift can require table updates.

### `sources/base-system/systemd/src/test/test-ask-password-api.c`
- **Purpose:** Smoke test for terminal password prompt API.
- **Important symbols/config:** `AskPasswordRequest`, `ask_password_tty`, `ASK_PASSWORD_CONSOLE_COLOR`.
- **Dependencies:** interactive TTY behavior and cancellation path.
- **Integration role:** Basic functional check for password prompting plumbing.
- **Risks/study notes:** Naturally interactive/cancel-prone; accepts `-ECANCELED` as valid outcome.

### `sources/base-system/systemd/src/test/test-async.c`
- **Purpose:** Tests async helpers for sync, fd close, and recursive remove operations.
- **Important symbols/config:** `asynchronous_sync`, `asynchronous_close`, `asynchronous_rm_rf`, polling wait loops.
- **Dependencies:** fork/reaper behavior, filesystem operations, timing (`usleep_safe`).
- **Integration role:** Validates detached async cleanup mechanisms used in runtime code.
- **Risks/study notes:** Timing-sensitive polling; subreaper scenarios explicitly covered to avoid zombie/missed events.

### `sources/base-system/systemd/src/test/test-audit-util.c`
- **Purpose:** Tests audit login UID/session retrieval for PIDs.
- **Important symbols/config:** `audit_loginuid_from_pid`, `audit_session_from_pid`, expected `-ENODATA` for PID 1.
- **Dependencies:** kernel audit state, `PidRef`.
- **Integration role:** Checks correctness of audit metadata helpers used in process introspection.
- **Risks/study notes:** Data may be unavailable by system policy; test treats absence as acceptable in specific paths.

### `sources/base-system/systemd/src/test/test-barrier.c`
- **Purpose:** Extensive IPC barrier synchronization test matrix (sync/wait/abort/exit semantics).
- **Important symbols/config:** `TEST_BARRIER` macro framework, `BASE_TIME`, alarm-based deadlock/timeout assertions.
- **Dependencies:** fork/signals/timers; slow-test gate and bare-metal requirement.
- **Integration role:** Stress-tests barrier state machine behavior under race-prone interprocess patterns.
- **Risks/study notes:** Highly timing-sensitive; intentionally skipped in virtualized/loaded environments to reduce false positives.

### `sources/base-system/systemd/src/test/test-binfmt-util.c`
- **Purpose:** Simple check that `binfmt_misc` is mounted and writable.
- **Important symbols/config:** `binfmt_mounted_and_writable()`.
- **Dependencies:** kernel binfmt_misc support and mount permissions.
- **Integration role:** Sanity guard for code paths relying on binfmt registration.
- **Risks/study notes:** Environment-specific; likely to fail/skip in restricted build containers.

### `sources/base-system/systemd/src/test/test-bitfield.c`
- **Purpose:** Comprehensive validation of bitfield macros across `uint8/16/32/64`.
- **Important symbols/config:** `BIT_SET`, `BITS_SET`, `SET_BIT(S)`, `CLEAR_BIT(S)`, `BIT_FOREACH`, compile-time constant checks.
- **Dependencies:** macro semantics and compiler constant-folding behavior.
- **Integration role:** Protects foundational bit operations used throughout systemd.
- **Risks/study notes:** Some constant-fold assertions gated for clang version quirks.

### `sources/base-system/systemd/src/test/test-bitmap.c`
- **Purpose:** Tests dynamic bitmap lifecycle, bit operations, iteration, copy/equality, and edge cases.
- **Important symbols/config:** `bitmap_set/unset/isset`, `bitmap_clear`, `BITMAP_FOREACH`, `bitmap_equal`, `bitmap_ensure_allocated`.
- **Dependencies:** bitmap module behavior for sparse/high indexes.
- **Integration role:** Verifies correctness of reusable bitmap container utilities.
- **Risks/study notes:** Good reference for expected semantics around `NULL` comparisons and empty bitmaps.

### `sources/base-system/systemd/src/test/test-blockdev-util.c`
- **Purpose:** Tests block device helpers: encryption detection, partition-scan state, partition node naming.
- **Important symbols/config:** `path_is_encrypted`, `blockdev_partscan_enabled_fd`, `partition_node_of`.
- **Dependencies:** udev enumeration (`sd_device_*`), `/dev` visibility, privileges/container constraints.
- **Integration role:** Covers storage/device utility behavior used by mount/partition management code.
- **Risks/study notes:** Many nonfatal skips/warnings for inaccessible devices or containerized paths.

### `sources/base-system/systemd/src/test/test-boot-timestamps.c`
- **Purpose:** Reads boot timing data from ACPI FPDT, EFI loader variables, and unified boot timestamp helper.
- **Important symbols/config:** `acpi_get_boot_usec`, `efi_loader_get_boot_usec`, `boot_timestamps`.
- **Dependencies:** firmware variable access, platform firmware support, privileges.
- **Integration role:** Validates boot timeline collection used in diagnostics/performance reporting.
- **Risks/study notes:** Commonly unavailable in VMs/containers; test degrades to skip when all sources inaccessible.

### `sources/base-system/systemd/src/test/test-bootspec.c`
- **Purpose:** Tests bootspec entry sorting, filename tries extraction, and entry lookup behavior.
- **Important symbols/config:** `boot_config_load`, `boot_filename_extract_tries`, `boot_config_find_entry`.
- **Dependencies:** temp filesystem fixtures under `/loader/entries`.
- **Integration role:** Regression coverage for boot loader entry parsing/ordering logic.
- **Risks/study notes:** Sorting expectations encode subtle precedence (sort-key, version, ID ordering).

### `sources/base-system/systemd/src/test/test-bpf-devices.c`
- **Purpose:** Validates cgroup BPF device access policies (closed/strict/major-based rules).
- **Important symbols/config:** `bpf_devices_*` APIs, policy helpers (`CGROUP_DEVICE_POLICY_*`), open() outcome checks.
- **Dependencies:** root privileges, cgroupfs, BPF support, memlock limits.
- **Integration role:** Tests enforcement correctness for device sandboxing.
- **Risks/study notes:** Host/device-node dependent; expected skips on unsupported kernels or restricted envs.

### `sources/base-system/systemd/src/test/test-bpf-firewall.c`
- **Purpose:** End-to-end test of BPF IP firewall compilation/loading and unit execution impact.
- **Important symbols/config:** `bpf_firewall_compile`, `config_parse_in_addr_prefixes`, custom pinned BPF test program.
- **Dependencies:** BPF/cgroup support, manager/unit runtime, root privileges, `ping`, non-container environment.
- **Integration role:** Verifies Service `IPAddressAllow/Deny` and custom filter path behavior in real unit lifecycle.
- **Risks/study notes:** Complex integration test; fragile in container/seccomp-limited contexts.

### `sources/base-system/systemd/src/test/test-bpf-foreign-programs.c`
- **Purpose:** Tests attaching externally pinned BPF programs via multiple unit options and hook combinations.
- **Important symbols/config:** `Test` matrix (`option_name`, `prog_type`, `attach_type`, `bpffs_path`), `config_parse_bpf_foreign_program`, `config_parse_ip_filter_bpf_progs`.
- **Dependencies:** BPF pinning in bpffs, manager/unit execution, root and cgroup support.
- **Integration role:** Ensures unit parser + runtime accept and apply foreign BPF programs consistently.
- **Risks/study notes:** Path parsing edge case (`:` in path) is explicitly tested; environment requirements are strict.

### `sources/base-system/systemd/src/test/test-bpf-restrict-fs.c`
- **Purpose:** Tests `RestrictFileSystems=` enforcement via BPF-backed filesystem restrictions.
- **Important symbols/config:** `config_parse_restrict_filesystems`, unit with `ExecStart=cat <path>`, pass/fail expectations with allow/deny tokens.
- **Dependencies:** BPF LSM support, memlock capability, cgroupfs, manager runtime.
- **Integration role:** Validates service-level filesystem access policy semantics.
- **Risks/study notes:** Sensitive to kernel feature availability and mounted fs types (`tracefs`, `debugfs`).

### `sources/base-system/systemd/src/test/test-bpf-restrict-fsaccess.c`
- **Purpose:** Helper binary for RestrictFileSystemAccess BPF tests; supports attach/check and mmap/mprotect probes.
- **Important symbols/config:** commands `attach`, `check`, `mmap-exec`, `anon-mmap-exec`, `mprotect-exec`; guarded BPF skeleton path under `#if BPF_FRAMEWORK && HAVE_LSM_INTEGRITY_TYPE`.
- **Dependencies:** libbpf runtime loading, restrict-fsaccess skeleton, dm-verity signature mode checks.
- **Integration role:** Provides controllable process for attaching/detaching LSM BPF and probing enforcement hooks.
- **Risks/study notes:** Dual-mode behavior (full BPF vs fallback probe-only) is important for interpreting test outcomes.

### `sources/base-system/systemd/src/test/test-bpf-token.c`
- **Purpose:** Smoke test for `bpf_token_create` via libbpf symbol wrapper.
- **Important symbols/config:** `dlopen_bpf`, `sym_bpf_token_create`, `/sys/fs/bpf` fd.
- **Dependencies:** `HAVE_LIBBPF`, kernel/libbpf token support.
- **Integration role:** Early warning for token API availability/regressions.
- **Risks/study notes:** Explicit skip path when syscall/symbol unsupported.

### `sources/base-system/systemd/src/test/test-btrfs.c`
- **Purpose:** Broad Btrfs utility test suite: subvol create/snapshot/remove, recursive ops, quota, physical offset mapping.
- **Important symbols/config:** `btrfs_subvol_*`, `btrfs_qgroup_*`, `btrfs_get_file_physical_offset_fd`, intro gate requiring `/var/tmp` on btrfs.
- **Dependencies:** btrfs filesystem, kernel ioctls, varying privilege requirements, external `btrfs` tool for cross-check.
- **Integration role:** High-coverage verification for btrfs-specific storage helpers used by systemd.
- **Risks/study notes:** Many code paths are privilege-dependent (`CAP_SYS_ADMIN`), with graceful skip/allow patterns.

### `sources/base-system/systemd/src/test/test-build-path.c`
- **Purpose:** Reports whether binary is run from build directory and prints build exec dir if found.
- **Important symbols/config:** `get_build_exec_dir`.
- **Dependencies:** build-path helper and runtime location.
- **Integration role:** Tiny diagnostic/smoke utility.
- **Risks/study notes:** Not assertion-heavy; mostly informational logging.

### `sources/base-system/systemd/src/test/test-bus-unit-util.c`
- **Purpose:** Massive parser acceptance/rejection matrix for transient unit property assignment to D-Bus messages.
- **Important symbols/config:** `test_transient_settings_one`, `bus_append_unit_property_assignment`, per-unit-type `TEST(...)` blocks, expected error prefixes (`-EINVAL`, `-ERANGE`, etc.).
- **Dependencies:** sd-bus connection, unit property parser implementations across many subsystems.
- **Integration role:** Central regression suite for transient property syntax/semantics.
- **Risks/study notes:** Very broad and string-driven; failures can indicate parser changes or stricter validation.

### `sources/base-system/systemd/src/test/test-bus-util.c`
- **Purpose:** Tests sd-bus slot destroy-callback registration and invocation.
- **Important symbols/config:** `sd_bus_request_name_async`, `sd_bus_slot_set/get_destroy_callback`, `destroy_callback`.
- **Dependencies:** system bus connectivity.
- **Integration role:** Validates callback lifecycle utility behavior in bus wrappers.
- **Risks/study notes:** Requires working bus; otherwise logs connection failure.

### `sources/base-system/systemd/src/test/test-calendarspec.c`
- **Purpose:** Extensive parser/normalizer/next-trigger tests for calendar specifications and timestamp forms.
- **Important symbols/config:** `calendar_spec_from_string/to_string/next_usec`, `test_one`, `test_next`, timezone manipulation via `TZ`.
- **Dependencies:** time parsing, timezone database behavior, DST edge handling.
- **Integration role:** Core correctness suite for timer/calendar scheduling semantics.
- **Risks/study notes:** Hardcoded expected timestamps make timezone handling explicit; intro unsets `TZ` for determinism.

### `sources/base-system/systemd/src/test/test-capability-list.c`
- **Purpose:** Tests capability name/number mappings and capability set string/strv conversions.
- **Important symbols/config:** `capability_to_name/from_name`, `capability_set_to_string/from_string`, `capability_set_to_strv`.
- **Dependencies:** kernel capability list bounds (`cap_last_cap`, `CAP_LIMIT`) and parser behavior.
- **Integration role:** Guards capability parsing/formatting APIs used by sandbox/security config code.
- **Risks/study notes:** Includes invalid/overflow token cases; masks unsupported bits via `all_capabilities()`.

### `sources/base-system/systemd/src/test/test-capability-util.c`
- **Purpose:** Integration tests for privilege drop, effective/ambient/bounding capability operations, and capability introspection.
- **Important symbols/config:** `drop_privileges`, `have_effective_cap`, `capability_ambient_set_apply`, `capability_get_ambient`, `pidref_get_capability`.
- **Dependencies:** root privileges, user namespace mode, `prctl`, `/proc/sys/kernel/cap_last_cap`.
- **Integration role:** Validates security-critical capability transitions and query helpers.
- **Risks/study notes:** Strongly environment-dependent; many tests intentionally skip when prerequisites are missing.

### `sources/base-system/systemd/src/test/test-cgroup-cpu.c`
- **Purpose:** Unit tests for `cgroup_cpu_adjust_period` quota/period normalization logic.
- **Important symbols/config:** `cgroup_cpu_adjust_period` with min/max period constraints and varied quota percentages.
- **Dependencies:** pure function math over `usec_t` constants.
- **Integration role:** Protects CPU quota period adjustment behavior in cgroup configuration.
- **Risks/study notes:** Compact but high-value invariants; good reference for expected edge-case clamping behavior.

