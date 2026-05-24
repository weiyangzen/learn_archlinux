# Research: sources/base-system/systemd/test/units/TEST-68-PROPAGATE-EXIT-STATUS.sh

Source group: `group-009172-4b36c164ca19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/units/TEST-54-CREDS.sh`
- **Purpose:** End-to-end credential subsystem stress test for `systemd-creds`, service credential propagation, encrypted credentials, import/rename behavior, refresh-on-reload, user credentials, and mount-unit credential consumption.
- **Important symbols/config:** `run_with_cred_compare()`, `test_mount_with_credential()`, heavy use of `SetCredential=`, `LoadCredential=`, `ImportCredential=`, `LoadCredentialEncrypted=`, `RefreshOnReload=credentials`, varlink `io.systemd.Credentials.*`.
- **Dependencies:** `systemd-creds`, `systemd-run`, `systemctl`, `jq`, `varlinkctl`, `run0`, `systemd-notify`, `mount`, credential stores under `/run`/`/etc`, and optional OpenSSL build support.
- **Integration role:** Regression umbrella for credential features across manager, unit properties, kernel/firmware-provided creds, user manager, and credential refresh semantics.
- **Risks:** Highly environment-sensitive (virtualization mode, TPM/OpenSSL presence, kernel fw_cfg, timing/races); very broad cleanup surface in `/tmp`, `/run`, `/etc`; failures can be non-local due to accumulated state.
- **Study notes:** Read by feature blocks (cat/list, encrypt/decrypt, propagation, immutability, import/glob, refresh logic) rather than linearly.

### `sources/base-system/systemd/test/units/TEST-55-OOMD.sh`
- **Purpose:** Validates `systemd-oomd` pressure/swap policies, kill decisions, rule sets, config reload, kernel OOM accounting, and prekill hook behavior.
- **Important symbols/config:** Runtime drop-ins for `oomd.conf`, `-.slice`, `user@.service`; `test_basic()` core flow; testcases for `ManagedOOMPreference=avoid`, duration override, `OOMRules=`, `PrekillHookTimeoutSec`.
- **Dependencies:** PSI (`/proc/pressure`), cgroup v2 unified hierarchy, `systemd-oomd`, `oomctl`, `stress-ng`, `journalctl`, `ncat`, optional swap setup tools.
- **Integration role:** Ensures manager properties, oomd daemon config, journal diagnostics, and kill accounting properties (`ManagedOOMKills`, `OOMKills`, `Result`) stay consistent.
- **Risks:** Timing-dependent pressure generation and kill races; sanitizer overhead alters behavior; VM vs non-VM swap setup differences.
- **Study notes:** `test_basic()` defines expected survivor/victim pattern used repeatedly; ruleset tests verify both validation and runtime subscription behavior.

### `sources/base-system/systemd/test/units/TEST-58-REPART.sh`
- **Purpose:** Comprehensive `systemd-repart` validation: partition planning, deterministic UUID/layout, resizing, copy paths, formatting/encryption, verity, varlink API, sector sizes, compression, btrfs, crypttab/fstab generation, and regression issues.
- **Important symbols/config:** Architecture-specific GUID/UUID tables, fixed `seed`, dual-mode `OFFLINE=yes/no`, many `testcase_*` functions, strict `sfdisk` output assertions.
- **Dependencies:** `systemd-repart`, `sfdisk`, `losetup`, `udevadm`, `cryptsetup`, `openssl`, `veritysetup`, `systemd-dissect`, filesystem mkfs tools, `jq`, `varlinkctl`.
- **Integration role:** Cross-validates repart CLI and varlink against block layer, fs creation, dm-crypt/verity metadata, and generated system config files.
- **Risks:** Very high environment variance (container restrictions, tool versions, architecture, btrfs-progs versions); exact-size assertions can be fragile across low-level tool changes.
- **Study notes:** Start with `testcase_basic`, then thematic clusters: verity, copy/minimize, sector math, generation outputs, encryption/integrity.

### `sources/base-system/systemd/test/units/TEST-59-RELOADING-RESTART.sh`
- **Purpose:** Tests service state transitions around `RELOADING=1`, restart policy interactions, manager reload/reexec rate limiting, and `notify-reload` behavior.
- **Important symbols/config:** `wait_on_state_or_fail()`, synthetic units with `Type=notify`, `Restart=` variants, manager limits `ReloadLimitIntervalSec`/`ReloadLimitBurst`, `RestartMode=debug`.
- **Dependencies:** `systemctl`, `varlinkctl`, `journalctl`, shell scripts under `/run`.
- **Integration role:** Ensures manager does not leave units stuck in reloading, enforces reload/reexec throttling consistently across D-Bus/Varlink/CLI paths, and logs restart-debug diagnostics.
- **Risks:** Timing race between async reload/reexec loops and timeout thresholds.
- **Study notes:** The notify-reload helper script provides a clean arithmetic check (`ExecMainStatus=109`) for signal handling correctness.

