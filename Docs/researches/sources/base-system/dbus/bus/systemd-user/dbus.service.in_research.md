# Research: sources/base-system/dbus/bus/systemd-user/dbus.service.in

Source group: `group-001413-68cbad800e7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/dbus/bus/systemd-user/dbus.service.in`

**Purpose**
- Defines the systemd *user* service unit for the D-Bus session bus daemon.
- Runs `dbus-daemon` in session mode with systemd activation/notification semantics.

**Important symbols/configuration**
- `Type=notify`, `NotifyAccess=main`: expects readiness notification from main process.
- `Requires=dbus.socket`: hard dependency on the socket unit.
- `ExecStart=@EXPANDED_BINDIR@/dbus-daemon --session --address=systemd: --nofork --nopidfile --systemd-activation --syslog-only`
  - `@EXPANDED_BINDIR@` is Meson-substituted at configure time.
  - `--address=systemd:` and `--systemd-activation` tie bus startup/activation to systemd.
  - `--nofork --nopidfile` aligns with service supervision.
- `ExecReload=...dbus-send ... org.freedesktop.DBus.ReloadConfig`: in-place config reload trigger.
- `Slice=session.slice`: places service in user session cgroup slice.

**Dependencies**
- Runtime: `dbus-daemon`, `dbus-send`, user systemd instance.
- Unit-level: `dbus.socket`.
- Build-time substitution from Meson (`data_config` placeholders).

**Integration role**
- Service half of socket-activated user bus (`dbus.socket` provides endpoint, service handles daemon process).
- Exposes a canonical user message bus used by session components.

**Risks / sharp edges**
- If `dbus-send` path or daemon path substitution is wrong, reload/start fails.
- `Requires` without explicit `After` may rely on systemd defaults/socket activation behavior.
- `--syslog-only` limits logging destination assumptions.

**Study notes**
- Compare with generated installed unit to confirm placeholder expansion.
- Check how `data_config` defines `EXPANDED_BINDIR` in parent Meson files.
- Validate whether user bus lifecycle is purely socket-activated or also explicitly wanted by targets.

---

## FILE: `sources/base-system/dbus/bus/systemd-user/dbus.socket.in`

**Purpose**
- Defines the systemd *user* socket unit that owns the user bus Unix socket endpoint.

**Important symbols/configuration**
- `ListenStream=%t/bus`: creates/listens on runtime-dir socket (`%t` -> user runtime dir).
- `ExecStartPost=-@SYSTEMCTL@ --user set-environment DBUS_SESSION_BUS_ADDRESS=unix:path=%t/bus`
  - Sets user manager environment variable for clients/services.
  - Leading `-` makes post-start failure non-fatal.
  - `@SYSTEMCTL@` is configure-time substituted path/tool name.

**Dependencies**
- Runtime: `systemctl --user` availability in user manager context.
- Implicit coupling to matching service unit consuming this socket.

**Integration role**
- Entry point for socket activation of `dbus.service`.
- Publishes `DBUS_SESSION_BUS_ADDRESS` into user systemd environment for spawned user units.

**Risks / sharp edges**
- Non-fatal `ExecStartPost` can mask environment propagation failures.
- Environment set in systemd user manager scope may not affect already-running external shells/processes.
- If `%t` runtime dir/socket path differs from client expectations, connectivity issues follow.

**Study notes**
- Verify when/where this environment variable is consumed in this repo (search for `DBUS_SESSION_BUS_ADDRESS`).
- Check ordering/activation links between `dbus.socket` and `dbus.service` in higher-level targets.

---

## FILE: `sources/base-system/dbus/bus/systemd-user/meson.build`

**Purpose**
- Build/install glue for user systemd unit templates in this directory.

**Important symbols/configuration**
- Two `configure_file(...)` invocations:
  - `dbus.service.in` -> `dbus.service`
  - `dbus.socket.in` -> `dbus.socket`
- `configuration: data_config`: source of placeholder substitutions (`@...@` tokens).
- `install_dir: systemd_user_unitdir`: installs generated units into user-unit directory.

**Dependencies**
- Meson build system.
- Upstream variables from parent scope: `data_config`, `systemd_user_unitdir`.

**Integration role**
- Converts template units into concrete deployable unit files and installs them, enabling packaging/integration with user systemd.

**Risks / sharp edges**
- Missing/incorrect `data_config` entries break token substitution.
- Wrong `systemd_user_unitdir` leads to units not being discovered by user systemd.

**Study notes**
- Inspect parent `meson.build` for definitions of `data_config` and `systemd_user_unitdir`.
- Confirm install artifacts in build logs/package manifests to ensure both units are shipped.

