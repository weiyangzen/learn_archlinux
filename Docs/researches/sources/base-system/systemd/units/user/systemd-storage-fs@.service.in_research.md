# Research: sources/base-system/systemd/units/user/systemd-storage-fs@.service.in

Source group: `group-009183-4630ad0a16ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/units/user/app.slice`
- **Purpose:** Default slice for interactive user applications.
- **Key config:** `CPUWeight=100` (normal CPU share).
- **Dependencies/integration:** Referenced by user services/slices as placement target.
- **Risks/study notes:** Weight only matters under CPU contention; verify sibling slices (`background.slice`, `session.slice`) to understand effective scheduling.

### `sources/base-system/systemd/units/user/background.slice`
- **Purpose:** Slice for lower-priority background user jobs.
- **Key config:** `CPUWeight=30` (reduced share vs default 100).
- **Dependencies/integration:** Used by maintenance tasks (e.g., tmpfiles clean) to de-prioritize work.
- **Risks/study notes:** Can starve background cleanup on busy systems; monitor delayed housekeeping behavior.

### `sources/base-system/systemd/units/user/basic.target`
- **Purpose:** Core synchronization target for user manager startup.
- **Key config:** `Wants=` and `After=` on `sockets.target`, `timers.target`, `paths.target`.
- **Dependencies/integration:** Upstream anchor for `default.target` and other targets requiring baseline facilities.
- **Risks/study notes:** If socket/timer/path activation is broken, many user units appear “started” but nonfunctional.

### `sources/base-system/systemd/units/user/bluetooth.target`
- **Purpose:** Passive target grouping Bluetooth-related user services.
- **Key config:** `StopWhenUnneeded=yes`.
- **Dependencies/integration:** Pulled in by consumers/providers of Bluetooth functionality.
- **Risks/study notes:** Manual start/stop patterns may be transient; ensure dependent units have proper `Wants=/PartOf=` links.

### `sources/base-system/systemd/units/user/capsule@.target`
- **Purpose:** Per-instance “capsule” top-level target.
- **Key config:** Template `%i`; `Requires=basic.target`; `AllowIsolate=yes`.
- **Dependencies/integration:** Creates isolated per-capsule user target graph after core bootstrap.
- **Risks/study notes:** Isolating can stop unrelated units; inspect isolation semantics before production use.

### `sources/base-system/systemd/units/user/default.target`
- **Purpose:** Main default user target (session steady state).
- **Key config:** `Requires=basic.target`, `After=basic.target`, `AllowIsolate=yes`.
- **Dependencies/integration:** Primary boot goal for user manager; install links typically target this.
- **Risks/study notes:** Isolating to another target can prune active services unexpectedly.

### `sources/base-system/systemd/units/user/exit.target`
- **Purpose:** Explicit session-exit orchestration target.
- **Key config:** `DefaultDependencies=no`; requires/after `systemd-exit.service`; `AllowIsolate=yes`.
- **Dependencies/integration:** Isolation to this target triggers controlled user-manager termination path.
- **Risks/study notes:** Non-default dependency mode requires careful ordering assumptions during shutdown.

### `sources/base-system/systemd/units/user/graphical-session-pre.target`
- **Purpose:** Hook point for services that must run before graphical session.
- **Key config:** `Before=graphical-session.target`, `RefuseManualStart=yes`, `StopWhenUnneeded=yes`.
- **Dependencies/integration:** Requires `basic.target`; intended to be pulled transitively by graphical stack.
- **Risks/study notes:** Cannot be started manually; missing pull-in means pre-session hooks never run.

### `sources/base-system/systemd/units/user/graphical-session.target`
- **Purpose:** Lifetime target representing active graphical session.
- **Key config:** `Requires=basic.target`, `RefuseManualStart=yes`, `StopWhenUnneeded=yes`.
- **Dependencies/integration:** Session-scoped user services often bind to this target.
- **Risks/study notes:** If compositor/DE does not hold this target, graphical-bound units may flap or never start.

### `sources/base-system/systemd/units/user/machine.slice`
- **Purpose:** Slice namespace for user-level VM/container units.
- **Key config:** No resource knobs here; just named slice.
- **Dependencies/integration:** Used by `systemd-nspawn@`/`systemd-vmspawn@` and machined-related units.
- **Risks/study notes:** Resource controls inherited/defaulted elsewhere; add drop-ins for quotas.

