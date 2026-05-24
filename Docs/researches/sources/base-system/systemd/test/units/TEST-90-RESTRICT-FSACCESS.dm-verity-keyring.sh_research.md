# Research: sources/base-system/systemd/test/units/TEST-90-RESTRICT-FSACCESS.dm-verity-keyring.sh

Source group: `group-009175-97bbcc361fed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/units/TEST-89-RESOLVED-MDNS.sh`
- **Purpose**: End-to-end mDNS/LLMNR browse test across two `systemd-nspawn` containers, validating discovery volume, filtering by interface index, parallel/sequential browse behavior, and recovery after network loss.
- **Important symbols/config**:  
  `SERVICE_TYPE_COUNT=10`, `SERVICE_COUNT=20`, randomized `CONTAINER_ZONE`, `CONTAINER_1/2`; transient nspawn override with `--network-zone`, `--overlay=/etc:...`, `--resolv-conf=replace-stub`; generated `.dnssd` service files; `flags=16785432` in varlink browse calls.
- **Dependencies**: `test-control.sh` (`run_testcases`), host/container `systemd-resolved`, `systemd-networkd`, `systemd-machined`, `varlinkctl`, `machinectl`, `resolvectl`, `networkctl`, bridge ifindex from `/sys/class/net/vz-*/ifindex`.
- **Integration role**: Stresses `io.systemd.Resolve.BrowseServices` varlink path plus network namespace/container plumbing; verifies host-side browse can see both peers and respects link reachability.
- **Risks**: JSON parsing via `grep/sed` is fragile vs format changes; hardcoded service expectations can race with discovery delays; Alpine skip indicates environment-specific NSS/mDNS fragility.
- **Study notes**: Focus on `run_and_check_services*` polling loop + trap cleanup for transient `systemd-run` units; compare `check_both` vs `check_first` semantics and ifindex=0 behavior.

## FILE: `sources/base-system/systemd/test/units/TEST-90-RESTRICT-FSACCESS.config.sh`
- **Purpose**: Validate `RestrictFileSystemAccess=` configuration paths in non-enforcing VM: default-noise behavior and expected precondition failure when `dm_verity.require_signatures` is off.
- **Important symbols/config**: `HELPER=/usr/lib/systemd/tests/unit-tests/manual/test-bpf-restrict-fsaccess`, journal cursor file, `disable_restrict_fsaccess()`, two testcases (`default_no_messages`, `no_require_signatures_helper`).
- **Dependencies**: `util.sh` (`kernel_supports_lsm`), `test-control.sh`, `journalctl`, `systemctl daemon-reexec`, optional `bpftool` BTF hook check.
- **Integration role**: Covers PID1 logging behavior and shared C precondition checks without enabling full BPF enforcement path.
- **Risks**: Log-match can be brittle if message wording changes; helper/bpftool absence turns checks into skips, reducing effective coverage.
- **Study notes**: This is a negative-path/guardrail test, not enforcement verification; read alongside `.enforce.sh` for full lifecycle.

## FILE: `sources/base-system/systemd/test/units/TEST-90-RESTRICT-FSACCESS.dm-verity-keyring.sh`
- **Purpose**: Verify trust via dedicated `.dm-verity` keyring (kernel v7.0+ path) while enforcing restrict-fsaccess checks.
- **Important symbols/config**: Loads mkosi cert into `%:.dm-verity` using `keyctl padd asymmetric`; `keyctl restrict_keyring`; helper `attach` handshake requires `LINK_IDS=` before proceeding.
- **Dependencies**: `util.sh`, BPF framework + BPF LSM + BTF hook presence, `openssl`, `keyctl`, `systemd-run` with `RootImage=/usr/share/minimal_0.raw`, helper binary.
- **Integration role**: Bridges userspace policy enforcement and kernel keyring trust path; proves signed verity execution survives with `.platform` intentionally empty.
- **Risks**: Keyring support varies by kernel; attach handshake can race/fail if helper exits early; skips under ASAN and unsupported kernels reduce matrix coverage.
- **Study notes**: Key design is “fail closed” before verity exec test; the handshake guard prevents false passes when BPF is not truly attached.

