# Research: sources/base-system/systemd/units/systemd-pcrphase-storage-target-mode.service.in

Source group: `group-009181-adaedb3ce16a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/units/basic.target`
Purpose: core early-boot milestone after `sysinit.target`. Key config: `Requires=sysinit.target`, `Wants=sockets.target timers.target paths.target slices.target`, explicit `RequiresMountsFor=/var /var/tmp`, optional `Wants=tmp.mount`. Integration: anchor target many regular services depend on. Risk/study: boot stalls if `/var` or `/var/tmp` unavailable; note intentional non-fatal `/tmp` handling.

### `sources/base-system/systemd/units/blockdev@.target`
Purpose: template synchronization point for per-block-device preparation (`%f`). Key config: `DefaultDependencies=no`, `Conflicts/Before=umount.target`, `StopWhenUnneeded=yes`. Integration: used by generators/services that need device-specific prep ordering. Risk/study: with no default deps, explicit ordering is mandatory.

### `sources/base-system/systemd/units/bluetooth.target`
Purpose: passive capability target for Bluetooth stack. Key config: `StopWhenUnneeded=yes`. Integration: providers (e.g., bluetooth daemon) pull it in. Risk/study: mostly semantic; no hard deps.

### `sources/base-system/systemd/units/boot-complete.target`
Purpose: checkpoint indicating boot success evaluation point. Key config: `Requires/After=sysinit.target`. Integration: used by boot health logic (`systemd-boot-check-no-failures`, bless-boot flows). Risk/study: should only be reached after core boot settled.

### `sources/base-system/systemd/units/breakpoint-pre-basic.service.in`
Purpose: debug shell breakpoint before `basic.target`. Key config: `DefaultDependencies=no`, conflicts emergency/shutdown, ordered before `basic.target`; runs `{{SUSHELL}}` on forced TTY, locale unset. Integration: injected by debug generator for early troubleshooting. Risk/study: interactive shell can block boot indefinitely; template variable must resolve correctly.

### `sources/base-system/systemd/units/breakpoint-pre-mount.service.in`
Purpose: initrd debug breakpoint before mounting real root (`/sysroot`). Key config: `AssertPathExists=/etc/initrd-release`, `Before=initrd-root-fs.target sysroot.mount`; interactive shell behavior same as other breakpoints. Integration: initrd-only diagnostics. Risk/study: only valid in initrd path; blocks root mount until exit.

### `sources/base-system/systemd/units/breakpoint-pre-switch-root.service.in`
Purpose: initrd debug shell before switch-root cleanup. Key config: initrd assert, `After=initrd.target ... remote-fs.target`, `Before=initrd-cleanup.service`. Integration: final initrd troubleshooting hook. Risk/study: delays handoff to host root.

### `sources/base-system/systemd/units/breakpoint-pre-udev.service.in`
Purpose: debug breakpoint before uevent processing starts. Key config: `Before=systemd-udevd.service systemd-udev-trigger.service`, wants journald socket. Integration: useful when device discovery is failing. Risk/study: can mask timing issues if left enabled.

### `sources/base-system/systemd/units/capsule.slice`
Purpose: dedicated slice for capsule managers. Key config: `Before=slices.target`. Integration: resource domain for `capsule@.service`. Risk/study: no limits defined here; limits come from contained units.

### `sources/base-system/systemd/units/capsule@.service.in`
Purpose: per-capsule user-style service manager. Key config: dynamic user `c-%i`, `ExecStart=systemd --user --unit=capsule@%i.target`, delegates `pids/memory/cpu`, `Slice=capsule.slice`, high `TasksMax`. Integration: encapsulated service trees with separate state/runtime dirs. Risk/study: delegation and dynamic user behavior are central; verify cgroup delegation security expectations.

### `sources/base-system/systemd/units/console-getty.service.in`
Purpose: login prompt on `/dev/console`. Key config: `ConditionPathExists=/dev/console`, `ExecStart=agetty ...`, restart always, credential imports for `agetty/login/shell`. Integration: fallback/primary console login path, `WantedBy=getty.target`. Risk/study: container environments may not expose console.

### `sources/base-system/systemd/units/container-getty@.service.in`
Purpose: getty on container pty (`/dev/pts/%I`). Key config: `ConditionPathExists=/dev/pts/%I`, `IgnoreOnIsolate=yes`, conflict handling with rescue. Integration: container interactive sessions. Risk/study: isolate semantics are subtle due `IgnoreOnIsolate`.

### `sources/base-system/systemd/units/cryptsetup-pre.target`
Purpose: ordering target before local encrypted volume setup. Key config: `RefuseManualStart=yes`, `Before=cryptsetup.target`. Integration: pre-hook point for crypt init tasks. Risk/study: purely ordering; no direct activation behavior.

### `sources/base-system/systemd/units/cryptsetup.target`
Purpose: aggregate target for local encrypted volumes. Integration: symlinked into `sysinit.target.wants` when enabled by build flags. Risk/study: useful dependency anchor for units needing decrypted devices ready.

### `sources/base-system/systemd/units/debug-shell.service.in`
Purpose: persistent early root debug shell on `{{DEBUGTTY}}`. Key config: no default deps, restart always, `WantedBy=sysinit.target`. Integration: emergency troubleshooting before normal boot completes. Risk/study: major security exposure if enabled on production.

### `sources/base-system/systemd/units/dev-hugepages.mount`
Purpose: mount `hugetlbfs` at `/dev/hugepages`. Key config: gated by path/capability/virtualization conditions; `Before=sysinit.target`. Integration: API filesystem baseline for hugepages users. Risk/study: skipped in user-ns/private-users setups.

### `sources/base-system/systemd/units/dev-mqueue.mount`
Purpose: mount POSIX mqueue fs at `/dev/mqueue`. Key config: `ConditionPathExists=/proc/sys/fs/mqueue`, `Before=sysinit.target`. Integration: needed by apps using POSIX message queues. Risk/study: capability requirement may disable in restricted environments.

### `sources/base-system/systemd/units/emergency.service.in`
Purpose: sulogin emergency shell service. Key config: no default deps, conflicts rescue/shutdown, runs `systemd-sulogin-shell emergency`. Integration: invoked by `emergency.target` and OnFailure paths. Risk/study: interactive and blocking by design.

### `sources/base-system/systemd/units/emergency.target`
Purpose: isolate-able emergency mode. Key config: `Requires/After=emergency.service`, `AllowIsolate=yes`. Integration: terminal failure sink from early targets. Risk/study: minimal service environment.

### `sources/base-system/systemd/units/exit.target`
Purpose: container exit transaction target. Key config: requires `systemd-exit.service`, timeout action `exit-force`, alias `ctrl-alt-del.target`. Integration: container-specific shutdown path. Risk/study: long timeout may hide hung shutdown units.