### `sources/base-system/systemd/units/user/machines.target`
- **Purpose:** Aggregate target for user-managed VMs/containers.
- **Key config:** `Before=default.target`; install `WantedBy=default.target`.
- **Dependencies/integration:** Starts as part of default user boot when enabled, hosting machine instances.
- **Risks/study notes:** Early ordering can impact session startup time if heavy machine workloads are wanted.

### `sources/base-system/systemd/units/user/meson.build`
- **Purpose:** Build/install manifest for user unit files.
- **Key config:** `units` array; conditional install via `conf.get(...)`; template rendering for `.in` with `jinja2_cmdline`; symlink generation logic.
- **Dependencies/integration:** Controls which units exist in packaged output (`ENABLE_MACHINED`, `ENABLE_IMPORTD`, `ENABLE_PORTABLED`, `ENABLE_NSPAWN`, `ENABLE_VMSPAWN`, `ENABLE_XDG_AUTOSTART`).
- **Risks/study notes:** Feature flags can silently remove expected units; symlink target rules (`.../` semantics) are easy to misconfigure.

### `sources/base-system/systemd/units/user/paths.target`
- **Purpose:** Synchronization target for path-activated units.
- **Key config:** Minimal metadata only.
- **Dependencies/integration:** Pulled by `basic.target` so path units are part of baseline user manager state.
- **Risks/study notes:** No direct activation without `.path` units linked to it.

### `sources/base-system/systemd/units/user/printer.target`
- **Purpose:** Passive target for printer-related user services.
- **Key config:** `StopWhenUnneeded=yes`.
- **Dependencies/integration:** Acts as demand-driven grouping point.
- **Risks/study notes:** Units must express dependencies correctly or target may never stay active.

### `sources/base-system/systemd/units/user/session.slice`
- **Purpose:** Core session slice for essential user-session services.
- **Key config:** `CPUWeight=100`.
- **Dependencies/integration:** Resource domain likely for core per-session daemons distinct from app/background slices.
- **Risks/study notes:** Without memory/IO limits, only CPU proportion is defined.

### `sources/base-system/systemd/units/user/shutdown.target`
- **Purpose:** User-manager shutdown synchronization target.
- **Key config:** `DefaultDependencies=no`; `RefuseManualStart=yes`.
- **Dependencies/integration:** Referenced by exit services and conflict ordering in setup/cleanup units.
- **Risks/study notes:** Non-default deps mean fewer implicit safeguards; rely on explicit order edges.

### `sources/base-system/systemd/units/user/smartcard.target`
- **Purpose:** Passive target for smart-card-related user services.
- **Key config:** `StopWhenUnneeded=yes`.
- **Dependencies/integration:** Demand-based aggregation in session.
- **Risks/study notes:** Lifecycle tied to dependents; weak dependency graph causes unexpected stop/start churn.

### `sources/base-system/systemd/units/user/sockets.target`
- **Purpose:** Anchor target for user socket units.
- **Key config:** Minimal definition.
- **Dependencies/integration:** Wanted by `basic.target`; many sockets install symlinks into `sockets.target.wants/`.
- **Risks/study notes:** If this target ordering is altered, socket-activation readiness shifts.

### `sources/base-system/systemd/units/user/sound.target`
- **Purpose:** Passive target for sound-card user services.
- **Key config:** `StopWhenUnneeded=yes`.
- **Dependencies/integration:** Grouping for audio-related units in user scope.
- **Risks/study notes:** Can stop when no dependent remains; verify `PartOf`/`BindsTo` choices for audio stack.

### `sources/base-system/systemd/units/user/systemd-ask-password.socket`
- **Purpose:** User-scope varlink socket for interactive password queries.
- **Key config:** `DefaultDependencies=no`; `Before=sockets.target`; `ListenStream=%t/systemd/io.systemd.AskPassword`; `Accept=yes`; `SocketMode=0600`.
- **Dependencies/integration:** Spawns instance service `systemd-ask-password@.service` per connection.
- **Risks/study notes:** `Accept=yes` implies per-connection process overhead; strict mode `0600` limits exposure as intended.

