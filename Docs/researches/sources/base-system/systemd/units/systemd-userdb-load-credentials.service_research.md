# Research: sources/base-system/systemd/units/systemd-userdb-load-credentials.service

Source group: `group-009182-15de9cb1a307`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/units/systemd-udev-settle.service`
- **Purpose:** Legacy compatibility wait-point that blocks until udev finishes processing queued device events.
- **Key config/symbols:** `Type=oneshot`, `ExecStart=udevadm settle`, `TimeoutSec=180`, `RemainAfterExit=yes`, `DefaultDependencies=no`.
- **Dependencies/ordering:** `Wants=systemd-udevd.service`, `After=systemd-udev-trigger.service`, `Before=sysinit.target`, `ConditionPathIsReadWrite=/sys`.
- **Integration role:** Optional synchronization barrier for old services that assume `/dev` is fully populated during early boot.
- **Risks/study notes:** Can slow boot or hang up to 180s on problematic hardware/event storms; modern units should prefer event-driven device dependencies over global settle.

### `sources/base-system/systemd/units/systemd-udev-trigger.service`
- **Purpose:** Coldplug pass that re-triggers device `add` events so udev rules run for already-present hardware.
- **Key config/symbols:** `ExecStart=-udevadm trigger --type=all --action=add --prioritized-subsystem=module,block,tpmrm,net,tty,input` (`-` means non-fatal failure), `Type=oneshot`, `RemainAfterExit=yes`.
- **Dependencies/ordering:** After udev sockets (`kernel/control/varlink`), before `sysinit.target`, `Wants=systemd-udevd.service`, `ConditionPathIsReadWrite=/sys`.
- **Integration role:** Seeds early device state and rule application before wider system init.
- **Risks/study notes:** Missed/failed trigger can defer device availability; prioritized subsystems reveal boot-critical hardware focus.

### `sources/base-system/systemd/units/systemd-udevd-control.socket`
- **Purpose:** Privileged local control channel for `systemd-udevd`.
- **Key config/symbols:** `ListenSequentialPacket=/run/udev/control`, `SocketMode=0600`, `PassCredentials=yes`, `RemoveOnStop=yes`, `DeferTrigger=yes`, `Service=systemd-udevd.service`.
- **Dependencies/ordering:** `DefaultDependencies=no`, `Before=sockets.target`, `ConditionPathIsReadWrite=/sys`.
- **Integration role:** Socket activation and control-plane IPC endpoint for udev daemon.
- **Risks/study notes:** Tight permissions reduce attack surface; if socket not active, control operations fail even if daemon binary exists.

### `sources/base-system/systemd/units/systemd-udevd-kernel.socket`
- **Purpose:** Netlink listener for kernel uevents.
- **Key config/symbols:** `ListenNetlink=kobject-uevent 1`, `ReceiveBuffer=128M`, `PassCredentials=yes`, `DeferTrigger=yes`, `IgnoreOnIsolate=yes`.
- **Dependencies/ordering:** `Before=sockets.target`, `ConditionPathIsReadWrite=/sys`, `DefaultDependencies=no`.
- **Integration role:** Primary event ingress for hotplug/coldplug processing by `systemd-udevd`.
- **Risks/study notes:** Buffer size mitigates event loss bursts; comment highlights root-switch/isolation race prevention via `IgnoreOnIsolate`.

### `sources/base-system/systemd/units/systemd-udevd-varlink.socket`
- **Purpose:** Varlink API socket for udev service interactions.
- **Key config/symbols:** `ListenStream=/run/udev/io.systemd.Udev`, `Symlinks=/run/varlink/registry/io.systemd.Udev`, `FileDescriptorName=varlink`, `SocketMode=0600`, `RemoveOnStop=yes`, `DeferTrigger=yes`.
- **Dependencies/ordering:** `Before=sockets.target`, `DefaultDependencies=no`, `ConditionPathIsReadWrite=/sys`.
- **Integration role:** Exposes discoverable varlink endpoint for udev-related clients.
- **Risks/study notes:** Local-only + mode `0600` is restrictive; consumers depend on registry symlink correctness.

### `sources/base-system/systemd/units/systemd-udevd.service.in`
- **Purpose:** Core udev daemon service managing rule-based device event handling.
- **Key config/symbols:** `Type=notify-reload`, `ExecStart={{LIBEXECDIR}}/systemd-udevd`, `Restart=always`, `Sockets=...control...kernel...varlink`, hardening (`PrivateMounts`, `MemoryDenyWriteExecute`, `RestrictAddressFamilies`, syscall filters), `DelegateSubgroup=udev`, `TasksMax=infinity`.
- **Dependencies/ordering:** Early boot (`Before=sysinit.target`), after `systemd-sysusers.service` and `systemd-hwdb-update.service`, explicit shutdown/root-switch conflict handling (`soft-reboot`, `initrd-switch-root`).
- **Integration role:** Central device orchestration process fed by udev sockets and trigger/settle units.
- **Risks/study notes:** Strong sandboxing may break uncommon workflows if additional syscalls/capabilities are needed; `.in` placeholders (`{{LIBEXECDIR}}`, `{{SERVICE_WATCHDOG}}`) are build-time substitutions.

### `sources/base-system/systemd/units/systemd-update-done.service.in`
- **Purpose:** Marks `/etc` or `/var` update completion state.
- **Key config/symbols:** `ExecStart={{LIBEXECDIR}}/systemd-update-done`, `Type=oneshot`, `RemainAfterExit=yes`, `ConditionNeedsUpdate=|/etc` and `|/var`.
- **Dependencies/ordering:** `After=local-fs.target`, `Before=sysinit.target shutdown.target`, `Conflicts=shutdown.target`, `DefaultDependencies=no`.
- **Integration role:** Early-boot maintenance marker used after offline/system update workflows.
- **Risks/study notes:** If conditions are unmet it is skipped; ordering implies it must complete before normal sysinit progression.

### `sources/base-system/systemd/units/systemd-update-utmp.service.in`
- **Purpose:** Writes boot/shutdown records to `utmp/wtmp`.
- **Key config/symbols:** `ExecStart=... systemd-update-utmp reboot`, `ExecStop=... shutdown`, `RequiresMountsFor=/var/log/wtmp`, `RemainAfterExit=yes`.
- **Dependencies/ordering:** After remount/tmpfiles/auditd; before `sysinit.target` and `shutdown.target`; disabled in initrd (`ConditionPathExists=!/etc/initrd-release`).
- **Integration role:** Preserves classic login accounting compatibility.
- **Risks/study notes:** Missing `/var/log/wtmp` mount/log path can break recording; duplicated `Before=shutdown.target` is explicit but redundant-looking.

### `sources/base-system/systemd/units/systemd-user-sessions.service.in`
- **Purpose:** Opens/closes user logins system-wide.
- **Key config/symbols:** `ExecStart=... systemd-user-sessions start`, `ExecStop=... stop`, `Type=oneshot`, `RemainAfterExit=yes`.
- **Dependencies/ordering:** `After=remote-fs.target nss-user-lookup.target network.target home.mount`.
- **Integration role:** Gatekeeper transitioning from restricted boot state to accepting user sessions.
- **Risks/study notes:** Delays in remote/home/NSS readiness delay logins.

### `sources/base-system/systemd/units/systemd-userdb-load-credentials.service`
- **Purpose:** Imports JSON user/group records from credentials into userdb.
- **Key config/symbols:** `ExecStart=userdbctl load-credentials`, `ImportCredential=userdb.user.*` (and group/transient variants), `RemainAfterExit=yes`.
- **Dependencies/ordering:** `Before=systemd-user-sessions.service nss-user-lookup.target`, `After=local-fs.target`, conflicts with shutdown, skipped in initrd.
- **Integration role:** Injects dynamic identity data early so NSS/user services can resolve principals.
- **Risks/study notes:** Credential naming patterns are critical; malformed or missing credentials reduce expected accounts/groups.

### `sources/base-system/systemd/units/systemd-userdbd.service.in`
- **Purpose:** User database manager daemon (varlink-based multiplexing/provider logic).
- **Key config/symbols:** `Requires=systemd-userdbd.socket`, `ExecStart={{LIBEXECDIR}}/systemd-userdbd`, `Type=notify`, caps limited to `CAP_DAC_READ_SEARCH CAP_SYS_RESOURCE`, extensive hardening (`ProtectSystem=strict`, `NoNewPrivileges`, syscall/AF restrictions).
- **Dependencies/ordering:** `Before=sysinit.target`, `Wants=systemd-userdb-load-credentials.service`, `DefaultDependencies=no`.
- **Integration role:** Backend service for centralized user/group lookup and userdb protocol endpoints.
- **Risks/study notes:** Security posture is strict; extensions/providers requiring extra FS/device access may fail unless policy updated.

### `sources/base-system/systemd/units/systemd-userdbd.socket`
- **Purpose:** Socket activation endpoint for `systemd-userdbd`.
- **Key config/symbols:** `ListenStream=/run/systemd/userdb/io.systemd.Multiplexer`, compatibility/discovery symlinks (`...NameServiceSwitch`, `...DropIn`, varlink registry), `SocketMode=0666`, `RemoveOnStop=yes`.
- **Dependencies/ordering:** `Before=sockets.target`, `DefaultDependencies=no`.
- **Integration role:** Shared frontend for userdb clients; public local socket with broad permissions.
- **Risks/study notes:** `0666` relies on service-side authorization and local trust model; symlink paths are part of API compatibility.

### `sources/base-system/systemd/units/systemd-validatefs@.service.in`
- **Purpose:** Template unit validating mount constraints for a specific filesystem mount.
- **Key config/symbols:** `BindsTo=%i.mount`, `ExecStart={{LIBEXECDIR}}/systemd-validatefs --root=auto %f`, `FailureAction=reboot-immediate`, `RemainAfterExit=yes`.
- **Dependencies/ordering:** After `%i.mount`; before shutdown and fs post-mount helpers (`pcrfs`, `quotacheck`, `growfs` for same instance).
- **Integration role:** Enforces safety/policy checks immediately after mount.
- **Risks/study notes:** Aggressive `FailureAction=reboot-immediate` can hard-fail boot/runtime on validation issues; instance escaping (`%i`/`%f`) matters operationally.

### `sources/base-system/systemd/units/systemd-vconsole-setup.service.in`
- **Purpose:** Applies virtual console keymap/font/console configuration.
- **Key config/symbols:** `ExecStart={{LIBEXECDIR}}/systemd-vconsole-setup`, `StartLimitIntervalSec=0`, `SuccessExitStatus=SIGTERM`, `ImportCredential=vconsole.*`, `RemainAfterExit=yes`.
- **Dependencies/ordering:** Runs before `sysinit.target`, `initrd-switch-root.target`, and `shutdown.target`; only when `/dev/tty0` exists.
- **Integration role:** Boot-time and udev-retriggered console normalization as VT devices appear.
- **Risks/study notes:** Unlimited restart window is intentional for large console counts; SIGTERM treated as success due to interruption model.

### `sources/base-system/systemd/units/systemd-vmspawn@.service.in`
- **Purpose:** Template for launching/registering a VM via `systemd-vmspawn`.
- **Key config/symbols:** `ExecStart=systemd-vmspawn --quiet --register=yes --keep-unit --network-tap --machine=%i`, `Type=notify`, `Slice=machine.slice`, strict device policy (`DevicePolicy=closed` + specific `DeviceAllow` for `tun`, `pts`, `kvm`, `vhost-vsock`).
- **Dependencies/ordering:** `PartOf=machines.target`, before/wanted by `machines.target`, after network and `modprobe@tun.service`, requires mount for `/var/lib/machines/%i`.
- **Integration role:** Managed VM lifecycle as native systemd units.
- **Risks/study notes:** Missing allowed device nodes or tun module prevents start; unit comments indicate policy sync requirements if edited.

### `sources/base-system/systemd/units/systemd-volatile-root.service.in`
- **Purpose:** Enforces volatile root setup in initrd context.
- **Key config/symbols:** `ExecStart={{LIBEXECDIR}}/systemd-volatile-root yes /sysroot`, `Type=oneshot`, `RemainAfterExit=yes`, `AssertPathExists=/etc/initrd-release`.
- **Dependencies/ordering:** After `sysroot.mount`, `sysroot-usr.mount`, `systemd-repart.service`; before `initrd-root-fs.target`; conflicts with shutdown.
- **Integration role:** Early initrd mutation of rootfs behavior (ephemeral/volatile policy).
- **Risks/study notes:** Incorrect invocation in non-initrd is guarded by assert; misuse can alter persistence expectations.

### `sources/base-system/systemd/units/time-set.target`
- **Purpose:** Milestone target indicating local/system time has been set.
- **Key config/symbols:** `RefuseManualStart=yes`.
- **Dependencies/ordering:** None declared here; acts as passive sync point.
- **Integration role:** Other units can order after this to avoid pre-time-set behavior.
- **Risks/study notes:** Pure target; semantics depend on producer units that pull/reach it.

### `sources/base-system/systemd/units/time-sync.target`
- **Purpose:** Milestone target for synchronized time state.
- **Key config/symbols:** `After=time-set.target`, `Wants=time-set.target`, `RefuseManualStart=yes`.
- **Dependencies/ordering:** Extends `time-set.target` ordering chain.
- **Integration role:** Late-time readiness barrier for services requiring sync-quality time.
- **Risks/study notes:** Being a target, guarantee quality depends on participating sync services, not this file alone.

### `sources/base-system/systemd/units/timers.target`
- **Purpose:** Aggregation target for timer units.
- **Key config/symbols:** `DefaultDependencies=no`, `Conflicts=shutdown.target`.
- **Dependencies/ordering:** Explicit shutdown conflict; otherwise generic special target.
- **Integration role:** Anchor for enabling/starting timer workloads collectively.
- **Risks/study notes:** With no default deps, correct ordering must come from timer/unit relationships.

### `sources/base-system/systemd/units/tmp.mount`
- **Purpose:** Mounts `/tmp` as `tmpfs` when `/tmp` is not a symlink.
- **Key config/symbols:** `ConditionPathIsSymbolicLink=!/tmp`, mount options `mode=1777,strictatime,nosuid,nodev,size=50%,nr_inodes=1m,x-systemd.graceful-option=usrquota`.
- **Dependencies/ordering:** `Before=local-fs.target umount.target`, `After=swap.target`, `Conflicts=umount.target`, `DefaultDependencies=no`.
- **Integration role:** Standard ephemeral `/tmp` provisioning with security flags.
- **Risks/study notes:** `size=50%` can pressure RAM on memory-constrained systems; strict atime may add write overhead.

### `sources/base-system/systemd/units/tpm2.target`
- **Purpose:** Sync point indicating TPM device availability.
- **Key config/symbols:** `After=` and `Wants=` both `dev-tpmrm0.device dev-tpm0.device`.
- **Dependencies/ordering:** Waits for first TPM-related device discovery path.
- **Integration role:** Lets TPM-dependent units order against a single target instead of raw devices.
- **Risks/study notes:** If devices absent, behavior depends on how dependents declare Wants/Requires against this target.

### `sources/base-system/systemd/units/umount.target`
- **Purpose:** Special target for global filesystem unmount phase.
- **Key config/symbols:** `DefaultDependencies=no`, `RefuseManualStart=yes`.
- **Dependencies/ordering:** Passive shutdown-stage target.
- **Integration role:** Mount units commonly `Conflicts=`/`Before=` this to coordinate teardown.
- **Risks/study notes:** Manual starts blocked to prevent unsafe unmount choreography.

### `sources/base-system/systemd/units/usb-gadget.target`
- **Purpose:** Hardware-activated synchronization target for USB gadget mode.
- **Key config/symbols:** Minimal target metadata only.
- **Dependencies/ordering:** None defined in file.
- **Integration role:** Hook point for gadget-related services triggered by hardware conditions.
- **Risks/study notes:** Effectiveness entirely depends on external units binding to this target.

### `sources/base-system/systemd/units/user-runtime-dir@.service.in`
- **Purpose:** Per-user lifecycle management of `/run/user/%i`.
- **Key config/symbols:** `ExecStart/ExecStop={{LIBEXECDIR}}/systemd-user-runtime-dir ... %i`, `Type=oneshot`, `RemainAfterExit=yes`, `Slice=user-%i.slice`, `IgnoreOnIsolate=yes`.
- **Dependencies/ordering:** `After=systemd-logind.service dbus.service`.
- **Integration role:** Provides runtime directory prerequisite for user managers/sessions.
- **Risks/study notes:** If this fails, `user@.service` (which binds to it) is impacted.

### `sources/base-system/systemd/units/user.slice`
- **Purpose:** Parent cgroup slice for user and session workloads.
- **Key config/symbols:** `Before=slices.target`.
- **Dependencies/ordering:** Early slice creation ordering.
- **Integration role:** Structural resource-control anchor for per-user slices/services.
- **Risks/study notes:** Mostly declarative; actual limits come from additional drop-ins or child units.

### `sources/base-system/systemd/units/user@.service.in`
- **Purpose:** Per-UID user service manager (`systemd --user`) instance template.
- **Key config/symbols:** `User=%i`, `PAMName=systemd-user`, `ExecStart={{LIBEXECDIR}}/systemd --user`, `Type=notify-reload`, `ReloadSignal=RTMIN+25`, delegation (`Delegate=pids memory cpu`, `DelegateSubgroup=init.scope`), `TasksMax=infinity`, `TimeoutStopSec={{ DEFAULT_USER_TIMEOUT_SEC*4//3 }}s`.
- **Dependencies/ordering:** `BindsTo=user-runtime-dir@%i.service`, after logind/runtime-dir/dbus/oomd, `IgnoreOnIsolate=yes`.
- **Integration role:** Core user session manager hosting user units and lingered services.
- **Risks/study notes:** Delegation increases flexibility but needs correct cgroup controller availability; long stop timeout can delay shutdown for stuck user services.

### `sources/base-system/systemd/units/var-lib-machines.mount`
- **Purpose:** Backward-compat mount of `/var/lib/machines.raw` loopback btrfs to `/var/lib/machines`.
- **Key config/symbols:** `ConditionPathExists=/var/lib/machines.raw`, `[Mount] What=/var/lib/machines.raw`, `Type=btrfs`, `Options=loop`.
- **Dependencies/ordering:** No explicit ordering beyond implicit mount semantics.
- **Integration role:** Compatibility bridge for older deployment layouts.
- **Risks/study notes:** Legacy path only; loopback mount failures affect machine/container storage compatibility.

### `sources/base-system/systemd/units/veritysetup-pre.target`
- **Purpose:** Pre-stage synchronization target before verity volume setup.
- **Key config/symbols:** `RefuseManualStart=yes`, `Before=veritysetup.target`.
- **Dependencies/ordering:** Explicitly precedes `veritysetup.target`.
- **Integration role:** Hook for units needing to run just before dm-verity activation path.
- **Risks/study notes:** No behavior alone; orchestration depends on other units hooking in.

### `sources/base-system/systemd/units/veritysetup.target`
- **Purpose:** Aggregation target for local verity-protected volumes.
- **Key config/symbols:** Minimal special target declaration.
- **Dependencies/ordering:** Receives ordering from producers/consumers.
- **Integration role:** Common rendezvous point for verity setup completion.
- **Risks/study notes:** Target-only unit; guarantees are indirect and rely on accompanying `veritysetup@.service` and related dependencies.