### `sources/base-system/systemd/units/factory-reset-now.target`
Purpose: execute factory reset completion sequence now. Key config: wants `systemd-factory-reset-complete.service`, `RefuseManualStart=yes`. Integration: internal phase target in reset workflow. Risk/study: guard against accidental manual starts.

### `sources/base-system/systemd/units/factory-reset.target`
Purpose: initiate reset flow and reboot into execution phase. Key config: `Wants/Before=systemd-factory-reset-reboot.service`. Integration: request-side entrypoint. Risk/study: sequencing with TPM PCR phase/reset request service matters.

### `sources/base-system/systemd/units/final.target`
Purpose: late shutdown hook phase after unmount sequence started. Key config: no default deps, `After=shutdown.target umount.target`, manual start refused. Integration: hard shutdown services depend on it. Risk/study: wrong ordering can corrupt shutdown semantics.

### `sources/base-system/systemd/units/first-boot-complete.target`
Purpose: marks first-boot initialization completion. Key config: `ConditionFirstBoot=yes`, `RefuseManualStart=yes`. Integration: synchronization point for firstboot/homed/machine-id flows. Risk/study: only active on first boot paths.

### `sources/base-system/systemd/units/getty-pre.target`
Purpose: preparation milestone before login prompts. Integration: getty units order `After=... getty-pre.target`. Risk/study: lightweight anchor target.

### `sources/base-system/systemd/units/getty.target`
Purpose: aggregate target for login prompts. Integration: default getty services `WantedBy=getty.target`; pulled from multi-user. Risk/study: can be satisfied by different getty variants.

### `sources/base-system/systemd/units/getty@.service.in`
Purpose: virtual-console getty template (`/dev/%I`). Key config: `ConditionPathExists=/dev/tty0`, `Before=getty.target`, restart always, alias `autovt@.service`, default `tty1`. Integration: primary VT login spawning. Risk/study: isolate/rescue conflict handling is explicit and easy to break in custom overrides.

### `sources/base-system/systemd/units/graphical.target`
Purpose: graphical runlevel equivalent. Key config: `Requires=multi-user.target`, wants `display-manager.service`, conflicts rescue, isolate allowed. Integration: standard desktop boot target. Risk/study: if display manager fails, target still may be reached via Wants.

### `sources/base-system/systemd/units/halt.target`
Purpose: halt shutdown target. Key config: requires `systemd-halt.service`, timeout action `halt-force`, alias `ctrl-alt-del.target`. Integration: one of final power-state targets. Risk/study: force action after timeout.

### `sources/base-system/systemd/units/hibernate.target`
Purpose: sleep-state target for hibernation. Key config: requires `systemd-hibernate.service`, `StopWhenUnneeded=yes`. Integration: used by sleep stack/policy daemons. Risk/study: only meaningful if hibernate enabled and configured.

### `sources/base-system/systemd/units/hybrid-sleep.target`
Purpose: target for hybrid suspend+hibernate. Similar integration/risk to `hibernate.target`.

### `sources/base-system/systemd/units/imports-pre.target`
Purpose: pre-phase for image import/download subsystem. Key config: `Before=imports.target`, manual start refused. Integration: preparatory ordering anchor.

### `sources/base-system/systemd/units/imports.target`
Purpose: aggregate target for image downloads (`importd`). Integration: enabled into `sysinit.target.wants` when feature built.

### `sources/base-system/systemd/units/initrd-cleanup.service`
Purpose: start initrd teardown by isolating `initrd-switch-root.target`. Key config: initrd assert, `OnFailure=emergency.target`. Integration: bridge from parsed initrd config to switch-root sequence. Risk/study: non-blocking isolate call; failures immediately push emergency.

### `sources/base-system/systemd/units/initrd-fs.target`
Purpose: initrd filesystems milestone. Key config: initrd assert, `After=initrd-parse-etc.service`, failure -> emergency, no default deps. Integration: required by initrd default target path.

### `sources/base-system/systemd/units/initrd-parse-etc.service.in`
Purpose: parse real-root fstab info from initrd context. Key config: requires/after `initrd-root-fs.target`, `OnSuccess=initrd-cleanup.service`, runs `systemd-sysroot-fstab-check`. Integration: synchronization barrier before killing initrd daemons. Risk/study: comments explain transaction-splitting rationale; important for conflict-heavy services.

### `sources/base-system/systemd/units/initrd-root-device.target`
Purpose: initrd milestone for root block device availability. Key config: initrd assert, failure emergency, no default deps.

### `sources/base-system/systemd/units/initrd-root-fs.target`
Purpose: initrd milestone for mounted root fs. Similar semantics to root-device target.

### `sources/base-system/systemd/units/initrd-switch-root.service`
Purpose: service issuing `systemctl switch-root`. Key config: wants `initrd-switch-root.target`, isolate allowed, failure emergency. Integration: execution mechanism for root handoff.

### `sources/base-system/systemd/units/initrd-switch-root.target`
Purpose: orchestrates prerequisites for switch-root. Key config: wants switch-root service + cleanup + udev db cleanup; ordered after initrd fs targets and cleanup. Integration: central handoff barrier. Risk/study: ordering cycles are a common customization pitfall.

### `sources/base-system/systemd/units/initrd-udevadm-cleanup-db.service`
Purpose: cleanup udev DB before switch-root. Key config: conflicts and ordered after udev units; `ExecStart=-udevadm ... --cleanup-db`. Integration: prevents stale initrd device state leak.

### `sources/base-system/systemd/units/initrd-usr-fs.target`
Purpose: initrd `/usr` filesystem readiness target. Failure routes to emergency.

### `sources/base-system/systemd/units/initrd.target`
Purpose: default target inside initrd. Key config: wants root/root-device/fs/usr/parse units, requires `basic.target`, isolate allowed. Integration: top-level initrd boot flow target.

### `sources/base-system/systemd/units/integritysetup-pre.target`
Purpose: pre-target for dm-integrity volume setup; manual start refused.

### `sources/base-system/systemd/units/integritysetup.target`
Purpose: aggregate target for local integrity-protected volumes.

### `sources/base-system/systemd/units/kexec.target`
Purpose: reboot-via-kexec target. Key config: requires `systemd-kexec.service`, timeout action `kexec-force`. Integration: alternate reboot path.

### `sources/base-system/systemd/units/kmod-static-nodes.service.in`
Purpose: generate tmpfiles config for static device nodes from module metadata. Key config: requires CAP_SYS_MODULE and non-empty `modules.devname`, writes `/run/tmpfiles.d/static-nodes.conf`. Integration: consumed by tmpfiles dev setup. Risk/study: only useful when kmod + tmpfiles enabled.