### `sources/base-system/systemd/units/user/systemd-ask-password@.service`
- **Purpose:** Per-connection handler for password prompts.
- **Key config:** `ExecStart=-systemd-ask-password --user --no-tty`; `DefaultDependencies=no`; leading `-` ignores non-zero exit.
- **Dependencies/integration:** Activated from ask-password socket.
- **Risks/study notes:** Ignored failures can hide UX issues; check logs when prompts seem missing.

### `sources/base-system/systemd/units/user/systemd-exit.service`
- **Purpose:** Final service forcing user-manager exit.
- **Key config:** `DefaultDependencies=no`; requires/after `shutdown.target`; `SuccessAction=exit-force`; `Slice=-.slice`.
- **Dependencies/integration:** Required by `exit.target`.
- **Risks/study notes:** `exit-force` is abrupt by design; ensure critical user services handle termination cleanly.

### `sources/base-system/systemd/units/user/systemd-importd.service.in`
- **Purpose:** User-scope disk image import/download daemon.
- **Key config:** `Type=notify`; `BusName=org.freedesktop.import1`; hardened sandbox directives; template vars `{{LIBEXECDIR}}`, `{{SERVICE_WATCHDOG}}`.
- **Dependencies/integration:** Socket/dbus activated companion to `systemd-importd.socket`; built only with `ENABLE_IMPORTD`.
- **Risks/study notes:** Syscall/address-family restrictions may break uncommon workflows; validate with real import operations.

### `sources/base-system/systemd/units/user/systemd-importd.socket`
- **Purpose:** Varlink socket endpoint for importd.
- **Key config:** `ListenStream=%t/systemd/io.systemd.Import`; varlink registry symlink; mode `0600`.
- **Dependencies/integration:** Triggers importd service and exposes local API.
- **Risks/study notes:** User-runtime-path dependency (`%t`) means service is session-runtime scoped, not system-wide.

### `sources/base-system/systemd/units/user/systemd-journalctl.socket`
- **Purpose:** On-demand user journal access socket.
- **Key config:** `ListenStream=%t/systemd/io.systemd.JournalAccess`; `Accept=yes`; mode `0600`.
- **Dependencies/integration:** Spawns `systemd-journalctl@.service` instances.
- **Risks/study notes:** Per-connection `journalctl` process can be heavy under many concurrent clients.

### `sources/base-system/systemd/units/user/systemd-journalctl@.service`
- **Purpose:** Instance service serving journal access requests.
- **Key config:** `ExecStart=journalctl --user`.
- **Dependencies/integration:** Paired with journal access socket activation.
- **Risks/study notes:** Output/permission model depends on caller transport and varlink protocol expectations.

### `sources/base-system/systemd/units/user/systemd-machined.service.in`
- **Purpose:** User-scope machine registration daemon (VM/container metadata).
- **Key config:** `BusName=org.freedesktop.machine1`; `ExecStart={{LIBEXECDIR}}/systemd-machined --user`; wants/after `machine.slice`; hardening + watchdog template.
- **Dependencies/integration:** Feature-gated by `ENABLE_MACHINED`; paired with machined socket and `machines.target` ecosystem.
- **Risks/study notes:** Depends on machine stack availability; over-restrictive sandboxing may affect mount-related operations.

### `sources/base-system/systemd/units/user/systemd-machined.socket`
- **Purpose:** Socket/varlink entrypoints for machine and machine-image APIs.
- **Key config:** `ListenStream=%t/systemd/machine/io.systemd.Machine`; multiple `Symlinks=` entries for varlink registry; `SocketMode=0600`.
- **Dependencies/integration:** Activates machined daemon on demand.
- **Risks/study notes:** Multiple registry aliases increase integration flexibility but raise debugging complexity for client resolution.

### `sources/base-system/systemd/units/user/systemd-nspawn@.service.in`
- **Purpose:** Template for user-managed container instances.
- **Key config:** `ExecStart=systemd-nspawn ... --machine=%i`; cleanup post-stop; `Type=notify`; `Slice=machine.slice`; `Delegate=yes`; `TasksMax=16384`; watchdog template.
- **Dependencies/integration:** `PartOf=machines.target`; installed only if `ENABLE_NSPAWN`; wanted by `machines.target`.
- **Risks/study notes:** Delegation and large task limits increase capability and resource impact; requires kernel/user namespace support.

