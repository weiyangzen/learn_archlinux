# Research: sources/virtualization-containers/qemu/docs/devel/testing/ci-runners.rst.inc

Source group: `group-036169-4263e158807c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/docs/devel/testing/acpi-bits.rst`
- **Purpose:** Describes QEMU’s BIOS-level ACPI/SMBIOS functional testing flow using a maintained `biosbits` fork.
- **Important symbols/config:** `tests/functional/test_acpi_bits.py`, `tests/functional/acpi-bits/bits-config/bits-cfg.txt`, `bits-tests/*.py2`, env vars `V=1`, `BITS_DEBUG=1`, `QEMU_TEST_QEMU_BINARY`, `PYTHONPATH`.
- **Dependencies:** QEMU functional-test harness, `biosbits` (`qemu-bits` branch), ACPICA, GRUB Python integration.
- **Integration role:** Host-side Python test builds a bits ISO, boots VM, parses logs, reports failures; guest-side `.py2` scripts run inside bits.
- **Risks:** Python 2.7 guest scripts are legacy; using wrong `biosbits` branch breaks expected behavior; log-parsing changes in host test can mask/alter failure detection.
- **Study notes:** New guest tests are typically added by copying upstream bits scripts, adding SPDX header, then patching; commit separation is explicitly recommended.

## `sources/virtualization-containers/qemu/docs/devel/testing/blkdebug.rst`
- **Purpose:** Documents `blkdebug`, a rule-based block-layer fault-injection driver for exercising error paths.
- **Important symbols/config:** Rule attributes `event`, `state`, `errno`, `sector`, `once`, `immediately`, `new_state`; events include `read_aio`, `write_aio`, `flush_to_os`, `flush_to_disk`.
- **Dependencies:** QEMU block driver stack, `qapi/block-core.json:BlkdebugEvent`, `qemu-io` breakpoint commands (`break`, `resume`, `wait_break`, `remove_break`).
- **Integration role:** Enables deterministic failure scenarios in tests (including ordered/concurrent request cases via state machine and breakpoints).
- **Risks:** Host-dependent numeric `errno` values; state-transition logic can become hard to reason about; `immediately=on` changes callback behavior (no completion callback).
- **Study notes:** Best used to target specific internal metadata I/O points rather than broad random failures.

## `sources/virtualization-containers/qemu/docs/devel/testing/blkverify.rst`
- **Purpose:** Explains `blkverify` protocol for correctness checking via mirrored I/O and readback comparison.
- **Important symbols/config:** `blkverify:<raw>:<test>` style usage (examples show `qemu-io` and VM install flows).
- **Dependencies:** Requires paired images with identical initial contents; tools like `qemu-io`, `qemu-img`, `qemu-system-*`.
- **Integration role:** Catches first observable data mismatch at read time, pinpointing corrupted sector location.
- **Risks:** Assumes “raw” side is trustworthy reference; won’t detect latent divergence until relevant reads occur.
- **Study notes:** Useful for narrowing corruption root cause before guest-visible crashes obscure origin.

## `sources/virtualization-containers/qemu/docs/devel/testing/ci-jobs.rst.inc`
- **Purpose:** Reference for CI/CD variables controlling QEMU GitLab pipeline creation and job behavior.
- **Important symbols/config:** Namespaces `QEMU_JOB_*`, `QEMU_CI_*`, `QEMU_CI_CONTAINER_TAG`, `QEMU_CI_UPSTREAM`; key runtime flags include `QEMU_CI`, `QEMU_CI_FUNCTIONAL`.
- **Dependencies:** GitLab CI variables and push options (`git push -o ci.variable=...`).
- **Integration role:** Central contract between contributors/maintainers and `.gitlab-ci` rules.
- **Risks:** Mis-set variables can overrun CI resources, skip intended coverage, or cause container-tag collisions across concurrent branch pipelines.
- **Study notes:** Alias patterns (`push-ci`, `push-ci-now`) are practical for repeatable local workflow.

## `sources/virtualization-containers/qemu/docs/devel/testing/ci-runners.rst.inc`
- **Purpose:** How-to for custom (non-shared) GitLab runners used by extra pre-merge jobs.
- **Important symbols/config:** `.gitlab-ci.d/custom-runners.yml`, `scripts/ci/setup/*` playbooks, `vars.yml` token config, runner tags.
- **Dependencies:** GitLab Runner agent, Ansible (tested minimum 2.8.0), host admin access.
- **Integration role:** Extends CI coverage to architectures/environments unavailable on shared runners.
- **Risks:** Incorrect tags prevent job routing; registration token handling is sensitive; machine setup often requires privileged operations.
- **Study notes:** Tag consistency with job definitions is critical (`ubuntu_20.04,aarch64` style).

## `sources/virtualization-containers/qemu/docs/devel/testing/ci.rst`
- **Purpose:** Top-level CI overview and gating context, then includes CI variables and custom runner docs.
- **Important symbols/config:** `.. include:: ci-jobs.rst.inc` and `ci-runners.rst.inc`.
- **Dependencies:** GitLab-centric CI plus linked project wiki status page.
- **Integration role:** Entry point for understanding how QEMU CI is triggered/tuned and where gating fits.
- **Risks:** Governance/process statements can age; operational details live mainly in included files.
- **Study notes:** Treat this as index/context, not detailed procedure source.

