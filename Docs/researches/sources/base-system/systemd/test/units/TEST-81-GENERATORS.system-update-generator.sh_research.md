# Research: sources/base-system/systemd/test/units/TEST-81-GENERATORS.system-update-generator.sh

Source group: `group-009174-6ad9778f2327`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/units/TEST-75-RESOLVED.sh`
- **Purpose:** End-to-end integration suite for `systemd-resolved` + `resolvectl` + NSS (`resolve`, `myhostname`) across DNSSEC, service records, JSON APIs, cache/state/statistics output, delegation, static records, and multiple historical regressions.
- **Key symbols/config:** `setup()`, `restart_resolved()`, `monitor_check_rr()`, `run()/run_delv()`, many `testcase_*`; runtime config in `/run/systemd/resolved.conf.d/*.conf`, networkd dummy links `dns0/dns1/dns2`, Knot zones/trust anchors, varlink/dbus checks, nft-based stale-cache tests, `RefuseRecordTypes`, delegate files under `/run/systemd/dns-delegate.d/`.
- **Dependencies:** `knotc/keymgr`, `resolvectl`, `networkctl`, `dig/delv/host/jq/varlinkctl/busctl`, `nft`, `systemd-networkd`, `systemd-resolved`, test helpers from `test-control.sh` and `util.sh`.
- **Integration role:** Acts as the primary high-coverage resolved behavior contract in CI, including CLI/JSON/varlink parity and behavior across runtime reload/restart.
- **Risks:** High flakiness surface (timing, journal streaming, network device readiness, distro differences); many conditional skips/FIXMEs; mutable global state (`/etc/hosts`, trust anchors, resolver config) means cleanup correctness is critical.
- **Study notes:** Best read in layers: `setup` first, then “manual” pre-setup cases, then grouped `testcase_*` by feature area (NSS, DNSSEC, forwarding/EDE, JSON, nft stale, varlink monitor, wait-online).

### FILE: `sources/base-system/systemd/test/units/TEST-78-SIGQUEUE.sh`
- **Purpose:** Verifies queued realtime signals with payload (`--kill-value`) reach a unit main PID and accumulate in pending signal queue.
- **Key symbols/config:** `env --block-signal=SIGRTMIN+7`, repeated `systemctl kill --kill-value=...`, pending count check via `/proc/$PID/status` `SigQ`.
- **Dependencies:** modern `env` supporting `--block-signal`, `systemd-run/systemctl`.
- **Integration role:** Guards systemd kill-path behavior for queued RT signals.
- **Risks:** Only counts queued signals, not payload content; depends on kernel `/proc` semantics.

### FILE: `sources/base-system/systemd/test/units/TEST-79-PRESSURE.sh`
- **Purpose:** Validates PSI wiring into services via `MemoryPressureWatch`, `CPUPressureWatch`, `IOPressureWatch` and threshold encoding env vars.
- **Key symbols/config:** Checks `*_PRESSURE_WATCH` path writability and `*_PRESSURE_WRITE` equals base64 of `some 123000 2000000\0`.
- **Dependencies:** kernel PSI support and delegated cgroup pressure files; `systemd-run`, dynamic users.
- **Integration role:** Confirms manager-to-service env propagation for pressure notifications.
- **Risks:** Kernel/cgroup feature matrix causes skip-heavy behavior; generated temp scripts are runtime-critical.

### FILE: `sources/base-system/systemd/test/units/TEST-80-NOTIFYACCESS.sh`
- **Purpose:** Tests notify access transitions, status/error fields, notify-reload timeout behavior, bus error reporting, and fdstore persistence/pinning semantics.
- **Key symbols/config:** FIFO sync protocol (`sync_in/sync_out`) coordinating with companion units; checks `NotifyAccess`, `StatusText/Errno/BusError/VarlinkError`; fdstore tests using `systemd-notify --fd`.
- **Dependencies:** helper assertions from `util.sh`, preexisting `notify.service`, `reload-timeout.service`, fdstore-pin units.
- **Integration role:** Broad contract test for sd_notify control plane and descriptor-store lifecycle.
- **Risks:** Tight timing loops/substates can be flaky; assumes companion units and exact status strings.

### FILE: `sources/base-system/systemd/test/units/TEST-81-GENERATORS.debug-generator.sh`
- **Purpose:** Validates `systemd-debug-generator` output links/drop-ins for cmdline combinations in normal vs initrd modes.
- **Key symbols/config:** `ARGS` for `systemd.mask/wants`, `systemd.debug_shell`, `systemd.break`, `systemd.unit`, `rd.*`; verifies symlink topology in `$OUT_DIR/early`.
- **Dependencies:** `generator-utils.sh`, generator binary, `SYSTEMD_PROC_CMDLINE`, `SYSTEMD_IN_INITRD`.
- **Integration role:** Regression net for boot-time generator interpretation rules.
- **Risks:** Stateful cmdline accumulation in script can hide mistakes if not read carefully.

### FILE: `sources/base-system/systemd/test/units/TEST-81-GENERATORS.environment-d-generator.sh`
- **Purpose:** Ensures environment generator parses valid/invalid lines, expansions, defaults, long values, and user-session reload integration.
- **Key symbols/config:** writes `/run/environment.d/99-test.conf`, `check_environment()` sources output and asserts variable semantics.
- **Dependencies:** user manager for `testuser@.host`, generator binary.
- **Integration role:** Verifies environment-d parsing and user manager ingestion path.
- **Risks:** `source`-based validation depends on shell parsing compatibility with generator output.

### FILE: `sources/base-system/systemd/test/units/TEST-81-GENERATORS.fstab-generator.sh`
- **Purpose:** Comprehensive fstab-generator contract test across local/remote/initrd mounts, swap, fsck deps, and many `x-systemd.*` options.
- **Key symbols/config:** large fixture arrays (`FSTAB_GENERAL_*`, invalid/duplicate/minimal), deep validator `check_fstab_mount_units()`.
- **Dependencies:** `generator-utils.sh`, `systemd-escape`, container/initrd detection helpers.
- **Integration role:** Core behavioral spec for unit/symlink generation from fstab and kernel args.
- **Risks:** Very complex assertion logic; option-combination coverage is broad but still acknowledged as incomplete by comments.

### FILE: `sources/base-system/systemd/test/units/TEST-81-GENERATORS.getty-generator.sh`
- **Purpose:** Tests getty generator behavior for container, active consoles, built-in consoles, and `SYSTEMD_GETTY_AUTO` / `systemd.getty_auto`.
- **Key symbols/config:** synthetic `/dev/*` nodes and bind-mount override of `/sys/class/tty/console/active`; `check_*` helpers.
- **Dependencies:** `generator-utils.sh`, privilege to create device nodes and mount bind.
- **Integration role:** Ensures auto-getty policy mapping remains stable across environments.
- **Risks:** Host `/dev`/`sysfs` manipulation is intrusive and timing-sensitive.

### FILE: `sources/base-system/systemd/test/units/TEST-81-GENERATORS.run-generator.sh`
- **Purpose:** Verifies `systemd-run-generator` creates kernel-command-line units from `systemd.run*` args and action overrides.
- **Key symbols/config:** `check_kernel_cmdline_target()`, validations of `ExecStart`, `SuccessAction`, `FailureAction`.
- **Dependencies:** generator binary, `systemd-analyze verify`.
- **Integration role:** Protects cmdline-to-unit translation behavior for emergency command execution.
- **Risks:** Intentionally includes empty `ExecStart=` lines; parser edge behavior is sensitive.

### FILE: `sources/base-system/systemd/test/units/TEST-81-GENERATORS.sh`
- **Purpose:** Subtest dispatcher for all TEST-81 generator suites.
- **Key symbols/config:** `run_subtests` via `test-control.sh`.
- **Dependencies:** subtest naming conventions and harness.
- **Integration role:** Aggregation entrypoint used by the unit-test harness.
- **Risks:** Minimal; failures come from subtests.

### FILE: `sources/base-system/systemd/test/units/TEST-81-GENERATORS.system-update-generator.sh`
- **Purpose:** Tests `systemd-system-update-generator` behavior with/without `/system-update` and warning paths when boot target overridden.
- **Key symbols/config:** checks `early/default.target` link to `system-update.target`; grep for warning text in logged output.
- **Dependencies:** generator binary, writable `/system-update`.
- **Integration role:** Ensures offline-update boot redirection semantics.
- **Risks:** Warning string matching can break on message wording changes.

### FILE: `sources/base-system/systemd/test/units/TEST-82-SOFTREBOOT.sh`
- **Purpose:** Multi-boot stateful scenario validating soft-reboot persistence rules: fdstore carryover, surviving/non-surviving units, credentials, nextroot overlay transitions, logind signaling, udev sequencing, and reboot counters.
- **Key symbols/config:** state markers `/run/TEST-82-SOFTREBOOT.touch*`; `trigger_uevent()`, `check_device_property()`; extensive transient unit setup (`SurviveFinalKillSignal`, `IgnoreOnIsolate`, root image, credentials).
- **Dependencies:** dbus/busctl, logind, udev, overlayfs, systemd-run, journald, test helper assertions.
- **Integration role:** High-value regression suite for soft reboot orchestration correctness.
- **Risks:** Extremely timing- and environment-sensitive; persistent cross-boot state can leave residue on failure.

### FILE: `sources/base-system/systemd/test/units/TEST-84-STORAGETM.sh`
- **Purpose:** Tests `systemd-storagetm` exposing a file as NVMe/TCP target and data integrity through connect/read/compare.
- **Key symbols/config:** nvme-cli version/TLS skip logic, `SYSTEMD_NVME_UUID`, `nvme connect-all`, compare with `dd|cmp`.
- **Dependencies:** kernel modules `nvmet-tcp`, `nvme-tcp`, `nvme` CLI, `systemd-storagetm`.
- **Integration role:** Integration coverage for storage target manager + NVMe client stack.
- **Risks:** Kernel/module/CLI compatibility issues; known skip for nvme-cli 1.11 TLS bug.

### FILE: `sources/base-system/systemd/test/units/TEST-86-MULTI-PROFILE-UKI.sh`
- **Purpose:** Validates multi-profile UKI boot flow with TPM2 PCR-based unlock across profile transitions.
- **Key symbols/config:** reads `/run/systemd/stub/profile` (`ID=main/profile1/profile2`), prepares LUKS image + TPM enrollment, `bootctl set-default ...@profileX`, reboot chain.
- **Dependencies:** TPM2 support, `bootctl`, `ukify`, `cryptsetup`, `systemd-cryptenroll`, `systemd-cryptsetup`, `systemd-measure`.
- **Integration role:** Ensures UKI profile selection and TPM policy measurements remain coherent.
- **Risks:** Stateful reboot choreography; can strand future runs if boot default not reset (script handles reset on profile2).

### FILE: `sources/base-system/systemd/test/units/TEST-87-AUX-UTILS-VM.bind-volume.sh`
- **Purpose:** VM integration for `--bind-volume` / `machinectl bind-volume`/`unbind-volume` against StorageProvider.
- **Key symbols/config:** boot-time immutable volume vs runtime removable volume; checks `StorageImmutable` and `NoSuchStorage` errors.
- **Dependencies:** `systemd-vmspawn`, `machinectl`, `storagectl`, QEMU, kernel image, `mke2fs`, provider socket.
- **Integration role:** Exercises VM storage attach/remove API boundaries and policy enforcement.
- **Risks:** Heavy dependency stack and VM startup timing.

### FILE: `sources/base-system/systemd/test/units/TEST-87-AUX-UTILS-VM.bootctl.sh`
- **Purpose:** Large bootctl integration suite: install/remove/update/status, image/root/RAID discovery, secure boot checks, varlink API, UKI link/unlink lifecycle.
- **Key symbols/config:** reusable `basic_tests()`, ESP backup/restore, loop/RAID builders, `testcase_*` orchestrated by `run_testcases`.
- **Dependencies:** EFI environment for secureboot paths, `bootctl`, `ukify`, `mdadm`, filesystems, varlinkctl, helper scripts.
- **Integration role:** Primary compatibility net for bootctl CLI + varlink behavior across storage topologies.
- **Risks:** Intrusive ESP mutation; many privileged operations; environment-specific branches.

### FILE: `sources/base-system/systemd/test/units/TEST-87-AUX-UTILS-VM.coredump.sh`
- **Purpose:** End-to-end `systemd-coredump`/`coredumpctl` validation for privileged/unprivileged users, output modes, filtering, external storage, container forwarding, backtrace mode, and EnterNamespace symbolization.
- **Key symbols/config:** fake crash binaries, `MAKE_DUMP_SCRIPT`, extensive `coredumpctl` verb/option matrix, temporary coredump conf overrides.
- **Dependencies:** journald, coredump handler setup, optional container support, libdw version features.
- **Integration role:** Broad behavioral and regression coverage for crash capture and retrieval tooling.
- **Risks:** Very long/complex; journal rotation timing and environment variability are frequent failure points.

### FILE: `sources/base-system/systemd/test/units/TEST-87-AUX-UTILS-VM.detect-virt.sh`
- **Purpose:** Basic checks for `systemd-detect-virt` chroot/container detection paths.
- **Key symbols/config:** asserts non-container baseline, `SYSTEMD_IN_CHROOT` overrides, `unshare ... --container`.
- **Dependencies:** namespace support and `unshare`.
- **Integration role:** Sanity coverage for detect-virt modes.
- **Risks:** Minimal.

### FILE: `sources/base-system/systemd/test/units/TEST-87-AUX-UTILS-VM.modules-load.sh`
- **Purpose:** Tests `systemd-modules-load` parsing/normalization from config and kernel cmdline.
- **Key symbols/config:** invalid/duplicate lines, dash/underscore normalization checks, insertion/failure counting.
- **Dependencies:** `dummy` module availability, module load/unload rights.
- **Integration role:** Protects parser behavior and module dedup logic.
- **Risks:** Kernel module availability and host policy differences.

### FILE: `sources/base-system/systemd/test/units/TEST-87-AUX-UTILS-VM.mount.sh`
- **Purpose:** Comprehensive `systemd-mount/systemd-umount` integration: tmpfs, overlay, loop images, automount, properties, `--owner`, graceful options, and media-change behavior.
- **Key symbols/config:** transient unit checks, loop readiness waits, label/device/path unmount variants.
- **Dependencies:** loop devices, ext4/vfat tools, udev/systemd units, helper assertions.
- **Integration role:** High coverage for transient mount management UX and correctness.
- **Risks:** Race-prone around udev/device units and automount idle timers.

### FILE: `sources/base-system/systemd/test/units/TEST-87-AUX-UTILS-VM.pstore.sh`
- **Purpose:** Simulates pstore backends (EFI/ERST) and verifies `systemd-pstore` behavior for `Storage=none|external|journal` and `Unlink=yes|no`.
- **Key symbols/config:** synthetic `dmesg-*` file generators, restart loops, journal cursor-based validation, output tree checks under `/var/lib/systemd/pstore`.
- **Dependencies:** bind-mount over `/sys/fs/pstore`, restartable `systemd-pstore`.
- **Integration role:** Validates backend record reconstruction and storage policy handling.
- **Risks:** Service restart storms and filesystem simulation complexity.

### FILE: `sources/base-system/systemd/test/units/TEST-87-AUX-UTILS-VM.replace-storage.sh`
- **Purpose:** Tests varlink `MachineInstance.ReplaceStorage` hot-swap semantics for VM-attached volumes.
- **Key symbols/config:** runtime replace success twice (generation rotation), immutable boot-volume rejection, non-existent rejection, RW/RO fd mismatch (`EROFS`), unbind cleanup after replace.
- **Dependencies:** vmspawn/QEMU/StorageProvider/varlinkctl stack.
- **Integration role:** Regression coverage for runtime storage backend replacement path.
- **Risks:** FD passing semantics and QMP lifecycle make failures subtle.

### FILE: `sources/base-system/systemd/test/units/TEST-87-AUX-UTILS-VM.sh`
- **Purpose:** AUX-UTILS-VM subtest runner with pre-check for known unexpected journal pattern (`issue #38765` guard).
- **Key symbols/config:** scans journal for conflicted job log pattern, then `run_subtests`.
- **Dependencies:** harness and subtests.
- **Integration role:** Aggregate entrypoint with one early regression sentinel.
- **Risks:** Journal-grep false positives can fail whole suite early.

### FILE: `sources/base-system/systemd/test/units/TEST-87-AUX-UTILS-VM.storagectl.sh`
- **Purpose:** End-to-end `storagectl` and `mount -t storage*` behavior across fs/block providers, templates, varlink, create/open semantics, and read-only behavior.
- **Key symbols/config:** checks provider sockets, volume/template listing JSON, direct varlink calls, provider-prefixed mount specs (`fs:`, `block:`).
- **Dependencies:** non-container VM env, storage providers, loop/dissect tooling.
- **Integration role:** Contracts both CLI and provider protocol assumptions.
- **Risks:** Kernel/idmapped mount support and provider availability vary.

### FILE: `sources/base-system/systemd/test/units/TEST-87-AUX-UTILS-VM.sysctl.sh`
- **Purpose:** Tests `systemd-sysctl` strict/non-strict modes and wildcard/prefix application behavior.
- **Key symbols/config:** `--inline`, stdin config, `--prefix=/net/ipv4/conf/hoge`, negative-key (`-foo.bar`) tolerance.
- **Dependencies:** writable sysctls on dummy interface.
- **Integration role:** Validates parser/error policy and scoped application semantics.
- **Risks:** Sysctl key availability differs by kernel config.

### FILE: `sources/base-system/systemd/test/units/TEST-87-AUX-UTILS-VM.sysinstall.sh`
- **Purpose:** Installs a synthetic OS image via `systemd-sysinstall`, then validates ESP entries, linked UKI, bootloader artifacts, credentials, and seeded root files.
- **Key symbols/config:** local repart definitions, fake UKI built by `ukify`, `--set-credential=marker`, post-install mounted inspection.
- **Dependencies:** `systemd-sysinstall`, `systemd-repart`, `bootctl`, `ukify`, non-container loop/image tooling.
- **Integration role:** Covers automated install pipeline from definitions to boot artifacts.
- **Risks:** Many tooling assumptions; file-based target image flows can vary across versions.

### FILE: `sources/base-system/systemd/test/units/TEST-87-AUX-UTILS-VM.validatefs.sh`
- **Purpose:** Verifies `systemd-validatefs` against repart-generated partitions and validatefs xattrs, including expected-pass and expected-fail scenarios.
- **Key symbols/config:** partition definitions (`root/usr/usr-verity/home/esp/generic`), xattr dumps (`user.validatefs.*`), fake bind mount with manipulated xattrs.
- **Dependencies:** `systemd-repart`, `systemd-validatefs`, xattr tools.
- **Integration role:** Checks mount-point and partition metadata validation logic.
- **Risks:** xattr support on tmpfs/kernel version can alter test paths.

### FILE: `sources/base-system/systemd/test/units/TEST-87-AUX-UTILS-VM.vmspawn-drives.sh`
- **Purpose:** Validates vmspawn async QMP multi-drive and `--ephemeral` blockdev-create continuation flow.
- **Key symbols/config:** two scenarios: multi extra drives and ephemeral overlay; checks machine registration plus absence of QMP failure signatures in logs.
- **Dependencies:** vmspawn/QEMU/mke2fs/kernel image.
- **Integration role:** Regression net for async device setup ordering/retry paths.
- **Risks:** Log-text-based failure detection is brittle; startup timing sensitivity.

### FILE: `sources/base-system/systemd/test/units/TEST-87-AUX-UTILS-VM.vmspawn.sh`
- **Purpose:** Tests vmspawn QMP-varlink bridge and machinectl VM controls: pause/resume/poweroff/terminate, event subscription filtering, stress cycles, and multi-machine parallel operations.
- **Key symbols/config:** `wait_for_machine()`, varlink `MachineInstance.*`, `SubscribeEvents` capture files, repeated stress loops.
- **Dependencies:** vmspawn/QEMU/virtiofsd/kernel image/machinectl.
- **Integration role:** Broad control-plane validation for VM lifecycle management APIs.
- **Risks:** Highly asynchronous; nested virtualization and virtiofs support can gate behavior.

### FILE: `sources/base-system/systemd/test/units/TEST-88-UPGRADE.sh`
- **Purpose:** Downgrade/upgrade systemd packages via distro RPM sets and verify service health/timer stability across version transitions.
- **Key symbols/config:** package dirs `/usr/host-pkgs/{distro,devel}`, failed-unit baseline snapshot, `check_sd()` health gate, timer invariants (`TimersCalendar`, `NextElapseUSecRealtime`).
- **Dependencies:** `dnf`, host package repository, systemctl/loginctl/networkctl behavior after package churn.
- **Integration role:** Upgrade-path regression test rather than unit-level behavior test.
- **Risks:** Very environment/distro dependent; package transactions can leave host state altered if interrupted.