### `sources/base-system/systemd/units/ldconfig.service`
Purpose: rebuild dynamic linker cache during early boot when needed. Key config: conditional on update state/cache presence, ordered before `sysinit.target`, conflicts shutdown/initrd-switch-root. Integration: ensures runtime linker sees fresh libs after updates/extensions. Risk/study: bad ordering can race confext/tmpfiles.

### `sources/base-system/systemd/units/local-fs-pre.target`
Purpose: pre-local-filesystems anchor target; manual start refused.

### `sources/base-system/systemd/units/local-fs.target`
Purpose: local filesystem completion target. Key config: after pre-target, conflicts shutdown, failure -> emergency irreversibly. Integration: foundational `sysinit.target` prerequisite.

### `sources/base-system/systemd/units/machine.slice`
Purpose: cgroup slice for VMs/containers; ordered before `slices.target`.

### `sources/base-system/systemd/units/machines.target`
Purpose: aggregate target for machine/container instances, before multi-user; install wanted by multi-user.

### `sources/base-system/systemd/units/meson.build`
Purpose: authoritative build/install manifest for system units. Key symbols: `units[]` entries (`file`, `conditions`, `symlinks`, `install_tag`), `runlevels` toggle, `.in` Jinja rendering path, conditional install loops, symlink creation logic. Dependencies/integration: maps compile-time feature flags to installed units and aliases; creates udev/hwdb tagged artifacts; installs D-Bus symlink compatibility. Risks/study: condition mismatches silently omit units; symlink semantics (`target.endswith('/')`) affect enablement behavior.

### `sources/base-system/systemd/units/modprobe@.service`
Purpose: explicit module load/sync helper for exceptional early cases. Key config: no default deps, before sysinit, skip when module already loaded (`ConditionKernelModuleLoaded=!%i`). Integration: consumed by mount/services needing module readiness. Risk/study: comment explains intended narrow use.

### `sources/base-system/systemd/units/multi-user.target`
Purpose: non-graphical multi-user operating mode. Key config: requires `basic.target`, conflicts rescue, isolate allowed. Integration: standard server/default runlevel equivalent.

### `sources/base-system/systemd/units/network-online.target`
Purpose: semantic target meaning “network configured/usable,” after `network.target`. Integration: wait-online services pull this in.

### `sources/base-system/systemd/units/network-pre.target`
Purpose: preparatory anchor before network stack starts; manual start refused.

### `sources/base-system/systemd/units/network.target`
Purpose: baseline network stack ready target. Key config: after `network-pre.target`, manual start refused. Integration: used as weak ordering point (not “online”).

### `sources/base-system/systemd/units/nss-lookup.target`
Purpose: compatibility target for host/network name lookup availability. Integration: legacy SysV/LSB dependencies.

### `sources/base-system/systemd/units/nss-user-lookup.target`
Purpose: compatibility target for user/group lookup providers.

### `sources/base-system/systemd/units/paths.target`
Purpose: aggregate target for path units.

### `sources/base-system/systemd/units/poweroff.target`
Purpose: system power-off target requiring `systemd-poweroff.service`; timeout action `poweroff-force`; alias `ctrl-alt-del.target`.

### `sources/base-system/systemd/units/printer.target`
Purpose: passive target for printer support; `StopWhenUnneeded=yes`.

### `sources/base-system/systemd/units/proc-sys-fs-binfmt_misc.automount`
Purpose: automount trigger for `binfmt_misc` fs. Key config: checks proc path/writeability, no default deps, before sysinit and shutdown. Integration: allows on-demand mount early.

### `sources/base-system/systemd/units/proc-sys-fs-binfmt_misc.mount`
Purpose: mount unit for `binfmt_misc`; `WantedBy=sysinit.target`.

### `sources/base-system/systemd/units/quotaon-root.service.in`
Purpose: enable root fs quotas post-quotacheck. Key config: no initrd, `After=systemd-quotacheck-root.service`, before local-fs/shutdown. Integration: root quota activation step.

### `sources/base-system/systemd/units/quotaon@.service.in`
Purpose: enable quotas on arbitrary mount `%f`. Key config: `BindsTo=%i.mount`, after mount and corresponding quotacheck. Integration: per-mount quota enablement.

### `sources/base-system/systemd/units/reboot.target`
Purpose: reboot target requiring `systemd-reboot.service`; timeout action `reboot-force`; alias `ctrl-alt-del.target`.

### `sources/base-system/systemd/units/remote-cryptsetup.target`
Purpose: aggregate for encrypted remote volumes. Key config: after remote-fs-pre + cryptsetup-pre, conflicts shutdown, wanted by multi-user.

### `sources/base-system/systemd/units/remote-fs-pre.target`
Purpose: pre-target for remote filesystems, manual start refused.

### `sources/base-system/systemd/units/remote-fs.target`
Purpose: remote filesystem completion target; default deps disabled, conflicts shutdown, wanted by multi-user.

### `sources/base-system/systemd/units/remote-integritysetup.target`
Purpose: aggregate for remote integrity-protected volumes; similar lifecycle as remote-cryptsetup.

### `sources/base-system/systemd/units/remote-veritysetup.target`
Purpose: aggregate for remote verity-protected volumes; similar lifecycle as remote-cryptsetup.

### `sources/base-system/systemd/units/rescue.service.in`
Purpose: sulogin rescue shell service. Key config: after sysinit/plymouth-start, before shutdown. Integration: backing service for `rescue.target`.

### `sources/base-system/systemd/units/rescue.target`
Purpose: isolate-able rescue mode requiring sysinit + rescue shell.

### `sources/base-system/systemd/units/rpcbind.target`
Purpose: compatibility target for RPC port mapper availability.

### `sources/base-system/systemd/units/serial-getty@.service.in`
Purpose: serial console login template bound to `dev-%i.device`. Key config: getty ordering/rescue conflict handling, credential imports. Integration: serial/headless access path.

### `sources/base-system/systemd/units/shutdown.target`
Purpose: root target of shutdown transaction. Key config: no default deps, manual start refused. Integration: many units conflict/before this.

### `sources/base-system/systemd/units/sigpwr.target`
Purpose: power-failure signal target anchor.

### `sources/base-system/systemd/units/sleep.target`
Purpose: common precondition target for sleep operations. Key config: no default deps, manual start refused, `StopWhenUnneeded=yes`.

### `sources/base-system/systemd/units/slices.target`
Purpose: aggregate slice-unit target. Key config: wants/after `-.slice` and `system.slice`. Integration: establishes base cgroup topology.