## `sources/virtualization-containers/qemu/docs/devel/testing/functional.rst`
- **Purpose:** Detailed guide for Python functional tests in `tests/functional`.
- **Important symbols/config:** Base classes `QemuBaseTest`, `QemuUserTest`, `QemuSystemTest`; env vars `QEMU_TEST_QEMU_BINARY`, `QEMU_TEST_KEEP_SCRATCH`, `QEMU_TEST_QMP_BACKDOOR`, asset/cache controls, skip controls (`QEMU_TEST_ALLOW_*`, `QEMU_TEST_FLAKY_TESTS`).
- **Dependencies:** Python `unittest`, TAP-compatible output behavior, `qemu_test` helpers, `QEMUMachine`.
- **Integration role:** Defines execution, logging layout, asset prefetching, and common skip/enable policy across functional suite.
- **Risks:** TAP-incompatible stdout from tests/subprocesses can break harness parsing; network asset dependency and cache correctness affect reliability.
- **Study notes:** Use class-level `Asset` declarations for timeout-safe precaching and reproducibility.

## `sources/virtualization-containers/qemu/docs/devel/testing/fuzzing.rst`
- **Purpose:** Architecture and workflow for QEMU device fuzzing using libFuzzer.
- **Important symbols/config:** Build flags `--enable-fuzzing` (+ ASan/UBSan), libFuzzer knobs (`-jobs`, `-workers`, `-max_len`, etc.), env vars `QEMU_FUZZ_ARGS`, `QEMU_FUZZ_OBJECTS`, lifecycle entrypoints `LLVMFuzzerInitialize`/`LLVMFuzzerTestOneInput`.
- **Dependencies:** Clang/libFuzzer toolchain, qtest/libqos, OSS-Fuzz integration files (`scripts/oss-fuzz/*`, generic configs header).
- **Integration role:** Supports target-specific and generic device fuzzers; continuous upstream fuzzing via OSS-Fuzz.
- **Risks:** In-process fuzzing requires robust state reset between runs; overly broad generic object matching dilutes per-device signal.
- **Study notes:** Crash reproducer tooling pipeline is documented end-to-end; valuable for converting fuzz crashes into upstream tests.

## `sources/virtualization-containers/qemu/docs/devel/testing/index.rst`
- **Purpose:** Toctree index for testing docs.
- **Important symbols/config:** Orders sections: `main`, `qtest`, `functional`, `acpi-bits`, `ci`, `fuzzing`, `blkdebug`, `blkverify`.
- **Dependencies:** Sphinx toctree structure.
- **Integration role:** Navigation hub for the testing documentation subtree.
- **Risks:** If entries drift from actual files, discoverability breaks.
- **Study notes:** Useful to understand documentation taxonomy quickly.

## `sources/virtualization-containers/qemu/docs/devel/testing/main.rst`
- **Purpose:** Comprehensive umbrella guide for QEMU test suites, execution modes, and contributing tests.
- **Important symbols/config:** Core make targets (`check`, `check-unit`, `check-qtest`, `check-functional`, `check-tcg`, `check-block`), `TIMEOUT_MULTIPLIER`, `QEMU_TEST_REGENERATE`, container/VM test knobs (`V=1`, `DEBUG=1`, `J=`), TSan and gcov sections.
- **Dependencies:** Meson, glib test framework, qtest/iotests infra, docker/podman, lcitool/libvirt-ci mappings, cross-compilers for TCG.
- **Integration role:** Canonical operational and contribution reference across unit, qtest, iotests, functional, containers, VM-based tests, sanitizers.
- **Risks:** Cross-platform caveats are easy to miss (Windows path/quoting/IO differences, blkdebug path delimiter issues); VM test images include known SSH keypair and must be isolated.
- **Study notes:** Strongly emphasizes reproducibility and regeneration workflows for golden-output test families.

## `sources/virtualization-containers/qemu/docs/devel/testing/qgraph.rst`
- **Purpose:** Explains QGraph, the libqos graph-driven abstraction for reusable cross-machine device tests.
- **Important symbols/config:** Node types (`QNODE_MACHINE`, `QNODE_DRIVER`, `QNODE_INTERFACE`, `QNODE_TEST`), edge relations (`CONSUMES`, `PRODUCES`, `CONTAINS`), command-line composition via `QOSGraphEdgeOptions` (`before_cmd_line`, `after_cmd_line`, `extra_device_opts`).
- **Dependencies:** libqos/qtest infrastructure and accurate machine/device naming as exposed by QEMU.
- **Integration role:** Decouples tests from specific machine/device CLI details; improves coverage by auto-discovering executable graph paths.
- **Risks:** Naming or edge-definition mistakes silently make tests unavailable; availability depends on selected `QTEST_QEMU_BINARY` capabilities.
- **Study notes:** Verbose `qos-test` graph dumps are the primary troubleshooting method for unavailable tests.

## `sources/virtualization-containers/qemu/docs/devel/testing/qtest.rst`
- **Purpose:** Introduces QTest framework, libqtest/libqos stack, and how to add/run qtests.
- **Important symbols/config:** `make check-qtest`; env vars `QTEST_QEMU_BINARY`, `QTEST_QEMU_ARGS`, `QTEST_QEMU_IMG`, `QTEST_QEMU_STORAGE_DAEMON_BINARY`, `QTEST_STOP`, `QTEST_LOG`.
- **Dependencies:** `tests/qtest/libqtest.c/.h`, glib test infra, QEMU test binaries.
- **Integration role:** Core device emulation test framework; foundation for higher-level libqos/QGraph-based tests.
- **Risks:** Manual debugging can be nontrivial due to subprocess QEMU spawning and environment-driven binary selection.
- **Study notes:** Use `make check-qtest V=1` to capture exact invocation for standalone reproduction.

