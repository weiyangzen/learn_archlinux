# Research: sources/base-system/systemd/test/units/TEST-17-UDEV.SYSTEMD_WANTS_vs_StopWhenUnneeded.sh

Source group: `group-009169-56b2d46ba1cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/units/TEST-13-NSPAWN.machined.sh`
- **Purpose & role:** End-to-end regression test for `systemd-machined` surfaces (`machinectl` CLI + varlink APIs) against real nspawn containers/images.
- **Key symbols/config:** `at_exit` cleanup trap; `long_running_machine_start`; custom `long-running` init with signal traps; runtime drop-in `debug.conf`; temporary bind over `/var/lib/machines`; `NSPAWN_FRAGMENT`.
- **Dependencies:** `util.sh` helpers (`create_dummy_container`, `assert_eq`), `machinectl`, `varlinkctl`, `jq`, `systemctl`, `journalctl`, loop mounts, filesystem tools (`lsattr`, `mkfs`, `tar`).
- **Risks:** Heavy timing/poll loops, kernel/filesystem feature variance (`read-only` via `chattr`, metadata lock timing), and broad state mutation under `/var/lib/machines`.
- **Study notes:** Good map of command/API equivalence (`poweroff/reboot/terminate/kill`), metadata modes (`acquireMetadata`), varlink machine/image methods, and multi-machine argument handling.

### FILE: `sources/base-system/systemd/test/units/TEST-13-NSPAWN.nspawn-oci.sh`
- **Purpose & role:** Validates OCI bundle support in `systemd-nspawn`: both successful config application and strict rejection of malformed JSON snippets.
- **Key symbols/config:** `OCI` bundle dir, generated `config.json`, runtime artifacts (`DEV`, `NETNS`, `TMPDIR`), `HAVE_PROC_KCORE`, `INVALID_SNIPPETS` matrix.
- **Dependencies:** `util.sh`, `systemd-nspawn`, block/loop tools (`mknod`, `mount`, `mktemp`), shell validation scripts inside rootfs.
- **Risks:** Behavior depends on kernel/container capabilities; comments note hooks/sysctl are parsed but effectively not executed/applied here.
- **Study notes:** Useful reference for OCI fields systemd currently accepts/rejects (namespaces, rlimits, seccomp schema, mounts, annotations).

### FILE: `sources/base-system/systemd/test/units/TEST-13-NSPAWN.nspawn.sh`
- **Purpose & role:** Primary exhaustive `systemd-nspawn` functional suite covering CLI options, config semantics, boot modes, mapping, networking, credentials, SELinux/FUSE, rootless and edge regressions.
- **Key symbols/config:** Large `testcase_*` functions dispatched by `run_testcases`; capability probes (`IS_CGNS_SUPPORTED`, `IS_USERNS_SUPPORTED`); coverage-related `COVERAGE_BUILD_DIR` notes and `.nspawn` handling.
- **Dependencies:** `test-control.sh`, `util.sh`, `systemd-nspawn`, `machinectl`, `varlinkctl`, `ip`, ACL/xattr/chattr tools, `systemd-repart`, `systemd-dissect`, `run0`, optional SELinux/networkd/FUSE support.
- **Risks:** High environment sensitivity (kernel features, namespace limits, optional services/modules), many long-running/timing checks, significant temporary host mutation.
- **Study notes:** Strong source for expected semantics of `--volatile`, `--private-users*`, bind/idmap modes, `.nspawn` precedence, fd-store chain, and network namespace option constraints.

### FILE: `sources/base-system/systemd/test/units/TEST-13-NSPAWN.nss-mymachines.sh`
- **Purpose & role:** Verifies `nss-mymachines` name resolution for containers with zero/single/many IPs and cross-checks `resolvectl` integration.
- **Key symbols/config:** Three custom container init scripts (`noip`, `singleip`, `manyips`), matching `.nspawn` `VirtualEthernetExtra`, `run_and_grep` output assertions.
- **Dependencies:** `util.sh`, NSS module availability (`check_nss_module mymachine`), `machinectl`, `getent`, `ip`, `resolvectl`.
- **Risks:** Address-family behavior depends on host-side interface addressing; resolution checks are timing-sensitive.
- **Study notes:** Documents practical gotcha: host-side interface AF presence affects `getaddrinfo()` path before NSS backend invocation.