### `sources/base-system/systemd/units/smartcard.target`
Purpose: passive smart-card support target (`StopWhenUnneeded=yes`).

### `sources/base-system/systemd/units/sockets.target`
Purpose: aggregate socket activation target.

### `sources/base-system/systemd/units/soft-reboot.target`
Purpose: userspace soft reboot target requiring `systemd-soft-reboot.service`, timeout `soft-reboot-force`.

### `sources/base-system/systemd/units/sound.target`
Purpose: passive sound-card support target.

### `sources/base-system/systemd/units/ssh-access.target`
Purpose: passive target indicating SSH access available.

### `sources/base-system/systemd/units/storage-target-mode.target`
Purpose: isolate-able storage target mode orchestration target. Key config: wants storagetm + udev + networkd + journald sockets + plymouth; conflicts rescue. Integration: special-purpose boot mode.

### `sources/base-system/systemd/units/suspend-then-hibernate.target`
Purpose: target for suspend-then-hibernate flow requiring corresponding service.

### `sources/base-system/systemd/units/suspend.target`
Purpose: target for suspend flow requiring `systemd-suspend.service`.

### `sources/base-system/systemd/units/swap.target`
Purpose: aggregate swap units target.

### `sources/base-system/systemd/units/sys-fs-fuse-connections.mount`
Purpose: mount `fusectl` at `/sys/fs/fuse/connections`. Key config: after+requires `modprobe@fuse.service` due kernel timing race, before sysinit. Integration: control interface for FUSE. Risk/study: explicit race workaround from issue #17586.

### `sources/base-system/systemd/units/sys-kernel-config.mount`
Purpose: mount `configfs`. Key config: requires CAP_SYS_RAWIO and `modprobe@configfs.service` race workaround. Integration: kernel configfs APIs.

### `sources/base-system/systemd/units/sys-kernel-debug.mount`
Purpose: mount `debugfs` before sysinit when supported.

### `sources/base-system/systemd/units/sys-kernel-tracing.mount`
Purpose: mount `tracefs`; disabled in LXC and requires CAP_SYS_RAWIO.

### `sources/base-system/systemd/units/sysinit.target`
Purpose: core system initialization milestone. Key config: wants/after `local-fs.target swap.target`, conflicts emergency and ordered before emergency units. Integration: major dependency root for normal boot.

### `sources/base-system/systemd/units/syslog.socket`
Purpose: `/run/systemd/journal/syslog` datagram socket for syslog handoff. Key config: no default deps, before sockets/shutdown/emergency, permissive mode `0666`, large buffer. Integration: socket-activates distro-provided `syslog.service` alias. Risk/study: alias setup correctness is critical.

### `sources/base-system/systemd/units/system-install.target`
Purpose: isolate-able target for installer mode; requires `basic.target`.

### `sources/base-system/systemd/units/system-systemd\x2dcryptsetup.slice`
Purpose: slice grouping encrypted-volume units; no default deps.

### `sources/base-system/systemd/units/system-systemd\x2dmute\x2dconsole.slice`
Purpose: slice for mute-console services. Key config: `[Slice] ConcurrencySoftMax=1` serializes requests.

### `sources/base-system/systemd/units/system-systemd\x2dveritysetup.slice`
Purpose: slice grouping verity setup units; no default deps.

### `sources/base-system/systemd/units/system-update-cleanup.service`
Purpose: remove offline update diversion symlink and force reboot after update target. Key config: guarded path/symlink conditions for `/system-update` and `/etc/system-update`, `SuccessAction=reboot`. Integration: prevents boot loops into `system-update.target`.

### `sources/base-system/systemd/units/system-update-pre.target`
Purpose: pre-target for offline updates, after sysinit, manual start refused.

### `sources/base-system/systemd/units/system-update.target`
Purpose: offline update execution target. Key config: requires sysinit, after pre-target, isolate allowed, wants cleanup service.

### `sources/base-system/systemd/units/systemd-ask-password-console.path`
Purpose: watches `/run/systemd/ask-password` and dispatches to console agent if no plymouth. Key config: no default deps, before paths/cryptsetup, conflicts emergency/shutdown.

### `sources/base-system/systemd/units/systemd-ask-password-console.service`
Purpose: console ask-password watcher (`systemd-tty-ask-password-agent --watch --console`). Integration: interactive secret entry fallback.

### `sources/base-system/systemd/units/systemd-ask-password-wall.path`
Purpose: watch ask-password directory to trigger wall notifications.

### `sources/base-system/systemd/units/systemd-ask-password-wall.service`
Purpose: broadcast password requests via wall; pre-stops other ask-password frontends.

### `sources/base-system/systemd/units/systemd-ask-password.socket`
Purpose: varlink socket for interactive password API (`io.systemd.AskPassword`), `Accept=yes`.

### `sources/base-system/systemd/units/systemd-ask-password@.service`
Purpose: per-connection ask-password worker (`systemd-ask-password --system --no-tty`).

### `sources/base-system/systemd/units/systemd-backlight@.service.in`
Purpose: load/save per-device backlight level outside initrd. Key config: before sysinit and on shutdown stop; state dir `systemd/backlight`.

### `sources/base-system/systemd/units/systemd-battery-check.service.in`
Purpose: initrd battery safety gate; powers off if too low. Key config: runs before root-device/hibernate-resume, many conditions including kernel cmdline overrides.

### `sources/base-system/systemd/units/systemd-binfmt.service.in`
Purpose: register/unregister binary format handlers from `binfmt.d`. Key config: requires mounted `binfmt_misc`, directory-not-empty checks, before sysinit/shutdown.

### `sources/base-system/systemd/units/systemd-bless-boot.service.in`
Purpose: mark current boot entry “good” after `boot-complete.target`. Integration: boot-loader health workflow.

### `sources/base-system/systemd/units/systemd-boot-check-no-failures.service.in`
Purpose: oneshot gate checking failed units before reaching `boot-complete.target`. Installed `RequiredBy=boot-complete.target`.

### `sources/base-system/systemd/units/systemd-boot-clear-sysfail.service`
Purpose: clear EFI SysFail marker when boot succeeded. Key config: EFI variable conditions; wanted by sysinit.

### `sources/base-system/systemd/units/systemd-boot-random-seed.service`
Purpose: update boot-loader random seed using `bootctl`. Conditions: non-container, non-initrd, EFI feature vars present.

### `sources/base-system/systemd/units/systemd-boot-update.service`
Purpose: automatic bootloader update early in boot; wanted by sysinit.

### `sources/base-system/systemd/units/systemd-bootctl.socket`
Purpose: varlink socket for boot control API (`io.systemd.BootControl`), default deps off.

