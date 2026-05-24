# Research: sources/base-system/systemd/src/test/test-compress-benchmark.c

Source group: `group-008850-8e212e273b16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/test/test-cgroup-mask.c`
- Purpose: Validates cgroup mask computation/aggregation across a synthetic unit tree and string/permission conversion helpers.
- Important symbols/configuration: `ASSERT_CGROUP_MASK`, `unit_get_own_mask()`, `unit_get_members_mask()`, `unit_get_siblings_mask()`, `unit_get_target_mask()`, `unit_get_enable_mask()`, `cg_mask_to_string()`, `cgroup_device_permissions_*`; manager defaults disable accounting to isolate test inputs.
- Dependencies: `manager.*`, `unit.*`, `cgroup*.h`, test data dir `test-cgroup-mask`.
- Integration role: Guards scheduler/resource-controller propagation logic used by unit loading and cgroup realization.
- Risks: Environment-sensitive (`.sd_booted`, cgroupfs availability, permission failures); assertions depend on exact controller semantics and ordering in string rendering.
- Study notes: Map expected mask transitions per node (`parent`, `nomem`, `root`) to understand difference between own/member/sibling/target/enable masks.

## FILE: `sources/base-system/systemd/src/test/test-cgroup-setup.c`
- Purpose: Exercises lifecycle ops for creating/attaching/trimming cgroups and path mapping.
- Important symbols/configuration: `cg_create`, `cg_create_and_attach`, `cg_attach`, `cg_trim`, `cg_kill_recursive`, `cg_pid_get_path(_shifted)`, `cg_get_path`; path normalization via `path_simplify`.
- Dependencies: `cgroup-setup.h`, `cgroup-util.h`, process/path helpers.
- Integration role: Verifies low-level cgroup tree mutations used by service manager runtime.
- Risks: Requires writable cgroup v2 and privileges; behavior differs in containers/root path edge cases.
- Study notes: Follow process movement (`here -> test_b -> test_a -> test_d`) and empty/non-empty checks.

## FILE: `sources/base-system/systemd/src/test/test-cgroup-util.c`
- Purpose: Broad conformance tests for cgroup path parsing, escaping, metadata lookup, keyed attributes, controller support, and cgroup-id FD reopening.
- Important symbols/configuration: `cg_path_*` family, `cg_escape/unescape`, `cg_split_spec`, `cg_slice_to_path`, `cg_shift_path`, `cg_get_keyed_attribute`, `BFQ_WEIGHT`, `cg_cgroupid_open`.
- Dependencies: cgroup util core plus `/proc`, `/sys/fs/cgroup`, pidref/process/stat/fd helpers.
- Integration role: Stabilizes parsing and introspection primitives heavily reused by higher-level unit/condition code.
- Risks: Many environment/privilege gates (`-ESRCH`, `-ENXIO`, inaccessible files, unsupported syscalls); possible flakiness from live `/proc` iteration.
- Study notes: Distinguish parsing APIs by output granularity (`unit`, `unit_full`, `unit_path`, `user_unit`, `slice`).

## FILE: `sources/base-system/systemd/src/test/test-chase-manual.c`
- Purpose: Manual CLI harness to exercise `chase()` behavior across flags/options.
- Important symbols/configuration: CLI options map to `CHASE_*` flags (`SAFE`, `NOFOLLOW`, `STEP`, `NONEXISTENT`, etc.); optional `--open` returns FD.
- Dependencies: `chase.h`, `options.h`, table/help formatter.
- Integration role: Debug/diagnostic utility for path-resolution semantics beyond automated tests.
- Risks: User-supplied roots/paths can produce permission-dependent outcomes.
- Study notes: Useful for reproducing tricky normalization/escape behavior interactively.