## FILE: `sources/base-system/systemd/test/units/TEST-90-RESTRICT-FSACCESS.enforce.sh`
- **Purpose**: Main enforcement test for RestrictFileSystemAccess BPF program: allow trusted rootfs/verity, block exec/mmap/mprotect from tmpfs, and validate anti-inspection guards.
- **Important symbols/config**:  
  Helper commands: `check`, `attach`, `mmap-exec`, `anon-mmap-exec`, `mprotect-exec`; captures `VERITY_MAP_ID`, `BSS_MAP_ID`, `PROG_IDS`, `LINK_IDS`; baseline tmpfs-exec precheck; guard checks via `bpftool ... show id`.
- **Dependencies**: `util.sh` (`kernel_supports_lsm`, `machine_supports_verity_keyring`), `dm_verity.require_signatures=1`, `bpftool`, helper binary, tmpfs mounts, `systemd-run RootImage`.
- **Integration role**: End-to-end policy verification across syscall hooks, verity trust, BPF object-ID protection, and PID1 ptrace hardening behavior.
- **Risks**: Heavy kernel/feature coupling causes many skip paths; environmental LSM interference can invalidate baseline; ptrace test depends on `/proc/1/maps` parsing and mapped address availability.
- **Study notes**: Cleanup/trap logic is central (detach-on-kill, unmounts, process cleanup). This file is the canonical behavioral spec for RestrictFSAccess enforcement.

## FILE: `sources/base-system/systemd/test/units/TEST-90-RESTRICT-FSACCESS.sh`
- **Purpose**: Parent dispatcher for TEST-90 subtests.
- **Important symbols/config**: Sources `test-control.sh`; uses `run_subtests`; writes `/testok`.
- **Dependencies**: Naming convention `TEST-90-RESTRICT-FSACCESS.*.sh`, execution framework in `test-control.sh`.
- **Integration role**: Aggregates config/enforcement/keyring subtests under one test entrypoint.
- **Risks**: If subtests are missing/misnamed, suite fails early.
- **Study notes**: Minimal wrapper; behavior is defined by discovered subtest files.

## FILE: `sources/base-system/systemd/test/units/TEST-91-LIVEUPDATE.sh`
- **Purpose**: Validate LUO/KHO fd-store preservation across `systemctl kexec`, including system manager, user manager, late-loaded units, nspawn service chains, and failure-state semantics.
- **Important symbols/config**: Gate on `/dev/liveupdate`; marker `luo_nboot=1`; `write_late_unit()` helper; variants `late`, `late-noreload`, `late-zerofds`; failure test unit with `FileDescriptorStorePreserve=on-success`; uses helper `/usr/lib/systemd/tests/unit-tests/manual/test-luo`.
- **Dependencies**: `util.sh` (`create_dummy_container`), `systemctl`, `run0`, `loginctl`, `machinectl`, nspawn template assets, liveupdate device permissions.
- **Integration role**: Exercises multi-boot state transfer contract between PID1 and shutdown path, and restoration/lazy-load semantics after reboot.
- **Risks**: Complex two-phase flow is timing-sensitive; relies on kernel/device support and test user setup; many transient files/units require reliable cleanup.
- **Study notes**: Read as state machine: first boot `store` + `kexec`, second boot `check`; explicit assertions around `NFileDescriptorStore` expose GC/reload/reexec corner cases.

## FILE: `sources/base-system/systemd/test/units/autorelabel.service`
- **Purpose**: Custom SELinux autorelabel unit suited for this test harness (avoids SELinux generator/target conflicts with forced `systemd.unit=` booting).
- **Important symbols/config**: `DefaultDependencies=no`, `ConditionSecurity=selinux`, `ConditionPathExists=|/.autorelabel`, `SuccessAction=reboot`; `ExecStart` disables enforcing then runs `fixfiles` and removes marker.
- **Dependencies**: SELinux-enabled environment, `fixfiles`, writable `/.autorelabel` workflow.
- **Integration role**: Provides deterministic relabel-once behavior in tests without entering generator-driven reboot loops.
- **Risks**: `TimeoutSec=infinity` can hang on relabel issues; temporary `enforce=0` is security-sensitive but intentional for relabel path.
- **Study notes**: The comments explain why standard SELinux units are incompatible in this harness; this unit is intentionally narrow-scoped.