### FILE: `sources/base-system/systemd/test/units/TEST-13-NSPAWN.pull-oci.sh`
- **Purpose & role:** Rootless OCI pull pipeline test for `importctl --user pull-oci`, layer stacking (`.mstack`), and execution from pulled stack.
- **Key symbols/config:** Kernel gate (`ConditionVersion < 6.13`), temporary fake file-based OCI registry config, computed layer SHA256/size, polkit rule for registration.
- **Dependencies:** `util.sh`, `run0`, `importctl`, `machinectl --user`, `systemd-mstack`, `systemd-nspawn`, `loginctl`, `sha256sum`, `jq`.
- **Risks:** Strong dependency on kernel overlayfs feature support and per-user manager/polkit behavior.
- **Study notes:** Clear miniature model of OCI manifest/layer plumbing without HTTP server.

### FILE: `sources/base-system/systemd/test/units/TEST-13-NSPAWN.sh`
- **Purpose & role:** Top-level gate/dispatcher for TEST-13 nspawn subtests.
- **Key symbols/config:** Root filesystem type check (`fuseblk` skip), `systemd-nspawn` presence check, `run_subtests`, `/testok`.
- **Dependencies:** `test-control.sh`, `stat`, `systemd-nspawn`.
- **Risks:** Minimal; mainly skip conditions can hide downstream failures.
- **Study notes:** Shows suite entry contract and skip code path (`77`).

### FILE: `sources/base-system/systemd/test/units/TEST-13-NSPAWN.unpriv.sh`
- **Purpose & role:** Comprehensive rootless/container-user security and lifecycle regression suite (`machinectl --user`, `importctl --user`, varlink/busctl permission checks, fd-store persistence).
- **Key symbols/config:** Massive `at_exit`; temporary polkit rule; linger enable/disable; negative registration/open tests (`shouldnotwork*`), inode fidelity roundtrip tests, fdstore scenario.
- **Dependencies:** `util.sh`, `run0`, `machinectl`, `importctl`, `varlinkctl`, `busctl`, ACL/xattr/chattr tools, `systemctl --user --machine`.
- **Risks:** Complex state and many privileged mutations; failure can leave user services/machines/polkit rules behind if cleanup is interrupted.
- **Study notes:** Excellent source for security boundaries around user-registered machines and metadata acquisition hardening.

### FILE: `sources/base-system/systemd/test/units/TEST-15-DROPIN.sh`
- **Purpose & role:** Validates systemd unit drop-in/alias/mask/templating resolution rules across `/etc`, `/run`, `/usr/lib`, including hierarchical drop-ins and transient units.
- **Key symbols/config:** Helpers `clear_unit(s)`, `create_service(s)`, `check_ok/check_ko`; many `testcase_*` for aliasing, masking, transient behaviors, template instances.
- **Dependencies:** `test-control.sh`, `util.sh`, `systemctl`, `busctl`, filesystem symlink manipulations.
- **Risks:** Heavy manipulation of global unit namespace; ordering/merge semantics are subtle and easy to misread.
- **Study notes:** Valuable for precedence rules, alias edge cases, and known transient reload quirks (documented FIXME).

### FILE: `sources/base-system/systemd/test/units/TEST-16-EXTEND-TIMEOUT.sh`
- **Purpose & role:** Tests timeout extension via `EXTEND_TIMEOUT_USEC` across start/runtime/stop and validates `RuntimeMaxSec` behavior for services/scopes including post-reload changes.
- **Key symbols/config:** `wait_for`, `wait_for_timeout`, marker files (`/<service>.success|terminated`), `runtime_max_sec=5`.
- **Dependencies:** `systemd-run`, `systemctl`, `journalctl`.
- **Risks:** Timing-sensitive, depends on companion units that create marker files.
- **Study notes:** Good reference for expected timeout result transitions and manager reload effects.

### FILE: `sources/base-system/systemd/test/units/TEST-17-UDEV.IMPORT.sh`
- **Purpose & role:** Checks `IMPORT{program}` escaping/whitespace handling in udev properties.
- **Key symbols/config:** Runtime rule for `/dev/null` (`mem/null`) importing `HOGE`/`FOO` with escaped spaces.
- **Dependencies:** `udevadm`, rule reload/trigger, udev db file inspection.
- **Risks:** Narrow but sensitive to quoting/escape behavior in udev parser.
- **Study notes:** Confirms literal escaped values are preserved in udev info output.

### FILE: `sources/base-system/systemd/test/units/TEST-17-UDEV.SYSTEMD_ALIAS.sh`
- **Purpose & role:** Verifies `SYSTEMD_ALIAS` and symlink-driven device unit activation on `add` vs `change`.
- **Key symbols/config:** Two rules assigning action-specific symlink + alias; repeated polling with `assert_rc`.
- **Dependencies:** `util.sh`, `udevadm`, `systemctl`.
- **Risks:** Event ordering/race; relies on active systemd-tagged udev handling.
- **Study notes:** Demonstrates state flip of alias-backed units between event types.