## FILE: `sources/base-system/systemd/src/test/test-chase.c`
- Purpose: Comprehensive automated tests for `chase`, `chaseat`, and wrappers (`open/stat/access/unlink/parent`) under symlinks, roots, relative paths, and safety flags.
- Important symbols/configuration: `CHASE_*` matrix (`PREFIX_ROOT`, `NONEXISTENT`, `SAFE`, `NOFOLLOW`, `PARENT`, `EXTRACT_FILENAME`, `STEP`, `PROHIBIT_SYMLINKS`, `MKDIR_0755`), `XAT_FDROOT`.
- Dependencies: filesystem/tempdir helpers, fd/path/stat utilities, user namespace checks.
- Integration role: Core correctness net for secure path traversal primitives used across systemd components.
- Risks: Behavior varies by privilege, namespace, fs hole support, symlink support; large surface may hide subtle regressions in flag interactions.
- Study notes: Read by scenario groups: root-clamping, symlink following policy, and return-path semantics versus opened FD target.

## FILE: `sources/base-system/systemd/src/test/test-chid.c`
- Purpose: Verifies CHID GUID generation from SMBIOS-like fields against known `fwupdtool hwids` outputs.
- Important symbols/configuration: `chid_calculate`, `CHID_SMBIOS_*` inputs, `actual_chids[CHID_TYPES_MAX]`.
- Dependencies: `chid.h`, EFI GUID comparison helpers.
- Integration role: Ensures deterministic hardware-ID derivation compatibility with external ecosystem expectations.
- Risks: Endianness-sensitive; skipped on big-endian.
- Study notes: Compare each CHID slot to documented field combinations in the comment block.

## FILE: `sources/base-system/systemd/src/test/test-chown-rec.c`
- Purpose: Tests recursive chown over mixed inode types and verifies ACL xattrs are removed/normalized.
- Important symbols/configuration: `path_chown_recursive`, ACL blobs via `system.posix_acl_access/default`, inode type checks after ownership changes.
- Dependencies: `chown-recursive.h`, xattr syscalls, tempdir/removal helpers.
- Integration role: Validates ownership/permission sanitation logic used in setup paths.
- Risks: Root-only and ACL/filesystem support dependent; skipped in unsupported/userns-single-user contexts.
- Study notes: Key invariant is ownership change without symlink traversal plus ACL removal on touched entries.

## FILE: `sources/base-system/systemd/src/test/test-clock.c`
- Purpose: Validates `clock_is_localtime()` parsing of `adjtime` contents and behavior against system `/etc/adjtime`.
- Important symbols/configuration: scenarios around third-line `UTC|LOCAL|unknown|missing`; temp file rewrite loop.
- Dependencies: `clock-util.h`, file I/O helpers.
- Integration role: Prevents timezone-mode misdetection in clock setup logic.
- Risks: System test path depends on `/etc/adjtime` readability and privilege model.
- Study notes: Parser defaults to UTC on ambiguity/missing data.

## FILE: `sources/base-system/systemd/src/test/test-color-util.c`
- Purpose: Regression tests for HSV↔RGB conversion, including boundaries and sector midpoint correctness.
- Important symbols/configuration: `hsv_to_rgb`, `rgb_to_hsv`, checks around `359.5/360`, grayscale (`delta==0`), wrapped hue branches.
- Dependencies: `color-util.h`.
- Integration role: Protects numeric/color conversion correctness for UI/visualization consumers.
- Risks: Floating-point tolerance assumptions; tests use bounded ranges for non-exact inverse checks.
- Study notes: Midpoint tests are targeted to catch per-sector ramp-direction regressions.

## FILE: `sources/base-system/systemd/src/test/test-compare-operator.c`
- Purpose: Tests parsing and evaluation of comparison operators across textual, fnmatch, and version/string modes.
- Important symbols/configuration: `parse_compare_operator`, `test_order`, `version_or_fnmatch_compare`, flags like `COMPARE_ALLOW_FNMATCH`.
- Dependencies: `compare-operator.h`.
- Integration role: Supports robust condition/expression parsing in config logic.
- Risks: Pointer-advancing parser semantics can surprise callers if reused incorrectly.
- Study notes: The `!=!=` case explicitly documents incremental parsing behavior.

