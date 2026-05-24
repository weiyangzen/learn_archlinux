# Research: sources/base-system/systemd/test/test-network-generator-conversion.sh

Source group: `group-008898-a4564ea1ea03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/.gitignore`
- Purpose: Keeps generated/local test artifacts out of git (`.testdir`, `test.log`) and prevents accidentally tracking fake runtime trees (`/dev`, `/run`, `/sys`).
- Important symbols/configuration: Exact ignored paths are hardcoded and scoped to this test directory.
- Dependencies: Git ignore behavior.
- Integration role: Supports reproducible test runs by allowing scripts to create disposable filesystem trees.
- Risks: Leading `/` entries are repo-root-relative in `.gitignore`; if intended as local test subpaths, semantics can be misunderstood.
- Study notes: Check how test scripts create these paths and whether ignore scope matches where artifacts are actually emitted.

## FILE: `sources/base-system/systemd/test/create-sys-script.py`
- Purpose: Regenerates `test/sys-script.py` from the current `test/sys/` tree and verifies generated output reconstructs the same filesystem structure.
- Important symbols/configuration: `OUTFILE_HEADER`, `OUTFILE_FUNCS`, `OUTFILE_MAIN`, `OUTFILE_MODE`; handlers `handle_dir/link/file`; verification helpers `verify_*`.
- Dependencies: Python stdlib (`os`, `stat`, `tempfile`, `subprocess`, `filecmp`), existing `sys/` fixture directory.
- Integration role: Fixture compiler for udev/sysfs-oriented tests that need a scripted fake sysfs builder.
- Risks: Relies on `exec`-style generated code correctness and string escaping (`escape_single_quotes`); symlink/file mode mismatches can break verification.
- Study notes: Key flow is `process_sysdir()` -> write script -> run script in temp dir -> `verify_script()`.

## FILE: `sources/base-system/systemd/test/hwdb-test.sh`
- Purpose: Validates `systemd-hwdb update` behavior on both valid and intentionally bad hwdb data sets.
- Important symbols/configuration: `SYSTEMD_LOG_LEVEL=info`, `SYSTEMD_HWDB_UPDATE_BYPASS=0`, temp root `$D`, two phases (“good” then “bad” properties).
- Dependencies: Executable `systemd-hwdb`, `mktemp`, `cp`, project `hwdb.d` and `test/hwdb.d`.
- Integration role: Dist test ensuring parser warnings/errors contract and `hwdb.bin` generation.
- Risks: Interprets stderr strictly; behavioral/logging changes can cause false failures.
- Study notes: Exit code expectations differ by phase: good data requires no stderr; bad data requires warnings but zero exit.

## FILE: `sources/base-system/systemd/test/integration-test-setup.sh`
- Purpose: Common setup/finalize hook for integration tests, including package install and snapshot handling.
- Important symbols/configuration: Verbs `setup|finalize`; `STATE_DIRECTORY/inprogress`; distro switch on `/usr/lib/os-release` `ID`; optional btrfs snapshot.
- Dependencies: `busctl`, `systemctl`, package managers (`pacman/apt/zypper/dnf`), optional `btrfs`.
- Integration role: Normalizes test VM/container state and restores status display behavior around test lifecycle.
- Risks: Host/package-manager coupling; snapshot logic depends on btrfs availability/layout; reboot-job detection gates cleanup.
- Study notes: The `/snapshot` guard enforces running inside a pristine post-soft-reboot environment.

## FILE: `sources/base-system/systemd/test/meson.build`
- Purpose: Central Meson test wiring for this directory (registration, conditional enablement, install-time test data packaging).
- Important symbols/configuration: `want_tests`, `install_tests`, `conf.get(...)` feature gates, `executables_by_name`, `integration_tests`, Meson version branches (`<1.3.0` vs `>=1.3.0`).
- Dependencies: Many built binaries (`systemd-*`, `udevadm`, `bootctl`, etc.), `rpm/rpmspec`, optional `git`, `rsync`.
- Integration role: Defines suites (`dist`, `udev`, `tmpfiles`, `network`, etc.), installs scripts/data/units, and handles integration-test tree install quirks.
- Risks: High matrix complexity; version-conditional install behavior and symlink handling are fragile across distro Meson versions.
- Study notes: This file is the authoritative map of which tests run under which feature flags.