### FILE: `sources/base-system/systemd/test/units/TEST-17-UDEV.SYSTEMD_WANTS-escape.sh`
- **Purpose & role:** Regression for escaped `SYSTEMD_WANTS` template instances derived from sysfs paths.
- **Key symbols/config:** Dummy netif `IFNAME`, udev rule with `systemd-escape -p %S%p`, `test@.service` writes `%i/%I`.
- **Dependencies:** `util.sh`, `udevadm`, `systemd-escape`, `systemctl`, `ip`.
- **Risks:** Correctness depends on double-escaping display vs raw value expectations.
- **Study notes:** Useful `%i` vs `%I` behavior proof for escaped instance payloads.

### FILE: `sources/base-system/systemd/test/units/TEST-17-UDEV.SYSTEMD_WANTS.sh`
- **Purpose & role:** Tests dynamic add/replace/remove of `SYSTEMD_WANTS` from udev rule changes on the boot root block device.
- **Key symbols/config:** `ROOTDEV="$(bootctl -RR)"`; repeated rule rewrite + trigger + polling of `udevadm info` and `systemctl show WantedBy`.
- **Dependencies:** `bootctl`, `udevadm`, `systemctl`.
- **Risks:** Depends on boot device discoverability and udev/systemd propagation timing.
- **Study notes:** Shows that `SYSTEMD_WANTS` association tracks current rule set, not sticky historical state.

### FILE: `sources/base-system/systemd/test/units/TEST-17-UDEV.SYSTEMD_WANTS_vs_StopWhenUnneeded.sh`
- **Purpose & role:** Validates interaction of udev-triggered starts with `StopWhenUnneeded` under single/multiple devices and add/change events.
- **Key symbols/config:** helper waiters; services `both`, `on-add`, `on-change`; dummy interfaces `dummy9?`.
- **Dependencies:** `util.sh`, `udevadm`, `systemctl`, `ip`.
- **Risks:** Event timing and service state transitions can be flaky under load.
- **Study notes:** Captures intended lifecycle semantics: reference counting across devices/events when `StopWhenUnneeded=yes`.

### FILE: `sources/base-system/systemd/test/units/TEST-17-UDEV.TAG.sh`
- **Purpose & role:** Checks udev `TAG+=` persistence/current-tag semantics across `add` and `change`.
- **Key symbols/config:** tags `added` and `changed`; verifies files in `/run/udev/tags/*` and `TAGS` vs `CURRENT_TAGS`.
- **Dependencies:** `udevadm`, filesystem tag dirs.
- **Risks:** Semantics are nuanced (`CURRENT_TAGS` event-scoped vs persistent `TAGS`).
- **Study notes:** Clear expected matrix for tag visibility by action.

### FILE: `sources/base-system/systemd/test/units/TEST-17-UDEV.buffer-size.sh`
- **Purpose & role:** Regression for large property payload handling in udev monitor output/event transport.
- **Key symbols/config:** Rule injects 100 long `ENV{XXXnnn}` props; monitor capture and exhaustive grep validation.
- **Dependencies:** `util.sh`, `udevadm monitor/trigger`, temp files.
- **Risks:** Monitor startup race handled by polling; still timing-heavy.
- **Study notes:** Practical stress test for event buffer sizing and truncation regressions.

### FILE: `sources/base-system/systemd/test/units/TEST-17-UDEV.credentials.sh`
- **Purpose & role:** Validates `systemd-udev-load-credentials.service` loading credential files into active udev conf/rules.
- **Key symbols/config:** `LoadCredential=udev.conf.*` and `udev.rules.*`; diff from `/run/credstore` to `/run/udev/*`.
- **Dependencies:** systemd unit editing/restart, credential store paths.
- **Risks:** Skips silently if unit missing; mutates live udev runtime config.
- **Study notes:** Good reference for credential-to-runtime materialization path.

### FILE: `sources/base-system/systemd/test/units/TEST-17-UDEV.database.sh`
- **Purpose & role:** Sanity check that udev db entry lifecycle follows network interface add/remove.
- **Key symbols/config:** `IFINDEX` from `ip -json`; expects `/run/udev/data/n$IFINDEX` create/remove.
- **Dependencies:** `ip`, `jq`, `udevadm`.
- **Risks:** Minimal; mostly timing waits.
- **Study notes:** Straightforward check of db GC behavior.