### `sources/base-system/systemd/test/units/TEST-60-MOUNT-RATELIMIT.sh`
- **Purpose:** Verifies mount monitor rate-limiting does not break mount unit state tracking, daemon reexec handling, long-path mount units, and eventual cleanup.
- **Important symbols/config:** `testcase_issue_20329`, `testcase_issue_23796`, `testcase_long_path`, `testcase_mount_ratelimit`; journald `RateLimitBurst=0` override.
- **Dependencies:** `systemctl`, `mount/umount`, `journalctl`, dynamic mount helper injection (`mount.mytmpfs`).
- **Integration role:** Protects mount event ingestion path (`/proc/self/mountinfo`) from overload regressions.
- **Risks:** Relies on generating rate-limit state; slower infra may not hit threshold and follows conditional path.
- **Study notes:** Distinguishes “manager thinks mounted” vs actual `mountpoint` checks, which is key for correctness.

### `sources/base-system/systemd/test/units/TEST-62-RESTRICT-IFACES.sh`
- **Purpose:** Sets up network namespaces/veth topology and runs predefined unit tests for interface restriction features.
- **Important symbols/config:** `setup()`/`teardown()`, altname creation, kernel/version and `-BPF_FRAMEWORK` gating, sequential start of `TEST-62-RESTRICT-IFACES-{1..5}.service`.
- **Dependencies:** `ip` tooling with netns/veth support, kernel >=5.7, systemd with BPF framework enabled.
- **Integration role:** Acts as harness for service-level interface restriction unit definitions.
- **Risks:** Depends on kernel/network namespace capabilities; partial cleanup can leak namespaces/links without trap.
- **Study notes:** Real logic sits in the referenced service units; this file is topology and orchestration glue.

### `sources/base-system/systemd/test/units/TEST-63-PATH.sh`
- **Purpose:** Validates path unit trigger limiting, activation detail metadata, glob trigger behavior, job queuing semantics, and race fixes.
- **Important symbols/config:** Uses `test63*.path/service` units; checks `Result=trigger-limit-hit`, `ActivationDetails` via `busctl`, and lock-based race reproducer for PR #30768.
- **Dependencies:** `systemctl`, `busctl`, `flock`, `timeout`, helper assertions from `util.sh`.
- **Integration role:** Guards correctness of path-trigger scheduling, dependency job insertion, and missed-event race handling.
- **Risks:** Timing-sensitive loops around rapid retrigger and deactivation.
- **Study notes:** The PR #30768 scenario is the most instructive concurrency model in this script.

### `sources/base-system/systemd/test/units/TEST-64-UDEV-STORAGE.sh`
- **Purpose:** Large storage-stack validation for udev symlink/device-unit consistency across NVMe, SCSI, multipath, LVM, btrfs, iSCSI, mdadm, and high-concurrency partition churn.
- **Important symbols/config:** Core helpers `helper_check_device_symlinks`, `helper_check_udev_watch`, `check_device_unit(s)`, plus many `testcase_*` handlers selected by `TEST_FUNCTION_NAME`.
- **Dependencies:** Broad toolchain (`udevadm`, `lsblk`, `sfdisk`, `multipath`, `lvm`, `cryptsetup`, `btrfs`, `iscsiadm`, `tgtadm`, `mdadm`, `mkfs.*`, `swapon`, etc.).
- **Integration role:** Central integration test for udev storage rule behavior and systemd device unit mapping under churn/failover.
- **Risks:** Extremely environment/distribution-sensitive; many skip branches; high chance of flakiness from timing, daemon readiness, and external tooling behavior.
- **Study notes:** Treat helper functions as invariant checks, and each testcase as a targeted reproducer for known bug classes.

### `sources/base-system/systemd/test/units/TEST-65-ANALYZE.sh`
- **Purpose:** Exhaustive CLI behavior/regression suite for `systemd-analyze` verbs, parsing, validation modes, security scoring, offline/root usage, rate limiting, and policy/profile handling.
- **Important symbols/config:** Massive verb coverage (`blame`, `plot`, `dot`, `dump`, `verify`, `security`, `cat-config`, `condition`, `timestamp`, `image-policy`, `unit-shell`, etc.), custom security JSON, `check()` helper for syscall filter output.
- **Dependencies:** `systemd-analyze`, `systemctl`, `jq`, `timedatectl`, optional `ELFUTILS` and TPM2 capabilities, chroot/mount support for some checks.
- **Integration role:** Serves as API/UX stability net for `systemd-analyze` across privileged/unprivileged, online/offline, and file vs unit-name contexts.
- **Risks:** Very broad surface with many optional feature gates; output-format assertions can break on wording changes.
- **Study notes:** Best read by verb category; this script encodes expected exit-code policy distinctions (`verify` warnings vs errors, recursive modes).