## FILE: `sources/base-system/systemd/test/networkd-test.py`
- Purpose: Large integration suite for `systemd-networkd` and `systemd-resolved` behavior across bridge, DHCP, DNS routing, hostname/timezone, and matching logic.
- Important symbols/configuration: Module setup/teardown (`setUpModule`, `tearDownModule`), `NETWORK_UNITDIR`, `NETWORKD_WAIT_ONLINE`, `RESOLV_CONF`, utility mixin `NetworkdTestingUtilities`, test classes (`BridgeTest`, `DnsmasqClientTest`, `NetworkdClientTest`, `MatchClientTest`, `UnmanagedClientTest`).
- Dependencies: Root/system services (`systemctl`, `networkctl`, `resolvectl`, `journalctl`, `ip`), optional `dnsmasq`, temp mounts (`tmpfs`), virtualization/container behavior checks.
- Integration role: End-to-end validation of runtime networking state transitions and generated resolver/network state, including failure diagnostics.
- Risks: Flaky timing/race sensitivity; intrusive host-network manipulation; container-specific skips/workarounds; requires careful cleanup.
- Study notes: `ClientTestBase.do_test()` is the core harness; most scenarios are parameterized around it.

## FILE: `sources/base-system/systemd/test/rule-syntax-check.py`
- Purpose: Lightweight syntax validator for udev rule files using regex clause checks.
- Important symbols/configuration: Regex sets (`no_args_tests`, `args_tests`, `no_args_assign`, `args_assign`, `program_assign`, `comma_separated_group_re`), mandatory comma-separated clause policy.
- Dependencies: Python `re`, input file list from argv.
- Integration role: Dist sanity check to catch malformed rules before runtime tests.
- Risks: Regex-based parser is intentionally conservative and may reject valid-but-unexpected forms or future syntax extensions.
- Study notes: Handles line continuations and quoted commas; reports first invalid clause per line.

## FILE: `sources/base-system/systemd/test/run-unit-tests.py`
- Purpose: Test runner wrapper for `test/unit-tests/test-*` scripts with pass/skip/fail summary and optional artifact capture.
- Important symbols/configuration: CLI flags `--unsafe`, `--artifact_directory`, `--skip`; skip codes `77` and `127`; optional `colorama`.
- Dependencies: Python stdlib, executable test scripts under `unit-tests`.
- Integration role: Unified local/CI entry point for shell/python unit-style tests in this subtree.
- Risks: Assumes executable tests and conventional return codes; binary/non-UTF8 output needs fallback handling.
- Study notes: `ARTIFACT_DIRECTORY` env auto-wires output archival for failed tests.

## FILE: `sources/base-system/systemd/test/sd-script.py`
- Purpose: Expands fake sysfs with many SCSI disk (`sd*`) and partition entries for scale/performance-style udev testing.
- Important symbols/configuration: `SD`/`MySD` classes for name↔major:minor mapping, large `disk_template`/`part_template`, loop from disk index `2` (`sdc`) up to target count.
- Dependencies: Existing fake sys tree from `sys-script.py`; filesystem write permissions.
- Integration role: Synthetic data generator layered atop base sysfs fixture to stress block-device enumeration paths.
- Risks: Uses `exec()` on formatted templates; partial creation if missing prerequisites; Python3 has no `cmp`, so `__cmp__` path is unsafe if invoked.
- Study notes: Designed for incremental reruns with larger `<num>` to append more entries.