### FILE: `sources/base-system/systemd/test/units/TEST-17-UDEV.device_is_processing.sh`
- **Purpose & role:** Regression for `ID_PROCESSING=1` handling during long-running rules and systemd daemon reload/reexec.
- **Key symbols/config:** `event_timeout=1h`; rules with `RUN+=sleep`; checks device units inactive on add-processing, active on change-processing.
- **Dependencies:** `udevadm`, `systemctl`, `ip`, `jq`, `pkill`.
- **Risks:** Long-lived sleep processes and repeated daemon reexec/reload can affect unrelated tests if cleanup fails.
- **Study notes:** Important distinction: add event processing suppresses device activation, change event keeps existing activation.

### FILE: `sources/base-system/systemd/test/units/TEST-17-UDEV.diskseq.sh`
- **Purpose & role:** Regression around `/run/udev/links/by-diskseq` lock handling when units with `MountImages=` repeatedly fail/restart.
- **Key symbols/config:** transient `test-diskseq.service` with `Restart=on-failure`; counts lock/link directories before/after.
- **Dependencies:** `util.sh`, `mkfs.ext4`, `systemctl`, `udevadm`.
- **Risks:** Assumes specific udev link directory layout; sensitive to concurrent device churn.
- **Study notes:** Ensures lock files are not leaked under repeated activation failures.

### FILE: `sources/base-system/systemd/test/units/TEST-17-UDEV.failed-event.sh`
- **Purpose & role:** Distinguishes timeout-killed external program vs worker crash signaling metadata (`UDEV_WORKER_*`) in emitted events.
- **Key symbols/config:** `event_timeout=10`, `timeout_signal=SIGABRT`; two test paths `run_test_timeout` and `run_test_killed`.
- **Dependencies:** `udevadm monitor/trigger`, `pkill`, service reload.
- **Risks:** Relies on observing monitor output windows; kill timing can race.
- **Study notes:** Useful behavioral contract for failure attribution fields.

### FILE: `sources/base-system/systemd/test/units/TEST-17-UDEV.global-property.sh`
- **Purpose & role:** Tests global udev properties managed by `udevadm control --property/-p` including set/update/remove/revert/persistence across restart.
- **Key symbols/config:** helper `test_property/test_not_property`; rule maps global `FOO/BAR` to `PROP_*`.
- **Dependencies:** `util.sh`, `udevadm`, `systemctl restart systemd-udevd`.
- **Risks:** Global properties affect all events during test window.
- **Study notes:** Captures precedence for repeated flags and mixed set/remove sequences.

### FILE: `sources/base-system/systemd/test/units/TEST-17-UDEV.irq-affinity.sh`
- **Purpose & role:** Validates `.link` parsing and real IRQ affinity application (`single`/`spread`, `IRQAffinity`, `IRQAffinityNUMA`) when possible.
- **Key symbols/config:** runtime `.link` files with `[Link] IRQAffinityPolicy=*`; helper functions for IRQ discovery/verification.
- **Dependencies:** `util.sh`, `udevadm`, `ip`, access to `/proc/irq` and sysfs NUMA topology.
- **Risks:** Highly hardware/kernel-topology dependent; many branches skip when prerequisites absent.
- **Study notes:** Combines real-effect checks on MSI IRQ devices with parser checks on dummy interfaces.

### FILE: `sources/base-system/systemd/test/units/TEST-17-UDEV.link-property.sh`
- **Purpose & role:** Exercises `[Link] Property=`, `UnsetProperty=`, `ImportProperty=` and drop-in layering semantics, including `test`/`test-builtin` non-persistence.
- **Key symbols/config:** base `10-test.link` + drop-ins `10/11/12/13-override.conf`; assertions on udev db and command output.
- **Dependencies:** `util.sh`, `udevadm`, `ip`.
- **Risks:** Subtle distinction between logs/output and persisted db values can confuse interpretation.
- **Study notes:** Good matrix for add/change behavior and specifier/constant-property handling constraints.

### FILE: `sources/base-system/systemd/test/units/TEST-17-UDEV.loop-own.sh`
- **Purpose & role:** Verifies loop device ownership/mode are restored after detach (regression for loop ref handling).
- **Key symbols/config:** `systemd-dissect --attach --loop-ref=schlumpf`; mutate mode/group then `losetup -d`; poll for restore.
- **Dependencies:** `util.sh`, `systemd-dissect`, `losetup`, `udevadm`, `mkfs.ext4`.
- **Risks:** Timing-dependent restoration; loop device behavior can vary by kernel.
- **Study notes:** Focused check on udev’s post-detach normalization.

