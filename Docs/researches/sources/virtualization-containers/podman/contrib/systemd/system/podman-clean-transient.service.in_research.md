# Research: sources/virtualization-containers/podman/contrib/systemd/system/podman-clean-transient.service.in

Source group: `group-034608-ad3a7c478735`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/contrib/systemd/system/podman-auto-update.service.in`
- **Purpose:** One-shot systemd service to update Podman-managed containers/images and then prune unused images.
- **Important symbols/config:**
  - `ExecStart=@@PODMAN@@ auto-update`
  - `ExecStartPost=@@PODMAN@@ image prune -f`
  - `Type=oneshot`
  - `@@PODMAN@@` is a template placeholder replaced with actual podman binary path at build/install time.
- **Dependencies/order:** `Wants=`/`After=network-online.target` ensures network is up before updates.
- **Integration role:** Paired with `podman-auto-update.timer`; this service is the unit the timer triggers.
- **Risks:** Forced prune (`-f`) may remove cached images needed for quick rollback; update timing could restart workloads unexpectedly.
- **Study notes:** Compare with `podman-auto-update(1)` behavior for label-based update eligibility and restart semantics.

---

### `sources/virtualization-containers/podman/contrib/systemd/system/podman-auto-update.timer`
- **Purpose:** Schedules periodic execution of auto-update service.
- **Important symbols/config:**
  - `OnCalendar=daily`
  - `RandomizedDelaySec=900` (up to 15 min jitter)
  - `Persistent=true` (missed runs execute after boot)
- **Dependencies/order:** No explicit `Unit=` set, so systemd default naming ties it to `podman-auto-update.service`.
- **Integration role:** Operational scheduler for unattended updates in the systemd timer framework.
- **Risks:** Daily cadence may be too aggressive for production change control; persistent catch-up may trigger updates shortly after downtime.
- **Study notes:** Validate with `systemctl list-timers` and tune calendar/jitter for fleet-wide rollout control.

---

### `sources/virtualization-containers/podman/contrib/systemd/system/podman-clean-transient.service.in`
- **Purpose:** Boot-time cleanup for transient-storage setups to remove stale external Podman state after unclean shutdowns.
- **Important symbols/config:**
  - `ExecStart=@@PODMAN@@ system prune --external`
  - `RequiresMountsFor=%t/containers`
  - `Requires=boot-complete.target`, `After=local-fs.target boot-complete.target`
- **Dependencies/order:** Waits for local filesystems and boot completion target; requires runtime containers path mount.
- **Integration role:** Housekeeping unit to prevent accumulation of leftover files when DB/config in tmpfs but other artifacts persist.
- **Risks:** Prune scope may delete artifacts operators expected to keep; dependence on `boot-complete.target` availability can vary by distro policy.
- **Study notes:** Confirm exact `--external` pruning scope in `podman-system-prune(1)` before enabling broadly.

---

### `sources/virtualization-containers/podman/contrib/systemd/system/podman-docker.conf`
- **Purpose:** Tmpfiles rule to provide Docker socket compatibility by linking Docker sock path to Podman socket.
- **Important symbols/config:**
  - `L+ %t/docker.sock ... %t/podman/podman.sock`
  - `L+` forces creation/replacement of symlink.
- **Dependencies/order:** Relies on `%t` runtime dir and the target Podman socket path existing/being served.
- **Integration role:** Enables Docker-client tooling to talk to Podman via expected socket location.
- **Risks:** Socket path aliasing can confuse troubleshooting (client appears to hit Docker but actually Podman); permission model follows target socket.
- **Study notes:** Check interaction with rootless/rootful runtime dirs and any preexisting `/run/docker.sock` management.

---

### `sources/virtualization-containers/podman/contrib/systemd/system/podman-kube@.service.in`
- **Purpose:** Templated unit to run Kubernetes YAML workloads via `podman kube play`.
- **Important symbols/config:**
  - Template instance `%I` passed to start/stop commands.
  - `ExecStart=@@PODMAN@@ kube play --replace --service-container=true %I`
  - `ExecStop=@@PODMAN@@ kube down %I`
  - `Environment=PODMAN_SYSTEMD_UNIT=%n`
  - `Type=notify`, `NotifyAccess=all`
- **Dependencies/order:** Requires network-online and `%t/containers` mounts before start.
- **Integration role:** Bridges systemd lifecycle management with Podman’s kube-play flow for declarative multi-container stacks.
- **Risks:** `--replace` can recreate running workload on restart; shutdown timeout fixed at `70s` may be insufficient for some pods.
- **Study notes:** Review how `%I` should be escaped/path-encoded in instance names and how readiness notification is emitted.

---

### `sources/virtualization-containers/podman/contrib/systemd/system/podman-restart.service.in`
- **Purpose:** Boot/shutdown orchestration for containers marked to start on boot (restart policy based).
- **Important symbols/config:**
  - `ExecStart=@@PODMAN@@ $LOGGING start --all --filter should-start-on-boot=true`
  - `ExecStop=@@PODMAN@@  $LOGGING stop --service --all`
  - `RemainAfterExit=true`, `Type=oneshot`
  - `StartLimitIntervalSec=0` (disable rate-limit window)
- **Dependencies/order:** Ordered after network-online.
- **Integration role:** Central restart-policy reconciler for host boot and service stop events.
- **Risks:** `stop --all` on unit stop can impact containers not intended to be tied to this unit; startup order between dependent containers may still be non-deterministic.
- **Study notes:** Verify behavior with mixed restart policies and systemd enablement state of individual generated container units.

---

### `sources/virtualization-containers/podman/contrib/systemd/system/podman.service.in`
- **Purpose:** Podman API daemon service unit (`podman system service`), usually socket-activated.
- **Important symbols/config:**
  - `Requires=podman.socket`, `After=podman.socket`
  - `Delegate=true` (cgroup delegation)
  - `Type=exec`, `KillMode=process`
  - `ExecStart=@@PODMAN@@ $LOGGING system service`
- **Dependencies/order:** Hard dependency on `podman.socket`; starts after socket is available.
- **Integration role:** Exposes Podman REST API endpoint for clients/automation, with systemd supervision.
- **Risks:** API exposure security depends on socket permissions and user context; `KillMode=process` may leave child processes if not managed by Podman itself.
- **Study notes:** Map this with socket activation flow and rootless vs rootful deployment model.

---

### `sources/virtualization-containers/podman/contrib/systemd/system/podman.socket`
- **Purpose:** Defines listening UNIX socket for Podman API service.
- **Important symbols/config:**
  - `ListenStream=%t/podman/podman.sock`
  - `SocketMode=0660`
  - `WantedBy=sockets.target`
- **Dependencies/order:** Activated under `sockets.target`; typically triggers `podman.service` on demand.
- **Integration role:** Entry point for local API consumers; foundation for socket-activated service startup.
- **Risks:** Group/ownership controls (not shown here) are critical; overly broad access to socket grants significant container control.
- **Study notes:** Check effective socket owner/group at runtime and compatibility with `podman-docker.conf` symlink behavior.

