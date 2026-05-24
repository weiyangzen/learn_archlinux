# Research: sources/base-system/systemd/test/integration-tests/TEST-64-UDEV-STORAGE/deny-list-ubuntu-ci

Source group: `group-009003-ca911dad5536`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/integration-tests/TEST-64-UDEV-STORAGE/deny-list-ubuntu-ci`
- **Purpose:** Ubuntu CI-specific deny-list file for this test suite.
- **Current state:** Empty in the provided snapshot.
- **Integration role:** Acts as an override point to skip/deny flaky or unsupported cases on Ubuntu CI without changing the core test definitions.
- **Risks:** Empty deny-list means all tests defined elsewhere remain eligible; if Ubuntu-specific instability exists, failures won’t be masked here.
- **Study notes:** Check CI pipeline logic to confirm how this file is consumed (presence-only vs content-driven behavior).

### `sources/base-system/systemd/test/integration-tests/TEST-64-UDEV-STORAGE/meson.build`
- **Purpose:** Defines the udev storage integration-test matrix for `TEST-64-UDEV-STORAGE`, generating many VM-backed test variants with different virtual block topologies.
- **Important symbols/config:**
  - `name`: directory-based test suite name.
  - `udev_storage_tests`: accumulator of testcase definitions.
  - `udev_storage_test_template`: default testcase fields (`enabled: true`).
  - `qemu` + `devices`: probes available QEMU binary/devices; NVMe and virtio-scsi tests are conditionally enabled via `devices.contains(...)`.
  - Per-test `cmdline` and `qemu_args`: build mkosi drive definitions and QEMU topology.
  - Final `foreach testcase`: converts each testcase into `integration_tests` entries with:
    - unit runner command `/usr/lib/systemd/tests/testdata/units/@name@.sh`
    - `TEST_FUNCTION_NAME=testcase_<name>`
    - `vm: true`, per-test priority, sanitizer exclude regex (`multipathd`), and `enabled`.
- **Defined scenario families:**
  - `btrfs_basic`, `iscsi_lvm`, `lvm_basic`, `mdadm_basic`, `mdadm_lvm`
  - `long_sysfs_path` (deep PCI bridge chain to stress device-unit name length)
  - `multipath_basic_failover` (16 multipath devices × 4 paths)
  - `simultaneous_events` (priority 10)
  - `virtio_scsi_basic` (128 disks across 4 controllers)
  - `nvme_basic`, `nvme_subsystem`
  - `virtio_scsi_identically_named_partitions`
- **Dependencies:**
  - Meson DSL/runtime (`find_program`, `run_command`, loops/maps).
  - QEMU (`qemu-system-<arch>` or `qemu-kvm`) and specific device models.
  - Parent-provided `integration_test_template` / `integration_tests`.
  - mkosi argument plumbing (`mkosi-args`) and systemd integration test harness scripts.
- **Integration role:** This is the central data-driven generator for storage udev stress/regression tests in this suite; it wires declarative scenarios into executable systemd integration tests.
- **Risks:**
  - Capability detection depends on QEMU `-device help` output text, which may vary by version/build.
  - Large topologies (128 SCSI disks, multipath sets) can increase runtime/flakiness under constrained CI.
  - Sanitizer exclusion for `multipathd` suppresses known ASan noise and may hide real regressions nearby.
  - Quoted NVMe serial edge cases are intentional fuzz-like inputs; parsing/escaping behavior is sensitive.
- **Study notes:**
  - Read alongside `@name@.sh` to map each `testcase_*` function to its injected topology.
  - Verify how mkosi interprets `--drive=<id>:<size>::[:backend]` in these scenarios.
  - Track which cases are effectively disabled on your runner by checking resolved `enabled` flags.

