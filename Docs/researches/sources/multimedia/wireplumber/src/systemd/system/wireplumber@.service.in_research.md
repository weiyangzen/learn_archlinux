# Research: sources/multimedia/wireplumber/src/systemd/system/wireplumber@.service.in

Source group: `group-026385-b3833047629a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/wireplumber/src/systemd/system/meson.build`

**Purpose**
- Generates and installs system-level systemd unit files from templates for WirePlumber.

**Important symbols / configuration**
- `configure_file(...)` is used twice:
  - `wireplumber.service.in` → `wireplumber.service`
  - `wireplumber@.service.in` → `wireplumber@.service`
- `configuration : systemd_config` supplies token substitutions (notably `@WP_BINARY@` in templates).
- `install_dir : systemd_system_unit_dir` places output in the system unit directory.

**Dependencies**
- Meson build system.
- A populated `systemd_config` map and valid `systemd_system_unit_dir`.
- Template files in the same directory.

**Integration role**
- Build-time bridge from source templates to deployable systemd units.
- Ensures runtime service files reference build-resolved paths/options.

**Risks**
- Missing/incorrect keys in `systemd_config` can yield broken `ExecStart`.
- Wrong `install_dir` can make units undiscoverable by systemd.

**Study notes**
- Track where `systemd_config` and `WP_BINARY` are defined upstream in Meson.
- Verify packaging/install stage includes both generated units.

---

## `sources/multimedia/wireplumber/src/systemd/system/wireplumber.service.in`

**Purpose**
- Defines the default system-wide WirePlumber service managed by systemd.

**Important symbols / configuration**
- Unit coupling:
  - `After=pipewire.service`
  - `BindsTo=pipewire.service`
  - `Conflicts=pipewire-media-session.service`
- Security hardening:
  - `LockPersonality=yes`
  - `MemoryDenyWriteExecute=yes`
  - `NoNewPrivileges=yes`
  - `SystemCallArchitectures=native`
  - `SystemCallFilter=@system-service mincore`
- Runtime:
  - `ExecStart=@WP_BINARY@ -p main-systemwide`
  - `AmbientCapabilities=CAP_SYS_NICE`
  - `User=pipewire`
  - `Environment=PIPEWIRE_RUNTIME_DIR=%t/pipewire`
  - `Environment=GIO_USE_VFS=local`
  - `Restart=on-failure`
- Install metadata:
  - `WantedBy=pipewire.service`
  - `Alias=pipewire-session-manager.service`

**Dependencies**
- `pipewire.service` lifecycle.
- A `pipewire` system user.
- Substituted `@WP_BINARY@` path from build config.

**Integration role**
- Acts as the session/policy manager for PipeWire in system-wide mode.
- Alias supports compatibility naming for session manager role.

**Risks**
- Hardening syscall filter may block required syscalls on some environments.
- `WantedBy=pipewire.service` is unusual vs target-based install; enablement behavior should be validated.
- If `pipewire` user/runtime dir setup is missing, startup will fail.

**Study notes**
- Compare with distro packaging defaults for enablement semantics.
- Check how `main-systemwide` profile is defined in WirePlumber config.

---

## `sources/multimedia/wireplumber/src/systemd/system/wireplumber@.service.in`

**Purpose**
- Template unit for split-mode WirePlumber: multiple instances with different profiles/modules.

**Important symbols / configuration**
- `%i` instance parameter is injected into:
  - `Description=... (%i)`
  - `ExecStart=@WP_BINARY@ -p %i`
- Shares most service/security settings with non-template unit:
  - same PipeWire binding/conflict behavior
  - same hardening directives
  - `User=pipewire`, same env vars, `Restart=on-failure`
- Install:
  - `WantedBy=pipewire.service`

**Dependencies**
- Same core dependencies as `wireplumber.service`.
- Requires valid profile names passed via unit instance (e.g., `wireplumber@main.service`).

**Integration role**
- Enables decomposition of session-management responsibilities into isolated WirePlumber processes by profile.
- Useful for modular policy/control-plane separation.

**Risks**
- Invalid `%i` profile leads to runtime failure.
- Multiple instances can introduce overlap/conflict if profiles are not designed to be disjoint.
- Same enablement caveat (`WantedBy=pipewire.service`) applies.

**Study notes**
- Identify profile definitions and module sets corresponding to expected instance names.
- Review operational guidance for running template and non-template units concurrently.