### `sources/base-system/systemd/test/units/TEST-66-DEVICE-ISOLATION.sh`
- **Purpose:** Smoke test for device isolation enforcement persistence across daemon reload/reexec.
- **Important symbols/config:** Starts `TEST-66-DEVICE-ISOLATION-device-isolation.service`, inspects `/tmp/TEST-66-DEVICE-ISOLATION.serviceresults` for expected denial text and absence of sentinel.
- **Dependencies:** `systemctl`, shell grep checks.
- **Integration role:** Quick regression check that isolation constraints stay effective after manager lifecycle operations.
- **Risks:** Assumes deterministic output strings in results file.
- **Study notes:** Minimal harness; behavior is mostly defined in the referenced service unit.

### `sources/base-system/systemd/test/units/TEST-67-INTEGRITY.sh`
- **Purpose:** Tests `systemd-integritysetup` generation/activation via `/etc/integritytab` across multiple dm-integrity algorithms and optional separate data device.
- **Important symbols/config:** `test_one(algorithm,separate_data)`, `DM_NAME/DM_SERVICE`, udev rule tweaks (debug + lowered loop link priority), generator path checks.
- **Dependencies:** `integritysetup`, `losetup`, `mkfs.ext4`, `blkid`, `modprobe`, `/proc/crypto`, `udevadm`, systemd generator reload.
- **Integration role:** Verifies integrity mapping lifecycle from manual format/open to generator-driven service activation and device discoverability.
- **Risks:** Kernel crypto module availability and dm/loop ordering races; script includes mitigations but still timing-sensitive.
- **Study notes:** The pre-`modprobe crypto-*` logic explains a real flake class and is key context.

### `sources/base-system/systemd/test/units/TEST-68-PROPAGATE-EXIT-STATUS.sh`
- **Purpose:** Confirms `OnSuccess=`/`OnFailure=` handlers receive correct `MONITOR_*` environment propagation for normal, transient, template, and shared-success/failure wiring.
- **Important symbols/config:** `wait_on_state_or_fail()`, generated units and checker scripts `/tmp/check_on_success.sh` and `/tmp/check_on_failure.sh`, template `%n` expansion.
- **Dependencies:** `systemctl`, `systemd-run`, shell env validation.
- **Integration role:** Ensures orchestration units can reliably consume upstream result metadata.
- **Risks:** Fast transient unit completion can race with state polling if timeouts are tight.
- **Study notes:** Good reference for exact expected monitor variables and values.

### `sources/base-system/systemd/test/units/TEST-69-SHUTDOWN.py`
- **Purpose:** Pexpect-based functional test of `shutdown -r`, broadcast visibility on another TTY, `shutdown --show`, and cancellation behavior.
- **Important symbols/config:** Two pseudo-consoles via `script` + `login -f root`, regex extraction of scheduled date and TTY, Debian/Ubuntu skip (workaround for known bug).
- **Dependencies:** Python `pexpect`, `script`, `login`, `shutdown`.
- **Integration role:** Validates user-facing shutdown UX and cross-terminal messaging semantics.
- **Risks:** PTY prompt matching/timeouts are brittle across distro/login differences; explicit distro skip already present.
- **Study notes:** Uses real interactive session semantics instead of mocked command output, increasing end-user fidelity.

### `sources/base-system/systemd/test/units/TEST-70-TPM2.creds.sh`
- **Purpose:** Verifies TPM2-encrypted credentials remain usable under sandboxing (`PrivateDevices=yes`) for both `LoadCredentialEncrypted=` and `SetCredentialEncrypted=`.
- **Important symbols/config:** Temporary plaintext/encrypted files; `systemd-creds encrypt --with-key=tpm2`; `systemd-run ... systemd-creds cat`.
- **Dependencies:** TPM2-capable `systemd-creds` setup and `systemd-run`.
- **Integration role:** Focused credential decryption path test in constrained service environment.
- **Risks:** Hard dependency on TPM2 availability/configuration.
- **Study notes:** Very small but high-signal test for one regression class.

### `sources/base-system/systemd/test/units/TEST-70-TPM2.cryptenroll.sh`
- **Purpose:** Extensive `systemd-cryptenroll` exercise for password/recovery/TPM2 enrollment, slot wiping semantics, PIN workflows, and argument validation failures.
- **Important symbols/config:** `cryptenroll_wipe_and_check()`, temp LUKS image + `/tmp/password`, repeated `--wipe=*` scenarios, TPM2 unlock/enroll with `--tpm2-public-key=` suppression.
- **Dependencies:** `cryptsetup`, `systemd-cryptenroll`, TPM2 support, shell tooling; architecture skip on `ppc64le`.
- **Integration role:** Regression coverage for keyslot lifecycle and TPM2 integration behavior from enroll to unlock to wipe.
- **Risks:** External libcryptsetup/platform instability explicitly noted; TPM2 environment sensitivity.
- **Study notes:** Negative test block at end documents parser/constraint expectations and is useful for CLI contract understanding.