## FILE: `sources/base-system/systemd/test/test-bootctl-json.sh`
- Purpose: Verifies `bootctl list` JSON output parseability and selected path/device query behaviors.
- Important symbols/configuration: `--json=pretty|short`, optional `jq` checks, expected `-R/-RR` exit code either success or `80`.
- Dependencies: `bootctl`, `python3 -m json.tool`, optional `jq`, block-device environment for root-device checks.
- Integration role: Regression/smoke coverage for machine-readable `bootctl` output and path printing.
- Risks: Environment-dependent (ESP/boot path layout, block device backing) can alter branch coverage.
- Study notes: Includes regression checks tied to a specific upstream PR discussion.

## FILE: `sources/base-system/systemd/test/test-compare-versions.sh`
- Purpose: Validates `systemd-analyze compare-versions` operators, textual output, and numeric exit codes.
- Important symbols/configuration: Tests symbolic and mnemonic operators (`lt`, `<`, etc.); expects returns `12`, `0`, `11` for `<`, `==`, `>`.
- Dependencies: `systemd-analyze`.
- Integration role: Guards CLI contract for version comparison semantics used by scripts/tooling.
- Risks: Hardcoded exit-code contract can break if CLI semantics change.
- Study notes: Covers both success/failure command status and stdout message forms.

## FILE: `sources/base-system/systemd/test/test-fstab-generator.sh`
- Purpose: Golden-output test harness for `systemd-fstab-generator` across many input scenarios and initrd/non-initrd modes.
- Important symbols/configuration: `test_one()` pipeline, expected dir selection (`.container`, `.sysroot` suffixes), normalization of host-dependent symlinks/content.
- Dependencies: Generator binary, testdata tree, `diff`, `find`, `sed`, `systemd-detect-virt`, `/usr/sbin` tools like `fsck`.
- Integration role: Protects generator translation logic from regressions in emitted unit files/drop-ins.
- Risks: Host-environment differences (`/mnt` symlink, installed unit files) require normalizations and skips; still potentially flaky on unusual hosts.
- Study notes: Compares both file lists and file contents, with special handling for dead symlinks packaged as empty files.

## FILE: `sources/base-system/systemd/test/test-link-abi.py`
- Purpose: ABI policy gate for built ELF objects: GLIBC symbol version ceiling and forbidden hard NEEDED deps.
- Important symbols/configuration: `--baseline` (default `2.34`), regexes `GLIBC_RE`/`NEEDED_RE`, allowed prefix sets (`LIBC_LIB_PREFIXES`, `GCC_LIB_PREFIXES`, `INTERNAL_LIB_PREFIXES`).
- Dependencies: `readelf`, ELF inputs from Meson target list.
- Integration role: Enforces portability/stability constraints and discourages accidental third-party link-time deps.
- Risks: Prefix allowlists need maintenance for toolchain/lib naming changes; skips non-ELF silently.
- Study notes: Checks only imported (`UND`) symbols, avoiding false positives from exported symbols.

## FILE: `sources/base-system/systemd/test/test-network-generator-conversion.sh`
- Purpose: Validates `systemd-network-generator` conversion of kernel `ip=` cmdline formats, including valid and invalid permutations.
- Important symbols/configuration: `run_network_generator`, `check_dhcp`, `check_one_dhcp`, `check_one_interface_dhcp`, `check_one_long`, large command-line test vectors.
- Dependencies: Generator binary, shell tools (`grep`, `sed`, `diff`, `mktemp`), testdata expected outputs.
- Integration role: Regression safety for dracut-style cmdline parsing and resulting `.network` generation.
- Risks: Complex parsing transformations (especially IPv6 bracket/colon rewriting) can mask edge cases; strict stderr policy may break on new warnings.
- Study notes: First validates against golden files, then performs directive-level assertions on generated units.

## FILE: `sources/base-system/systemd/test/test-rpm-macros.sh`
- Purpose: Exercises `macros.systemd` expansion behavior through `rpmspec --parse`.
- Important symbols/configuration: `mk_mini_spec`, tests for `%systemd_requires`, `%systemd_ordering`, argument arity validation, `%*_create_package` emitted shell snippet checks.
- Dependencies: `rpm`, `rpmspec`, `pkg-config`, built `src/rpm/macros.systemd`.
- Integration role: Ensures packaging macros remain loadable and semantically stable for downstream RPM specs.
- Risks: Depends on external rpm feature support (`%load`) and exact macro expansion text, which can differ by rpm version.
- Study notes: Includes explicit negative tests (expected parse failure) for wrong argument counts.