### `sources/base-system/systemd/units/systemd-bootctl@.service`
Purpose: per-connection bootctl service worker.

### `sources/base-system/systemd/units/systemd-bsod.service.in`
Purpose: full-screen boot-time emergency message display service. Key config: no default deps, after battery check, conflicts shutdown.

### `sources/base-system/systemd/units/systemd-confext-initrd.service`
Purpose: merge config extension images into initrd `/etc`. Key config: many source dir conditions, before local-fs-pre/cryptsetup-pre/tmpfiles, conflicts switch-root, needs loop/dm modules.

### `sources/base-system/systemd/units/systemd-confext-sysroot.service`
Purpose: merge confexts into `/sysroot/etc` in initrd flow; wanted by initrd target.

### `sources/base-system/systemd/units/systemd-confext.service`
Purpose: merge confexts into host `/etc` (non-initrd) before sysinit/tmpfiles; wanted by sysinit.

### `sources/base-system/systemd/units/systemd-coredump.socket`
Purpose: socket-activation endpoint for coredump processing (`/run/systemd/coredump`), bounded connections.

### `sources/base-system/systemd/units/systemd-coredump@.service.in`
Purpose: hardened per-coredump processor. Key config: extensive sandboxing (`PrivateNetwork`, `Protect*`, syscall filters), runtime max 5m, state directory.

### `sources/base-system/systemd/units/systemd-creds.socket`
Purpose: varlink socket for credentials crypto service (`io.systemd.Credentials`), open to local users (`0666`).

### `sources/base-system/systemd/units/systemd-creds@.service`
Purpose: per-connection `systemd-creds` worker; conflicts shutdown/initrd-switch-root.

### `sources/base-system/systemd/units/systemd-exit.service`
Purpose: final service for container exit; requires shutdown+umount+final and `SuccessAction=exit-force`.

### `sources/base-system/systemd/units/systemd-factory-reset-complete.service.in`
Purpose: mark reset complete and retrigger logic. Key config: tied to `factory-reset-now.target`, manual start/stop refused.

### `sources/base-system/systemd/units/systemd-factory-reset-reboot.service`
Purpose: reboot action after factory-reset initiation (`SuccessAction=reboot`).

### `sources/base-system/systemd/units/systemd-factory-reset-request.service.in`
Purpose: create request marker for next-boot reset (UEFI only), ordered before `factory-reset.target`.

### `sources/base-system/systemd/units/systemd-factory-reset.socket`
Purpose: varlink socket for factory reset management API.

### `sources/base-system/systemd/units/systemd-factory-reset@.service.in`
Purpose: per-connection factory reset manager worker.

### `sources/base-system/systemd/units/systemd-firstboot.service`
Purpose: interactive first-boot provisioning (locale/keymap/timezone/root password). Key config: `ConditionFirstBoot=yes`, before sysinit, imports credentials for root account/firstboot fields. Risk/study: interactive TTY dependency.

### `sources/base-system/systemd/units/systemd-fsck-root.service.in`
Purpose: fsck root device before local-fs when root not already RW. Failure routes irreversibly to emergency.

### `sources/base-system/systemd/units/systemd-fsck@.service.in`
Purpose: fsck arbitrary filesystem `%f`, bound to device, no default deps, timeout infinity.

### `sources/base-system/systemd/units/systemd-growfs-root.service.in`
Purpose: grow root filesystem after repart/remount steps.

### `sources/base-system/systemd/units/systemd-growfs@.service.in`
Purpose: grow arbitrary mounted filesystem `%f`, bound to mount unit.

### `sources/base-system/systemd/units/systemd-halt.service`
Purpose: final halt executor after shutdown/umount/final; `SuccessAction=halt-force`.

### `sources/base-system/systemd/units/systemd-hibernate-clear.service.in`
Purpose: clear stale EFI hibernate location metadata on regular boot.

### `sources/base-system/systemd/units/systemd-hibernate-resume.service.in`
Purpose: attempt resume from hibernation in initrd unless `noresume`.

### `sources/base-system/systemd/units/systemd-hibernate.service.in`
Purpose: hibernate action implementation via `systemd-sleep hibernate`.

### `sources/base-system/systemd/units/systemd-homed-activate.service`
Purpose: activate/deactivate all home areas around `systemd-homed.service`.

### `sources/base-system/systemd/units/systemd-homed-firstboot.service`
Purpose: first-boot homed user wizard; before user sessions and first-boot complete target.

### `sources/base-system/systemd/units/systemd-homed.service.in`
Purpose: home area manager daemon (`org.freedesktop.home1`). Key config: broad capabilities and block/hidraw device access, hardened sandbox, state/cache dirs, multi-user install.

### `sources/base-system/systemd/units/systemd-hostnamed.service.in`
Purpose: hostname D-Bus service with strict sandbox and limited write paths (`/etc`, `/run/systemd`).

### `sources/base-system/systemd/units/systemd-hostnamed.socket`
Purpose: varlink socket for hostname service (`io.systemd.Hostname`), started early and kept before shutdown.

### `sources/base-system/systemd/units/systemd-hwdb-update.service.in`
Purpose: rebuild udev hardware database when `/etc` changed or missing default db.

### `sources/base-system/systemd/units/systemd-hybrid-sleep.service.in`
Purpose: hybrid sleep action via `systemd-sleep hybrid-sleep`.

### `sources/base-system/systemd/units/systemd-imds-early-network.service.in`
Purpose: setup pre-IMDS networking early (before network-pre target).

### `sources/base-system/systemd/units/systemd-imds-import.service.in`
Purpose: import system credentials from cloud metadata in initrd, after network-online.

### `sources/base-system/systemd/units/systemd-imdsd.socket`
Purpose: varlink IMDS access socket (`io.systemd.InstanceMetadata`), typically generator-enabled.

### `sources/base-system/systemd/units/systemd-imdsd@.service.in`
Purpose: IMDS service worker with limited user and ambient caps for metadata access/routing tweaks.

### `sources/base-system/systemd/units/systemd-importd.service.in`
Purpose: disk image download/import daemon (`org.freedesktop.import1`). Key config: wants mounts for machines/portables/extensions/confexts, hardened service profile.

### `sources/base-system/systemd/units/systemd-importd.socket`
Purpose: varlink socket for import daemon (`io.systemd.Import`), after remount-fs.

### `sources/base-system/systemd/units/systemd-journal-catalog-update.service`
Purpose: rebuild journal message catalog on `/var` updates.

### `sources/base-system/systemd/units/systemd-journal-flush.service`
Purpose: flush volatile journal to persistent storage and relinquish on stop; ordered before tmpfiles and soft-reboot conflict handling.

### `sources/base-system/systemd/units/systemd-journal-gatewayd.service.in`
Purpose: HTTP journal gateway daemon with sandboxing and journal group access.