### `sources/base-system/systemd/units/user/systemd-portabled.service.in`
- **Purpose:** User-scope portable service manager daemon.
- **Key config:** `BusName=org.freedesktop.portable1`; strong hardening (`IPAddressDeny=any`, syscall/address restrictions); template vars for executable/watchdog.
- **Dependencies/integration:** Enabled only with `ENABLE_PORTABLED`; D-Bus service alias created at install.
- **Risks/study notes:** Network deny and syscall filters can block edge cases; validate expected portable-image operations.

### `sources/base-system/systemd/units/user/systemd-storage-fs.socket`
- **Purpose:** Socket-activated filesystem-backed storage provider endpoint.
- **Key config:** `Before=sockets.target`; `ListenStream=%t/systemd/io.systemd.StorageProvider/fs`; `Accept=yes`; `MaxConnectionsPerSource=16`; install `WantedBy=sockets.target`.
- **Dependencies/integration:** Activates `systemd-storage-fs@.service` instances.
- **Risks/study notes:** Connection cap can throttle abusive clients but may limit legitimate bursts.

### `sources/base-system/systemd/units/user/systemd-storage-fs@.service.in`
- **Purpose:** Per-connection storage provider worker.
- **Key config:** `ExecStart=-{{LIBEXECDIR}}/systemd-storage-fs --user` (non-zero ignored).
- **Dependencies/integration:** Instance unit for storage-fs socket activation.
- **Risks/study notes:** Failure suppression can mask provider faults unless logs are monitored.

### `sources/base-system/systemd/units/user/systemd-tmpfiles-clean.service`
- **Purpose:** Periodic user temp-file cleanup job.
- **Key config:** `DefaultDependencies=no`; `Conflicts=shutdown.target`; `Before=basic.target shutdown.target`; `ExecStart=systemd-tmpfiles --user --clean`; `Slice=background.slice`; `IOSchedulingClass=idle`.
- **Dependencies/integration:** Usually triggered by its timer.
- **Risks/study notes:** Idle IO + low CPU share can delay cleanup significantly on busy hosts.

### `sources/base-system/systemd/units/user/systemd-tmpfiles-clean.timer`
- **Purpose:** Schedules recurring tmpfiles cleanup.
- **Key config:** `OnStartupSec=5min`; `OnUnitActiveSec=1d`; `WantedBy=timers.target`.
- **Dependencies/integration:** Pulls in clean service through timer activation under user timer framework.
- **Risks/study notes:** Interval is relative to last run; missed runs during inactive sessions may defer cleanup.

### `sources/base-system/systemd/units/user/systemd-tmpfiles-setup.service`
- **Purpose:** Boot/session-start creation/removal of user tmpfiles-managed paths.
- **Key config:** `DefaultDependencies=no`; conflicts/before `shutdown.target`; `RefuseManualStop=yes`; oneshot with `RemainAfterExit=yes`; `--create --remove --boot`.
- **Dependencies/integration:** Installed into `basic.target` startup.
- **Risks/study notes:** Marked active after exit; troubleshooting requires checking execution history/logs, not process state.

### `sources/base-system/systemd/units/user/systemd-vmspawn@.service.in`
- **Purpose:** Template for user-managed VM instances.
- **Key config:** `ExecStart=systemd-vmspawn ... --machine=%i`; `Type=notify`; `Slice=machine.slice`; `TimeoutSec=2min`; watchdog template.
- **Dependencies/integration:** `PartOf=machines.target`; installed when `ENABLE_VMSPAWN`; wanted by `machines.target`.
- **Risks/study notes:** VM startup timeouts/resources may need tuning; depends on host virtualization support.

### `sources/base-system/systemd/units/user/timers.target`
- **Purpose:** Anchor target for user timers.
- **Key config:** `DefaultDependencies=no`; `Conflicts=shutdown.target`.
- **Dependencies/integration:** Wanted by timer units; pulled by `basic.target`.
- **Risks/study notes:** Non-default dependency behavior affects shutdown/start ordering of timer subsystem.

### `sources/base-system/systemd/units/user/xdg-desktop-autostart.target`
- **Purpose:** Lifecycle target for XDG autostart application startup.
- **Key config:** `RefuseManualStart=yes`; `StopWhenUnneeded=yes`.
- **Dependencies/integration:** Feature-gated by `ENABLE_XDG_AUTOSTART`; acts as controlled hook for autostart orchestration.
- **Risks/study notes:** If not pulled by session components, desktop autostart apps may silently not launch.