### FILE: `sources/base-system/systemd/test/units/TEST-17-UDEV.netif-INTERFACE-property.sh`
- **Purpose & role:** Regression for interface names containing `!`, ensuring `INTERFACE`/`ID_NET_NAME` correctness and no unintended renaming state.
- **Key symbols/config:** `.link` with `Name=te!st!if`; tests both unrelated `hoge!foo` and matched `testif`.
- **Dependencies:** `util.sh`, `udevadm`, `ip`.
- **Risks:** Character handling regressions in name parsing/escaping.
- **Study notes:** Confirms `!` is treated as valid literal in interface names/properties.

### FILE: `sources/base-system/systemd/test/units/TEST-17-UDEV.netif-altname.sh`
- **Purpose & role:** Tests `AlternativeName=` application and reapplication semantics across add/move/manual rename events.
- **Key symbols/config:** repeatedly rewritten `10-test.link`, expected altname inclusion/exclusion sets.
- **Dependencies:** `util.sh`, `udevadm`, `ip`.
- **Risks:** Kernel support for altnames required; script exits early if unsupported.
- **Study notes:** Shows add events reapply naming policy; move events do not.

### FILE: `sources/base-system/systemd/test/units/TEST-17-UDEV.owner-and-mode.sh`
- **Purpose & role:** Verifies boot ordering constraints around tmpfiles/sysusers/udevd and static node ownership/mode expectations.
- **Key symbols/config:** `check_owner_and_mode` helper; assertions for `/dev/net/tun`, `/dev/kvm`, `/dev/fuse`, etc.
- **Dependencies:** `util.sh`, `systemctl`, `stat`.
- **Risks:** Device presence varies by environment; helper tolerates missing nodes.
- **Study notes:** Encodes expected baseline device permission policy from static node rules.

### FILE: `sources/base-system/systemd/test/units/TEST-17-UDEV.queued-events-serialization.sh`
- **Purpose & role:** Validates queued udev event serialization on `systemd-udevd` restart and deserialization into next invocation.
- **Key symbols/config:** custom `INVOCATIONS` property with action/seqnum/invocation ID; induced long add event + restart mid-queue.
- **Dependencies:** `util.sh`, `udevadm`, `systemctl`.
- **Risks:** Sequence/timing sensitive; depends on restart during active processing window.
- **Study notes:** Strong proof that post-restart events carry new InvocationID while preserving order semantics.

### FILE: `sources/base-system/systemd/test/units/TEST-17-UDEV.rename-netif.sh`
- **Purpose & role:** Broad netif rename regression suite: `ID_RENAMING` transitions, unit active/inactive toggling, NAME= rules, external rename, and conflict failure reporting.
- **Key symbols/config:** staged rule rewrites; waits on `/sys/devices/virtual/net/*`; conflict test expects `UDEV_WORKER_ERRNO=EEXIST`.
- **Dependencies:** `util.sh`, `udevadm`, `systemctl`, `ip`, `journalctl`.
- **Risks:** Very timing/race sensitive; manipulates live net devices and monitors.
- **Study notes:** Especially useful for understanding how PID1 handles conflicting `SYSTEMD_ALIAS` from failed renames.

### FILE: `sources/base-system/systemd/test/units/TEST-17-UDEV.sanity-check.sh`
- **Purpose & role:** Command-surface coverage sweep for `udevadm` subcommands/options and builtins, plus basic functional checks on temp net/block devices.
- **Key symbols/config:** extensive invocations of `cat/control/info/monitor/settle/test/test-builtin/trigger/wait/lock`; loop device and dummy netdev setup.
- **Dependencies:** `util.sh`, broad userland (`jq`, `losetup`, `modprobe`, `systemd-hwdb`, etc.).
- **Risks:** Large blast radius; many commands exercised, potential flakiness in slow/sanitized VMs (explicit skip logic included).
- **Study notes:** Best single file for feature inventory and CLI behavior expectations.

### FILE: `sources/base-system/systemd/test/units/TEST-17-UDEV.sh`
- **Purpose & role:** Top-level dispatcher for TEST-17 udev suite.
- **Key symbols/config:** initial `udevadm settle`, `run_subtests`, `/testok`.
- **Dependencies:** `test-control.sh`, `udevadm`.
- **Risks:** Minimal wrapper; relies on subtests for real validation.
- **Study notes:** Confirms standardized suite orchestration pattern used across systemd tests.