## FILE: `sources/base-system/systemd/test/units/generator-utils.sh`
- **Purpose**: Shared helper library for generator tests (symlink checks, option parsing/filtering, environment simulation, initrd/container context helpers).
- **Important symbols/config**: `link_endswith`, `link_eq`, `opt_get_arg`, `in_initrd*`, `opt_filter`, and `run_and_list()` with optional bind-mount of fake `/proc/1/environ` via `PID1_ENVIRON`.
- **Dependencies**: `readlink`, `systemd-detect-virt`, `mount/umount`, generator binaries under test.
- **Integration role**: Standardizes generator invocation and output inspection across many test scripts.
- **Risks**: Temporary bind-mount over `/proc/1/environ` is invasive; failures can leave mount state dirty if interrupted unexpectedly.
- **Study notes**: `run_and_list()` is the core: clean output dirs, invoke generator with `(normal, early, late)` dirs, then list resulting tree.

## FILE: `sources/base-system/systemd/test/units/post.sh`
- **Purpose**: Post-suite journal sanity checks for known bad patterns.
- **Important symbols/config**: Grep-negation checks for validation errors, sd-bus close-after-fork warnings, and sd-executor serialization parse failures.
- **Dependencies**: `journalctl`, regex patterns tuned to known noisy lines (`test-varlink-idl` exception).
- **Integration role**: Global regression tripwire catching latent warnings/errors not tied to one testcase.
- **Risks**: Log text changes can cause false positives/negatives; broad grep may match unrelated noise.
- **Study notes**: Intended as lightweight smoke filter after all tests complete.

## FILE: `sources/base-system/systemd/test/units/test-control.sh`
- **Purpose**: Core shell test harness for subtest/testcase discovery, filtering, execution, signal propagation, and summary reporting.
- **Important symbols/config**:  
  Globals `_CHILD_PID`, `_PASSED_TESTS`; signal helpers `_trap_with_sig`, `_handle_signal`, `_wait_harder`; public APIs `run_subtests_with_signals`, `run_subtests`, `run_testcases`; env filters `TEST_MATCH_*`, `TEST_SKIP_*`.
- **Dependencies**: Bash function introspection (`declare -F`), naming conventions for scripts/functions.
- **Integration role**: Primary orchestrator used by many test entry scripts; encapsulates robust subprocess/signal behavior and selective execution.
- **Risks**: Regex-based skip/match can unintentionally include/exclude tests; trap inheritance issues require subshell execution (explicitly documented).
- **Study notes**: The subshell wrapper in `run_testcases` is a key safety mechanism preventing RETURN-trap “double free”-style effects.

## FILE: `sources/base-system/systemd/test/units/util.sh`
- **Purpose**: Broad utility library for shell tests: assertions, environment probes, container/image setup, reboot counter management, feature checks.
- **Important symbols/config**:  
  Assertion suite (`assert_ok/fail/eq/...`), `run_and_grep`, `get_cgroup_hierarchy`, `runas`, `create_dummy_container`, `can_do_rootless_nspawn`, `systemctl_final`, `kernel_supports_lsm`, `machine_supports_verity_keyring`, `install_extension_images`, locale helpers.
- **Dependencies**: Many host tools (`systemd-*`, `openssl`, `mksquashfs`, `veritysetup`, `setfattr/getfattr`, `pkcheck`, etc.) and test assets (mkosi key/cert, nspawn template).
- **Integration role**: Foundation layer reused across numerous unit tests, especially for feature gating and deterministic setup.
- **Risks**: Large surface area and external tool dependence can make failures environment-specific; some helpers are stateful/invasive (filesystems, system services, `/tmp` artifacts).
- **Study notes**: Treat as a shared test stdlib; when reading any test script, first map which `util.sh` helpers it depends on to understand hidden preconditions.