## FILE: `sources/base-system/systemd/test/test-shutdown.py`
- Purpose: Interactive shutdown/reboot functional test via pseudo-terminal automation.
- Important symbols/configuration: `pexpect.spawn`, login/session choreography, `shutdown -r`, `shutdown --show`, cancel flow, reboot confirmation, final `poweroff`.
- Dependencies: `pexpect`, target command providing boot/login console (typically container/VM wrapper), screen, systemd utilities.
- Integration role: End-to-end validation of logind shutdown UX/messages and behavior across reboot cycle.
- Risks: Highly timing-sensitive prompt matching; assumes exact prompt strings and root login flow; fragile in localized/custom console environments.
- Study notes: Failure path attempts graceful SIGTERM first, then force terminate to avoid leaked test environment.

## FILE: `sources/base-system/systemd/test/test-systemctl-enable.sh`
- Purpose: Comprehensive behavioral test for `systemctl enable/disable/reenable/link` semantics in an isolated `--root` tree.
- Important symbols/configuration: Massive scenario matrix: aliases, templates/default instances, instance links, masked units, specifier expansion in `[Install]`, relative symlink cleanup, path-vs-name operations.
- Dependencies: `systemctl`, `systemd-id128`, filesystem symlink behavior, `uname`, optional `SYSTEMD_OS_RELEASE` override.
- Integration role: Regression harness for unit-file installation logic and symlink graph management.
- Risks: Very broad script; failures can be hard to localize without logs; subtle filesystem/path semantics differ across environments.
- Study notes: `islink()` helper plus many negative tests document expected failure modes as much as success paths.

## FILE: `sources/base-system/systemd/test/test-systemd-tmpfiles.py`
- Purpose: Validates parser, specifier expansion, content writing, cleanup semantics, base64 decoding, and ACL behavior for `systemd-tmpfiles`.
- Important symbols/configuration: `test_line`, `test_invalids`, `test_valid_specifiers`, `test_hard_cleanup`, `test_base64`, `test_conditionalized_execute_bit`; skip logic for unsafe `/tmp` ownership.
- Dependencies: `systemd-tmpfiles` executable passed in argv, optional Python `systemd.id128`, optional ACL tooling (`getfacl`), user/group databases.
- Integration role: CLI contract and semantics test for tmpfiles rule processing in both system and `--user` modes.
- Risks: Environment-sensitive (`/tmp` owner, ACL support, machine-id availability, uid/gid lookups) and thus skip-heavy.
- Study notes: Good reference for supported `%` specifiers and expected unresolved/invalid rule failure behavior.

## FILE: `sources/base-system/systemd/test/test-sysusers.sh.in`
- Purpose: Template-driven test harness for `systemd-sysusers`, covering normal, stdin/inline/replace modes, login.defs boundary behavior, and unhappy-path errors.
- Important symbols/configuration: Meson-substituted variables (`@SYSTEMD_TEST_DATA@`, `@NOLOGIN@`, `@SYSTEM_UID_MAX@`, etc.), `prepare_testdir`, `preprocess`, `compare`, `skip_nis`.
- Dependencies: `systemd-sysusers`, testdata files (`test-*.input`, expected passwd/group/shadow/error files), shell tools (`diff`, `sed`, `find`).
- Integration role: Ensures deterministic account/group file generation and error reporting across libc and config variants.
- Risks: Output diffing is strict; libc-specific error text handled only for known glibc/musl divergence; depends on template substitutions being correct.
- Study notes: Login boundary logic toggles with `@ENABLE_COMPAT_MUTABLE_UID_BOUNDARIES@`; symlinked `login.defs` is explicitly tested.