### `sources/base-system/systemd/units/systemd-journal-gatewayd.socket`
Purpose: socket for journal gateway (`19531`).

### `sources/base-system/systemd/units/systemd-journal-remote.service.in`
Purpose: remote journal HTTPS sink writing to `/var/log/journal/remote`, strongly sandboxed.

### `sources/base-system/systemd/units/systemd-journal-remote.socket`
Purpose: socket for journal remote sink (`19532`).

### `sources/base-system/systemd/units/systemd-journal-upload.service.in`
Purpose: upload local journals to remote endpoint, depends on network-online, restart with backoff.

### `sources/base-system/systemd/units/systemd-journalctl.socket`
Purpose: varlink socket for journal access service; group-restricted (`systemd-journal`, mode `0660`).

### `sources/base-system/systemd/units/systemd-journalctl@.service`
Purpose: per-connection journal read service (`journalctl --system`) with dynamic user.

### `sources/base-system/systemd/units/systemd-journald-audit.socket`
Purpose: audit netlink ingestion socket for journald, conditioned on audit support and caps.

### `sources/base-system/systemd/units/systemd-journald-dev-log.socket`
Purpose: `/dev/log` compatibility socket, isolate-immune, high buffers.

### `sources/base-system/systemd/units/systemd-journald-sync@.service`
Purpose: namespace-specific journal sync on stop; requires both namespace sockets active.

### `sources/base-system/systemd/units/systemd-journald-varlink@.socket`
Purpose: namespace varlink socket for journald API.

### `sources/base-system/systemd/units/systemd-journald.service.in`
Purpose: primary journal daemon. Key config: no default deps, before sysinit, isolate-immune, soft-reboot-safe ordering, restart always, large capability set and FD store. Integration: central logging hub for almost all units. Risk/study: ordering with sockets/soft-reboot is critical to avoid journal corruption.

### `sources/base-system/systemd/units/systemd-journald.socket`
Purpose: main journald ingress sockets (`/run/systemd/journal/{socket,stdout}`), isolate-immune.

### `sources/base-system/systemd/units/systemd-journald@.service.in`
Purpose: per-namespace journald instance with dedicated runtime/log dirs and tightened AF_UNIX/NETLINK scope.

### `sources/base-system/systemd/units/systemd-journald@.socket`
Purpose: per-namespace journald sockets (`stdout/socket/dev-log`), installable in `sockets.target`.

### `sources/base-system/systemd/units/systemd-kexec.service`
Purpose: final kexec executor after shutdown/umount/final; `SuccessAction=kexec-force`.

### `sources/base-system/systemd/units/systemd-localed.service.in`
Purpose: locale/keymap management service (`org.freedesktop.locale1`) with strict sandbox and `/etc` write access.

### `sources/base-system/systemd/units/systemd-logind-varlink.socket`
Purpose: varlink socket for login/shutdown APIs, service=`systemd-logind.service`.

### `sources/base-system/systemd/units/systemd-logind.service.in`
Purpose: login/session manager (`org.freedesktop.login1`). Key config: wants `user.slice` + DRM module, restarts always, extensive device allowlist and hardening, runtime/session state dirs. Integration: coordinates seats/sessions/inhibitors and shutdown mediation.

### `sources/base-system/systemd/units/systemd-loop@.service`
Purpose: attach file `%f` to loop device via `systemd-dissect`, detach on stop. Key config: requires mounts for file, wants modprobe loop.

### `sources/base-system/systemd/units/systemd-machine-id-commit.service`
Purpose: persist transient `/etc/machine-id` once `/etc` writable and first-boot complete.

### `sources/base-system/systemd/units/systemd-machined.service.in`
Purpose: VM/container registration service (`org.freedesktop.machine1`) requiring `/var/lib/machines`, with mount-related capabilities.

### `sources/base-system/systemd/units/systemd-machined.socket`
Purpose: varlink socket(s) for machine/machine-image APIs.

### `sources/base-system/systemd/units/systemd-modules-load.service.in`
Purpose: load static kernel module list from `modules-load.d` and cmdline keys; early no-default-deps service.

### `sources/base-system/systemd/units/systemd-mountfsd.service.in`
Purpose: DDI filesystem mounter daemon with varlink socket dependency and broad fs/mount capabilities. Risk/study: syscall filtering intentionally disabled pending libseccomp support (documented FIXME).

### `sources/base-system/systemd/units/systemd-mountfsd.socket`
Purpose: varlink socket for mountfsd (`io.systemd.MountFileSystem`), disabled when host-provided endpoint exists.

### `sources/base-system/systemd/units/systemd-mute-console.socket`
Purpose: private varlink socket for console muting operations.

### `sources/base-system/systemd/units/systemd-mute-console@.service`
Purpose: per-request console muting worker.

### `sources/base-system/systemd/units/systemd-network-generator.service.in`
Purpose: generate network units from kernel cmdline/credentials early (`Before=network-pre.target systemd-udevd.service`).

### `sources/base-system/systemd/units/systemd-networkd-persistent-storage.service`
Purpose: toggle persistent storage mode in networkd and manage state dir.

### `sources/base-system/systemd/units/systemd-networkd-resolve-hook.socket`
Purpose: socket endpoint for networkd-resolved hook, started before sockets/shutdown.

### `sources/base-system/systemd/units/systemd-networkd-varlink-metrics.socket`
Purpose: varlink metrics endpoint for networkd.

### `sources/base-system/systemd/units/systemd-networkd-varlink.socket`
Purpose: primary networkd varlink endpoint (`io.systemd.Network`).

### `sources/base-system/systemd/units/systemd-networkd-wait-online.service.in`
Purpose: wait until system network is online; bound to networkd and ordered before `network-online.target`.

### `sources/base-system/systemd/units/systemd-networkd-wait-online@.service.in`
Purpose: interface-specific wait-online variant (`-i %i`).

### `sources/base-system/systemd/units/systemd-networkd.service.in`
Purpose: core network manager (`org.freedesktop.network1`). Key config: no default deps, before network/multi-user, conflicts shutdown/initrd-switch-root, multiple sockets, strict hardening + needed net caps. Integration: primary provider for `network.target` and often `network-online.target`.

### `sources/base-system/systemd/units/systemd-networkd.socket`
Purpose: netlink route socket activation endpoint for networkd (`ListenNetlink=route 1361`).

### `sources/base-system/systemd/units/systemd-nspawn@.service.in`
Purpose: manage one container instance `%i` with nspawn under `machine.slice`. Key config: `PartOf=machines.target`, delegated cgroup, strict device policy plus loop/mapper allowances. Risk/study: device allow rules must stay in sync with nspawn internals.

