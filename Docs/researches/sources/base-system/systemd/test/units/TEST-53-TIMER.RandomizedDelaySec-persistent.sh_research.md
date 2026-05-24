# Research: sources/base-system/systemd/test/units/TEST-53-TIMER.RandomizedDelaySec-persistent.sh

Source group: `group-009171-38cd41042409`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/units/TEST-36-NUMAPOLICY.sh`
- **Purpose:** Validates systemd `NUMAPolicy=`/`NUMAMask=` behavior for PID1 config, unit files, and `systemd-run`, including NUMA and non-NUMA hosts.
- **Important symbols/config:** `writePID1NUMAPolicy`, `writeTestUnitNUMAPolicy`, `systemctlCheckNUMAProperties`, `startStrace` (`set_mempolicy` tracing), `startJournalctl` (error-path assertions), `sleepAfterStart=3`.
- **Dependencies:** `systemctl`, `systemd-run`, `journalctl`, `strace`, `/sys/devices/system/node/*`, cgroup/journal availability.
- **Integration role:** End-to-end manager+unit property contract test; checks both exposed properties (`systemctl show`) and kernel syscall-level effects.
- **Risks:** Timing fragility (`sleep`), regex dependence on `strace` output variants, host NUMA topology differences, sanitizer skip path (`ASAN_OPTIONS`).
- **Study notes:** Good reference for expected policy semantics: `default/local` ignore mask at syscall layer; `bind/interleave` require mask; selected invalid cases should fail with specific log or `ExecMainStatus=242`.

### `sources/base-system/systemd/test/units/TEST-38-FREEZER.sh`
- **Purpose:** Tests freezer API and state machine via D-Bus, `systemctl freeze/thaw`, recursive slice behavior, external cgroup freeze changes, and watchdog interaction.
- **Important symbols/config:** `dbus_freeze*`, `check_freezer_state`, `check_cgroup_state`, testcases (`testcase_recursive`, `testcase_preserve_state`, `testcase_watchdog`).
- **Dependencies:** cgroup v2 freezer files (`cgroup.freeze`, `cgroup.events`), `busctl`, `systemctl`, `systemd-run`, helper harness `test-control.sh`.
- **Integration role:** Verifies consistency between systemd unit properties (`FreezerState`, `CanFreeze`) and kernel cgroup freezer flags.
- **Risks:** Races around intermediate states (`freezing|thawing`) mitigated with polling/timeout; assumes writable cgroup freezer interface.
- **Study notes:** Encodes nuanced parent/child semantics (`frozen-by-parent` vs explicit `frozen`) and stop-denial for frozen units.

### `sources/base-system/systemd/test/units/TEST-43-PRIVATEUSER-UNPRIV.sh`
- **Purpose:** Exercises unprivileged user-unit sandboxing (`PrivateUsers`, `PrivateTmp`, `Protect*`, namespaces, mounts, root dirs, extension dirs).
- **Important symbols/config:** Heavy use of `runas testuser systemd-run --user ...`; checks both success and expected-failure paths with `(! ...)`.
- **Dependencies:** user namespaces enabled (skips on AppArmor restriction), `unsquashfs`, `unshare`, overlayfs support probe, utilities from `util.sh`.
- **Integration role:** Regression/security coverage for rootless service isolation features and their interactions.
- **Risks:** Kernel/distro feature variance (overlayfs-in-userns, namespace restrictions), possible environmental side effects (`/tmp/img*`, bind mounts).
- **Study notes:** Good matrix for “should still work unprivileged” vs “must be blocked” expectations on filesystem, network, hostname, clock, kernel knobs/logs.

### `sources/base-system/systemd/test/units/TEST-44-LOG-NAMESPACE.sh`
- **Purpose:** Verifies journal namespace creation/listing/isolation with `LogNamespace=`.
- **Important symbols/config:** Creates `foobar`/`foobaz` via `systemd-run`; validates with `journalctl --list-namespaces`, namespace-specific reads, and negative match in default namespace.
- **Dependencies:** `journalctl`, `jq`, writable journal namespace storage.
- **Integration role:** Confirms per-service log routing into separate namespaces and discoverability APIs.
- **Risks:** Relies on journal sync timing and clean output assumptions.
- **Study notes:** Compact smoke test for namespace lifecycle and visibility.

### `sources/base-system/systemd/test/units/TEST-45-TIMEDATE.sh`
- **Purpose:** Broad timedate/timesyncd/timedated functional suite: CLI, timezone switching, `/etc/adjtime` edge cases, NTP toggling/signals, network NTP server propagation, alternate file paths.
- **Important symbols/config:** `testcase_timezone`, `testcase_adjtime`, `testcase_ntp`, `testcase_timesyncd`, `testcase_timedated_alternate_paths`; assertion helpers poll D-Bus/journal state.
- **Dependencies:** `timedatectl`, `busctl`, `journalctl`, `jq`, optional `networkctl`, `systemd-timesyncd`, `systemd-networkd`, helper libs.
- **Integration role:** Cross-component contract test between CLI, `org.freedesktop.timedate1`, `org.freedesktop.timesync1`, service activation, and config file effects.
- **Risks:** Environment-sensitive (containers/VM handling, networkd presence), time/race sensitivity mitigated by retries.
- **Study notes:** Strong coverage of malformed `/etc/adjtime` normalization and “signal emitted only on actual change” behavior.

### `sources/base-system/systemd/test/units/TEST-46-HOMED.sh`
- **Purpose:** Large integration suite for `systemd-homed` and `userdbctl`: lifecycle, auth/keyring, resize/rebalance, blobs, SSH login, aliases, quota/subareas, signatures, fscrypt backend.
- **Important symbols/config:** `inspect`, `wait_for_state`, many `testcase_*` functions (`basic`, `blob`, `userdbctl`, `ssh`, `quota`, `subarea`, `sign`, `fscrypt`).
- **Dependencies:** `homectl`, `userdbctl`, `run0`, `jq`, `ssh/sshd`, `polkit`, optional fs features (`btrfs`, `fscrypt`), helper binaries/scripts.
- **Integration role:** End-to-end validation of home-record semantics across CLI, NSS/userdb, PAM/SSH, storage backends, and policy layers.
- **Risks:** Very environment-dependent; many conditional skips; broad filesystem/kernel coupling; long runtime and cleanup complexity.
- **Study notes:** Valuable as behavior spec for advanced homed features (`--member-of` parsing, blob constraints, signing-key trust model, area semantics).

### `sources/base-system/systemd/test/units/TEST-50-DISSECT.DDI.sh`
- **Purpose:** Tests DDI mounting helper and `systemd-repart --make-ddi` outputs for confext/sysext with signatures.
- **Important symbols/config:** DDI mount smoke (`mount -t ddi`), confext/sysext image creation with cert/key, `systemd-confext refresh`, `systemd-sysext refresh`.
- **Dependencies:** `mount.ddi` helper, `systemd-repart`, `systemd-dissect`, `openssl`, `mksquashfs`.
- **Integration role:** Verifies generated images are consumable by extension managers and signature trust path via `/run/verity.d`.
- **Risks:** Requires crypto/tooling presence; cleanup order affects host merged state.
- **Study notes:** Focused bridge test from image build to runtime extension activation.

### `sources/base-system/systemd/test/units/TEST-50-DISSECT.dissect.sh`
- **Purpose:** Core dissection test matrix for raw/GPT images, verity/signature flows, root/mount image policies, extension images/directories, vpick, reload semantics, attach/detach/discover, copy APIs.
- **Important symbols/config:** Extensive use of `systemd-dissect`, `systemd-run -P`, `RootImage*`/`MountImages`/`ExtensionImages`, policy strings, many generated unit files `testservice-50*`.
- **Dependencies:** dm-verity stack (`veritysetup`, `dmsetup`), `squashfs-tools`, `unsquashfs`, `varlinkctl`, `polkit` (for unpriv paths), kernel feature checks.
- **Integration role:** High-coverage integration/regression suite for image mounting and extension overlay machinery.
- **Risks:** Highly timing/kernel/distro sensitive; many moving mounts/mapper devices; potential flakiness around dm/overlay behaviors.
- **Study notes:** Treat as executable spec for property parsing, policy enforcement, vpick update behavior on reload, and reuse of pre-opened verity devices.

### `sources/base-system/systemd/test/units/TEST-50-DISSECT.encrypted.sh`
- **Purpose:** Validates image policy recognition for encrypted root partitions with and without inline integrity.
- **Important symbols/config:** Two repart definitions (`Integrity=off` then `Integrity=inline`), matching `systemd-dissect --validate --image-policy`.
- **Dependencies:** `systemd-repart`, `systemd-dissect`.
- **Integration role:** Targeted policy classification test (`encrypted` vs `encryptedwithintegrity`).
- **Risks:** Minimal; depends on repart encryption support in environment.
- **Study notes:** Good minimal repro for encrypted-policy gating.

### `sources/base-system/systemd/test/units/TEST-50-DISSECT.mountfsd.sh`
- **Purpose:** Tests privileged/unprivileged image dissection via `systemd-mountfsd` and `systemd-nsresourced`, including namespace resource allocation and policy-enforced mounting.
- **Important symbols/config:** Preconditions for sockets/libbpf/kernel/polkit; varlink `AllocateUserRange` scenarios (`delegateContainerRanges`, `type=self`, `mapForeign`); unprivileged `systemd-run -M testuser@ --user` image usage.
- **Dependencies:** `systemd-mountfsd.socket`, `systemd-nsresourced.socket`, `varlinkctl`, `run0`, `openssl`, verity/signature support.
- **Integration role:** Security boundary test for delegated user namespaces + image mount authorization paths.
- **Risks:** Strong kernel/polkit/LSM dependency; can be skipped on unsupported systems; careful cleanup required.
- **Study notes:** Demonstrates how mount options are blocked unless explicitly authorized via polkit rule keyed on `mount_options`.

### `sources/base-system/systemd/test/units/TEST-50-DISSECT.sh`
- **Purpose:** Parent orchestrator for `TEST-50-DISSECT*` subtests; prepares minimal images, GPT layouts, verity/signature partitions, exports shared env.
- **Important symbols/config:** Architecture-to-GUID map; `MINIMAL_IMAGE*` exports; OpenSSL config generation; loop/sfdisk/udev writes; `run_subtests`.
- **Dependencies:** `test-control.sh`, `util.sh`, `openssl`, `sfdisk`, `losetup`, `udevadm`, `/usr/share/minimal*`.
- **Integration role:** Common fixture builder and cleanup hub for the entire dissect suite.
- **Risks:** Low-level block operations and loop-device timing; architecture mapping must stay aligned with spec constants.
- **Study notes:** Key place to understand shared test artifacts (`minimal_0.raw/.verity/.roothash/.gpt/.usr.gpt`).

### `sources/base-system/systemd/test/units/TEST-50-DISSECT.sysext.sh`
- **Purpose:** Exhaustive sysext behavior suite focusing on mutable modes, overlay semantics, root redirection (`--root`), symlink/vpick handling, refresh-skip behavior, and cert loading.
- **Important symbols/config:** Helper library (`prepare_root`, `prepare_extension_*`, `run_systemd_sysext`, `extension_verify*`), many isolated subshell scenarios.
- **Dependencies:** `systemd-sysext`, `mksquashfs`, `openssl` (verity image case), mount/overlay support, optional kernel listmount features.
- **Integration role:** Detailed behavioral spec for sysext merge/unmerge/refresh correctness under many filesystem/topology permutations.
- **Risks:** Very broad matrix; overlayfs/fstype quirks (explicit `fuseblk` skips); numerous mount traps and cleanup sensitivity.
- **Study notes:** Best reference for mutable mode semantics: `no/yes/auto/import/ephemeral/ephemeral-import` and precedence of CLI vs env vs config.

### `sources/base-system/systemd/test/units/TEST-52-HONORFIRSTSHUTDOWN.sh`
- **Purpose:** Minimal smoke test that enables/starts `test-honor-first-shutdown.service`.
- **Important symbols/config:** Just `systemctl enable/start` and `/testok`.
- **Dependencies:** Unit file existence and working system manager.
- **Integration role:** Harness trigger for shutdown-order related behavior covered by the referenced service.
- **Risks:** Thin test; assertions are delegated to service behavior, not this script.
- **Study notes:** Entry-point style test rather than self-validating logic.

### `sources/base-system/systemd/test/units/TEST-53-TIMER.RandomizedDelaySec-persistent.sh`
- **Purpose:** Regression test ensuring `Persistent=yes` timers still honor `RandomizedDelaySec` on startup even with old stamp files.
- **Important symbols/config:** Creates timer/service units, seeds `/var/lib/systemd/timers/stamp-...` to “2 days ago”, compares `LastTriggerUSec` before/after start.
- **Dependencies:** `systemctl`, date/stat utilities, `assert_eq` from `util.sh`.
- **Integration role:** Covers bug where rebasing logic skipped persistent timers.
- **Risks:** Assumes timer won’t fire immediately in test window; sensitive to manager behavior around startup rebasing.
- **Study notes:** Concise reproducer for issue linked in comments (`#39739`).

### `sources/base-system/systemd/test/units/TEST-53-TIMER.RandomizedDelaySec-reload.sh`
- **Purpose:** Regression test for randomized calendar timers across time jumps and `daemon-reload` after deserialization.
- **Important symbols/config:** Sets controlled clock, computes target/max bounds, checks `NextElapseUSecRealtime` range via helper `check_elapse_timestamp`.
- **Dependencies:** Privileged `date --set`, `systemctl`, `assert_ge/assert_le`, timer unit reload path.
- **Integration role:** Verifies next-elapse base uses inactive-exit timestamp, not “now”, during recalculation.
- **Risks:** Time manipulation impacts environment; includes trap to restore approximate sane time.
- **Study notes:** Good reference for expected recalculation invariants around `RandomizedDelaySec`.

### `sources/base-system/systemd/test/units/TEST-53-TIMER.issue-16347.sh`
- **Purpose:** Reproducer/guard for timer scheduling bug after shifting host time to past.
- **Important symbols/config:** Sets clock `-3 days`, creates 15-minute calendar timer, checks next elapse within 20-minute window.
- **Dependencies:** `date --set`, `systemd-run`, `systemctl`.
- **Integration role:** Narrow regression assertion on timer calculation sanity.
- **Risks:** Global clock mutation (restored with trap) and dependence on host time privileges.
- **Study notes:** Minimal numerical bound check; useful as quick health probe.

### `sources/base-system/systemd/test/units/TEST-53-TIMER.restart-trigger.sh`
- **Purpose:** Ensures restarting an already-elapsed timer does not retrigger its service immediately.
- **Important symbols/config:** Dynamic timer/service units, journal message counting by `SyslogIdentifier`, invariant checks on service `InvocationID` and timer `LastTriggerUSec`.
- **Dependencies:** `systemctl`, `journalctl`, `date --set`, `assert_eq/assert_in`.
- **Integration role:** Regression coverage for restart semantics (`#31231`, `#35805`).
- **Risks:** Time jump and sleep-based synchronization; short-lived log attribution handled by tag-based filtering.
- **Study notes:** Strong pattern for proving “no extra activation” using both logs and unit properties.

### `sources/base-system/systemd/test/units/TEST-53-TIMER.sh`
- **Purpose:** Parent wrapper that runs all `TEST-53` timer subtests.
- **Important symbols/config:** Sources `test-control.sh`, calls `run_subtests`, writes `/testok`.
- **Dependencies:** Test harness conventions and discoverable sibling subtests.
- **Integration role:** Suite entry point/orchestrator.
- **Risks:** None beyond subtest reliability.
- **Study notes:** Useful to locate timer-focused subtest ecosystem quickly.