## FILE: `sources/base-system/systemd/src/test/test-compress-benchmark.c`
- Purpose: Throughput/ratio benchmark for supported compression backends on different synthetic data patterns.
- Important symbols/configuration: `MAX_SIZE`, permutation sampler (`permute`/`PRIME`), `BenchmarkDataType`, runtime knobs `arg_duration`, `arg_start`.
- Dependencies: `compress.h`, random/time/process utilities.
- Integration role: Performance signal and stress coverage for compress/decompress routines.
- Risks: Non-deterministic timing and environment variability; assertions allow expected failures on small/random inputs.
- Study notes: Alternating random/zero regions in `BENCHMARK_DATA_RANDOM` probe mixed-compressibility behavior.

## FILE: `sources/base-system/systemd/src/test/test-compress.c`
- Purpose: Functional coverage for blob/stream compression APIs, prefix-decompression, sparse output behavior, and push APIs.
- Important symbols/configuration: `compress_blob/decompress_blob`, `decompress_startswith`, `compress_stream/decompress_stream`, `Compressor/Decompressor` push interfaces, sparse-file checks via `SEEK_HOLE`.
- Dependencies: compression backends, file/fd/io/path/temp helpers, external cat tools (`xzcat`, `lz4cat`, `zstdcat`, etc.) for stream verification.
- Integration role: Primary correctness suite for compression abstraction used by multiple subsystems.
- Risks: Backend/tool availability dependent; sparse assertions depend on filesystem hole support; some corruption-path checks accept multiple outcomes.
- Study notes: `CHASE_*` is not here; focus on API contracts for returned sizes, file type of opened fd, and failure modes (`ENOBUFS`, `EBADMSG`, `EFBIG`).

## FILE: `sources/base-system/systemd/src/test/test-condition.c`
- Purpose: Extensive coverage of `Condition*` evaluators across path, cgroup, host/version, firmware, security, virtualization, user/group, resource, env, os-release, PSI, credentials, modules.
- Important symbols/configuration: `condition_new/condition_test`, many `CONDITION_*` enums, comparator expressions, negation/trigger behavior, environment overrides (e.g., `SYSTEMD_ETC_MACHINE_INFO`).
- Dependencies: very broad platform utility surface (cgroup, EFI, DMI, MAC frameworks, virt detection, os-release, pressure, uid/group helpers).
- Integration role: Protects unit activation gating semantics and expression parser correctness.
- Risks: Highly environment-dependent, with many skip paths; live system state can change expected truth values.
- Study notes: Separate parser-validity tests (expect `EINVAL`) from capability/state tests (expect 0/1).

## FILE: `sources/base-system/systemd/src/test/test-conf-files.c`
- Purpose: Validates discovery/merging of config files across directories, suffix filters, masking rules, roots/fd roots, basename mode, and replacement insertion.
- Important symbols/configuration: `conf_files_list*`, flags `CONF_FILES_FILTER_MASKED`, `..._BY_EMPTY`, `..._BY_SYMLINK`, `CONF_FILES_REGULAR`, `CONF_FILES_BASENAME`, `conf_files_list_with_replacement`.
- Dependencies: conf-files/path/fs/temp helpers, symlink creation utilities.
- Integration role: Ensures deterministic drop-in precedence/masking behavior for config loading.
- Risks: Complex matrix; subtle path-root/symlink resolution interactions can regress ordering or masking.
- Study notes: Pay attention to how empty files/symlinks represent “masked” entries and how root-relative absolute links are treated.

## FILE: `sources/base-system/systemd/src/test/test-conf-parser.c`
- Purpose: Tests individual config value parsers plus full config-file parsing behavior (continuations, oversized lines, sections, drop-ins, symlink-following).
- Important symbols/configuration: `config_parse_*` helpers, large `config_file[]` fixtures, `config_parse`, `config_parse_standard_file_with_dropins_full`.
- Dependencies: parser core, file I/O/mkdir/rm, time utilities.
- Integration role: Guards parsing correctness and precedence rules for main configs + `.d` drop-ins.
- Risks: Boundary-heavy logic (line length limits, continuation rules, quoting/operator parsing) is regression-prone.
- Study notes: Cases `15..16` expect `-ENOBUFS`; drop-in test demonstrates precedence across `/usr/local`, `/usr`, `/run`, `/etc` plus filename shadowing.