### `sources/base-system/systemd/units/systemd-nsresourced.service.in`
Purpose: namespace resource manager daemon with socket activation and strong sandboxing.

### `sources/base-system/systemd/units/systemd-nsresourced.socket`
Purpose: varlink socket for namespace resource manager, with host-endpoint bypass condition.

### `sources/base-system/systemd/units/systemd-oomd.service.in`
Purpose: userspace OOM killer daemon (`org.freedesktop.oom1`). Key config: requires PSI + memory controller, reserves memory (`MemoryMin/Low=64M`), very low OOM score, socket dependency. Integration: proactive memory pressure handling before multi-user.

### `sources/base-system/systemd/units/systemd-oomd.socket`
Purpose: socket for managed OOM API (`/run/systemd/oom/...`), conditioned on PSI/memory controller.

### `sources/base-system/systemd/units/systemd-pcrextend.socket`
Purpose: TPM PCR extension varlink socket (`io.systemd.PCRExtend`) when `ConditionSecurity=measured-os`.

### `sources/base-system/systemd/units/systemd-pcrextend@.service.in`
Purpose: per-request PCR extend worker; conflicts shutdown and initrd-switch-root.

### `sources/base-system/systemd/units/systemd-pcrfs-root.service.in`
Purpose: measure root filesystem into TPM PCR; reboot-force on failure under measured-os.

### `sources/base-system/systemd/units/systemd-pcrfs@.service.in`
Purpose: measure arbitrary mounted filesystem into PCR, bound to `%i.mount`.

### `sources/base-system/systemd/units/systemd-pcrlock-file-system.service.in`
Purpose: lock filesystem state to TPM PCR policy (measured-uki) before sysinit.

### `sources/base-system/systemd/units/systemd-pcrlock-firmware-code.service.in`
Purpose: lock firmware code state into PCR policy.

### `sources/base-system/systemd/units/systemd-pcrlock-firmware-config.service.in`
Purpose: lock firmware config state into PCR policy.

### `sources/base-system/systemd/units/systemd-pcrlock-machine-id.service.in`
Purpose: lock machine-id to PCR policy.

### `sources/base-system/systemd/units/systemd-pcrlock-make-policy.service.in`
Purpose: generate PCR policy object (`--location=770`) before sysinit.

### `sources/base-system/systemd/units/systemd-pcrlock-secureboot-authority.service.in`
Purpose: lock SecureBoot authority to PCR policy.

### `sources/base-system/systemd/units/systemd-pcrlock-secureboot-policy.service.in`
Purpose: lock SecureBoot policy to PCR policy.

### `sources/base-system/systemd/units/systemd-pcrlock.socket`
Purpose: varlink socket for PCR lock API (`io.systemd.PCRLock`) under measured-uki.

### `sources/base-system/systemd/units/systemd-pcrlock@.service.in`
Purpose: generic per-request PCR policy builder/manager worker.

### `sources/base-system/systemd/units/systemd-pcrmachine.service.in`
Purpose: measure machine-id into PCR under measured-os; failure triggers reboot-force.

### `sources/base-system/systemd/units/systemd-pcrnvdone.service.in`
Purpose: extend NvPCR separator event after TPM setup, before sysinit/cryptsetup.

### `sources/base-system/systemd/units/systemd-pcrosseparator.service.in`
Purpose: extend OS separator event in initrd across multiple PCRs before root handoff/cryptsetup.

### `sources/base-system/systemd/units/systemd-pcrphase-factory-reset.service.in`
Purpose: PCR phase barrier for factory-reset event.

### `sources/base-system/systemd/units/systemd-pcrphase-initrd.service.in`
Purpose: enter/leave-initrd PCR phase barrier with stop action.

### `sources/base-system/systemd/units/systemd-pcrphase-storage-target-mode.service.in`
Purpose: PCR barrier for storage-target-mode start/stop.

### `sources/base-system/systemd/units/systemd-pcrphase-sysinit.service.in`
Purpose: PCR phase barriers for sysinit/final in host boot.

### `sources/base-system/systemd/units/systemd-pcrphase.service.in`
Purpose: user-phase PCR barrier (`ready`/`shutdown`) before user sessions.

### `sources/base-system/systemd/units/systemd-pcrproduct.service.in`
Purpose: measure product ID into NvPCR-backed state, requires `/var/lib/systemd/nvpcr`.

### `sources/base-system/systemd/units/systemd-portabled.service.in`
Purpose: portable service manager daemon (`org.freedesktop.portable1`) with loop module dependency and mount-related caps.

### `sources/base-system/systemd/units/systemd-poweroff.service`
Purpose: final poweroff executor after shutdown/umount/final; `SuccessAction=poweroff-force`.

### `sources/base-system/systemd/units/systemd-pstore.service.in`
Purpose: archive persistent platform crash storage (`/sys/fs/pstore`) early in boot.

### `sources/base-system/systemd/units/systemd-quotacheck-root.service.in`
Purpose: quota check on root filesystem (non-initrd), before local-fs.

### `sources/base-system/systemd/units/systemd-quotacheck@.service.in`
Purpose: quota check on arbitrary mount `%f`, bound to mount unit.

### `sources/base-system/systemd/units/systemd-random-seed.service.in`
Purpose: load/save kernel random seed, waits for entropy init (10m timeout), before first-boot complete.

### `sources/base-system/systemd/units/systemd-reboot.service`
Purpose: final reboot executor after shutdown/umount/final; `SuccessAction=reboot-force`.

### `sources/base-system/systemd/units/systemd-remount-fs.service.in`
Purpose: remount root/kernel filesystems according to fstab/options before local-fs-pre.

### `sources/base-system/systemd/units/systemd-repart.service`
Purpose: repartition root disk (non-container) in initrd path before root-fs. Key config: success also on exit 76/77.

### `sources/base-system/systemd/units/systemd-repart.socket`
Purpose: varlink socket for repart API (`io.systemd.Repart`).

### `sources/base-system/systemd/units/systemd-repart@.service`
Purpose: per-request repart worker; depends on loop/dm modules.

### `sources/base-system/systemd/units/systemd-report-basic.socket`
Purpose: varlink socket for basic system metrics reporting.

### `sources/base-system/systemd/units/systemd-report-basic@.service.in`
Purpose: hardened dynamic-user worker serving basic metrics endpoint.

### `sources/base-system/systemd/units/systemd-report-cgroup.socket`
Purpose: varlink socket for cgroup report API.

### `sources/base-system/systemd/units/systemd-report-cgroup@.service.in`
Purpose: hardened short-lived worker for cgroup reports.

