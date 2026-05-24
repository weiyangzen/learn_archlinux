# Research: sources/virtualization-containers/podman/contrib/systemd/user/podman-user-wait-network-online.service

Source group: `group-034609-7fc7153a5038`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/contrib/systemd/user/podman-auto-update.service.in`
- **Purpose:** Runs Podman image/container auto-updates as a user-level oneshot service.
- **Important symbols/config:** `ExecStart=@@PODMAN@@ auto-update`; post-step `ExecStartPost=@@PODMAN@@ image prune -f`; network ordering via `Wants/After=network-online.target`.
- **Dependencies:** Podman binary path substituted from `@@PODMAN@@`; expects network availability and valid auto-update labels/policies on managed containers.
- **Integration role:** Paired with `podman-auto-update.timer` to provide periodic unattended updates plus image cleanup.
- **Risks:** Forced prune (`-f`) may remove images still desired for rollback/offline use; update timing can restart workloads unexpectedly.
- **Study notes:** Check how user-level `network-online.target` is satisfied (see dedicated wait unit in this group).

## `sources/virtualization-containers/podman/contrib/systemd/user/podman-auto-update.timer`
- **Purpose:** Schedules daily execution of the auto-update service.
- **Important symbols/config:** `OnCalendar=daily`, `RandomizedDelaySec=900` (up to 15 min jitter), `Persistent=true` (catch-up run after downtime).
- **Dependencies:** Targets `timers.target`; implicitly drives matching service unit.
- **Integration role:** Trigger mechanism for `podman-auto-update.service`.
- **Risks:** Missed-day catch-up plus random delay can cluster updates near login/boot times for user sessions.
- **Study notes:** Confirm effective next/last run with `systemctl --user list-timers`.

## `sources/virtualization-containers/podman/contrib/systemd/user/podman-clean-transient.service.in`
- **Purpose:** One-boot cleanup for leftover Podman artifacts when transient storage mode leaves partial state after unclean boots.
- **Important symbols/config:** `ExecStart=@@PODMAN@@ system prune --external`; `RequiresMountsFor=%t/containers`; ordered after `local-fs.target` and `boot-complete.target`.
- **Dependencies:** Podman prune support for `--external`; `%t` runtime dir mount; `boot-complete.target`.
- **Integration role:** Prevents unbounded growth/inconsistency of residual files in transient-storage workflows.
- **Risks:** Prune scope may remove external leftovers aggressively; reliance on `boot-complete.target` availability in user context may vary by distro/session setup.
- **Study notes:** This unit is explicitly scoped to transient mode; not a general periodic prune.

## `sources/virtualization-containers/podman/contrib/systemd/user/podman-kube@.service.in`
- **Purpose:** User-level template unit to run Kubernetes YAML workloads through Podman (`kube play/down`).
- **Important symbols/config:** Template instance `%I`; `ExecStart=... kube play --replace --service-container=true %I`; `ExecStop=... kube down %I`; `Type=notify`; `Environment=PODMAN_SYSTEMD_UNIT=%n`.
- **Dependencies:** Network readiness and container runtime dir mount (`RequiresMountsFor=%t/containers`); Podman kube functionality.
- **Integration role:** Bridges declarative K8s manifests into systemd-managed lifecycle at user scope.
- **Risks:** `--replace` enforces reconciliation that can recreate running resources; stop timeout (`TimeoutStopSec=70`) may be tight for slow shutdown paths.
- **Study notes:** `%I` must resolve to the kube YAML reference expected by Podman.

## `sources/virtualization-containers/podman/contrib/systemd/user/podman-restart.service.in`
- **Purpose:** Starts all containers marked to start on boot, and stops all service containers on unit stop.
- **Important symbols/config:** `ExecStart=... start --all --filter should-start-on-boot=true`; `ExecStop=... stop --service --all`; `RemainAfterExit=true`; logging env var injection.
- **Dependencies:** Podman restart-policy metadata and filter behavior; network ordering.
- **Integration role:** User-session bootstrap/shutdown orchestration for restart-managed containers.
- **Risks:** Broad `--all` scope can affect more containers than intended in shared user context; stop path may halt service containers that were manually started for other purposes.
- **Study notes:** `StartLimitIntervalSec=0` disables rate-limit window, reducing startup throttling.

## `sources/virtualization-containers/podman/contrib/systemd/user/podman-user-wait-network-online.service`
- **Purpose:** User oneshot helper to wait until system-level `network-online.target` is active.
- **Important symbols/config:** Shell loop: `until systemctl is-active network-online.target; do sleep 0.5; done`; `TimeoutStartSec=90s`; `RemainAfterExit=yes`.
- **Dependencies:** `systemctl` visibility from user context to system target state.
- **Integration role:** Workaround unit for user services that need real network readiness semantics.
- **Risks:** If network never reaches target within 90s, dependent chains fail; polling loop is simple and may not handle edge states beyond active/inactive.
- **Study notes:** Linked issue in docs suggests this exists to resolve a known user-vs-system target gap.

## `sources/virtualization-containers/podman/contrib/systemd/user/podman.service.in`
- **Purpose:** Runs Podman API service daemon in user mode.
- **Important symbols/config:** `Requires/After=podman.socket` for socket activation tie-in; `ExecStart=@@PODMAN@@ $LOGGING system service`; `Delegate=true`; `KillMode=process`; `Type=exec`.
- **Dependencies:** Companion `podman.socket`; Podman system-service support.
- **Integration role:** API backend for Podman clients/tools over the user socket.
- **Risks:** `KillMode=process` can leave child processes if not managed by Podman; log level fixed to info may be verbose.
- **Study notes:** Socket-first activation pattern reduces always-on daemon requirement.

## `sources/virtualization-containers/podman/contrib/systemd/user/podman.socket`
- **Purpose:** Defines user-level Podman API Unix socket endpoint.
- **Important symbols/config:** `ListenStream=%t/podman/podman.sock`; `SocketMode=0660`; installed under `sockets.target`.
- **Dependencies:** Runtime dir `%t` and service unit that consumes the socket (`podman.service`).
- **Integration role:** Entry point for socket activation and client connectivity.
- **Risks:** `0660` requires correct group/user permissions; misconfigured permissions can block clients or overexpose access.
- **Study notes:** `%t` keeps socket in user runtime space, aligning with rootless Podman operation.