### `sources/base-system/systemd/units/systemd-resolved-monitor.socket`
Purpose: varlink monitor socket for resolved events (`io.systemd.Resolve.Monitor`).

### `sources/base-system/systemd/units/systemd-resolved-varlink.socket`
Purpose: primary resolved varlink socket (`io.systemd.Resolve`).

### `sources/base-system/systemd/units/systemd-resolved.service.in`
Purpose: DNS/stub resolver manager (`org.freedesktop.resolve1`). Key config: no default deps, before sysinit/network/nss-lookup, strict sandbox, imports DNS/search credentials. Integration: provider for `nss-lookup.target` and name resolution APIs.

### `sources/base-system/systemd/units/systemd-rfkill.service.in`
Purpose: manage rfkill state persist/restore daemon tied to rfkill device.

### `sources/base-system/systemd/units/systemd-rfkill.socket`
Purpose: watch `/dev/rfkill` and activate rfkill service; requires rfkill state storage mount.

### `sources/base-system/systemd/units/systemd-soft-reboot.service`
Purpose: final userspace soft reboot executor after shutdown/umount/final.

### `sources/base-system/systemd/units/systemd-storage-block.socket`
Purpose: varlink socket for simple block-backed storage provider.

### `sources/base-system/systemd/units/systemd-storage-block@.service.in`
Purpose: per-request storage-block provider worker.

### `sources/base-system/systemd/units/systemd-storage-fs.socket`
Purpose: varlink socket for filesystem-backed storage provider; requires `/var/lib/storage`.

### `sources/base-system/systemd/units/systemd-storage-fs@.service.in`
Purpose: per-request storage-fs provider worker.

### `sources/base-system/systemd/units/systemd-storagetm.service.in`
Purpose: NVMe-TCP storage target mode service (non-container), interactive TTY, reboots on success/failure. Integration: used by `storage-target-mode.target`.

### `sources/base-system/systemd/units/systemd-suspend-then-hibernate.service.in`
Purpose: executes `systemd-sleep suspend-then-hibernate`.

### `sources/base-system/systemd/units/systemd-suspend.service.in`
Purpose: executes `systemd-sleep suspend`.

### `sources/base-system/systemd/units/systemd-sysctl.service.in`
Purpose: apply sysctl settings early; after modules-load, before sysinit, imports `sysctl.*` credentials.

### `sources/base-system/systemd/units/systemd-sysext-initrd.service`
Purpose: merge sysext images into initrd `/usr`/`/opt`; similar lifecycle to confext-initrd.

### `sources/base-system/systemd/units/systemd-sysext-sysroot.service`
Purpose: merge sysexts into `/sysroot/usr` and `/sysroot/opt` in initrd context.

### `sources/base-system/systemd/units/systemd-sysext.service`
Purpose: merge host sysext images before sysinit/tmpfiles (non-initrd).

### `sources/base-system/systemd/units/systemd-sysext.socket`
Purpose: varlink socket for sysext management API.

### `sources/base-system/systemd/units/systemd-sysext@.service`
Purpose: per-connection sysext service worker.

### `sources/base-system/systemd/units/systemd-sysinstall.service`
Purpose: interactive system installer service with reboot and console muting options.

### `sources/base-system/systemd/units/systemd-sysupdate-reboot.service`
Purpose: oneshot action to reboot after sysupdate; companion to reboot timer.

### `sources/base-system/systemd/units/systemd-sysupdate-reboot.timer`
Purpose: scheduled reboot trigger (daily 04:10 + random delay) for update workflow.

### `sources/base-system/systemd/units/systemd-sysupdate.service`
Purpose: automatic update service (network-online dependent) with mount-related capabilities/hardening.

### `sources/base-system/systemd/units/systemd-sysupdate.timer`
Purpose: periodic/persistent update scheduling (boot + 2h + weekly Saturday, randomized).

### `sources/base-system/systemd/units/systemd-sysupdated.service.in`
Purpose: long-running update D-Bus daemon (`org.freedesktop.sysupdate1`) with constrained capabilities.

### `sources/base-system/systemd/units/systemd-sysusers.service`
Purpose: create/update system users/groups before tmpfiles and sysinit, optionally from credentials.

### `sources/base-system/systemd/units/systemd-time-wait-sync.service.in`
Purpose: block until kernel clock synchronized; orders before `time-sync.target`. Risk/study: `TimeoutStartSec=infinity` may intentionally hold dependent units.

### `sources/base-system/systemd/units/systemd-timedated.service.in`
Purpose: time/date management D-Bus service (`org.freedesktop.timedate1`) with CAP_SYS_TIME and strict sandbox.

### `sources/base-system/systemd/units/systemd-timesyncd.service.in`
Purpose: SNTP client daemon (`org.freedesktop.timesync1`) before sysinit/time-set, with CAP_SYS_TIME and restart always.

### `sources/base-system/systemd/units/systemd-tmpfiles-clean.service`
Purpose: execute tmpfiles cleanup, ordered after local-fs and time-set, allowed `DATAERR`.

### `sources/base-system/systemd/units/systemd-tmpfiles-clean.timer`
Purpose: daily tmp cleanup timer (`OnBootSec=15min`, `OnUnitActiveSec=1d`).

### `sources/base-system/systemd/units/systemd-tmpfiles-setup-dev-early.service`
Purpose: early graceful creation of static `/dev` nodes before udev and local-fs-pre.

### `sources/base-system/systemd/units/systemd-tmpfiles-setup-dev.service`
Purpose: regular static `/dev` node creation after early pass.

### `sources/base-system/systemd/units/systemd-tmpfiles-setup.service`
Purpose: create/remove boot-time system files/dirs (excluding `/dev`) after local-fs/sysusers/journald. Key config: imports multiple credential namespaces (`tmpfiles`, motd/issue, hosts, root ssh keys).

### `sources/base-system/systemd/units/systemd-tpm2-clear.service.in`
Purpose: request TPM clear during factory reset path when measured-os and PPI support exist.

### `sources/base-system/systemd/units/systemd-tpm2-setup-early.service.in`
Purpose: early TPM SRK initialization (including initrd/measured-os paths) before sysinit.

### `sources/base-system/systemd/units/systemd-tpm2-setup.service.in`
Purpose: host TPM SRK setup with persistent state in `/var/lib/systemd` (non-initrd).

### `sources/base-system/systemd/units/systemd-tpm2-swtpm.service.in`
Purpose: software TPM fallback daemon and state carry-over across initrd transition.

### `sources/base-system/systemd/units/systemd-udev-load-credentials.service`
Purpose: load udev config/rules from credentials before `systemd-udevd.service`. Integration: enables dynamic policy injection in early boot. Risk/study: credential trust chain becomes security-critical.

