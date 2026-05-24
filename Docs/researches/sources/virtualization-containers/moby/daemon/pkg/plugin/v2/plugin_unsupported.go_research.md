# Research: sources/virtualization-containers/moby/daemon/pkg/plugin/v2/plugin_unsupported.go

Source group: `group-032633-8c614094a83f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/pkg/plugin/v2/plugin.go`

- Purpose: Core in-memory model for a V2 Docker plugin plus lifecycle/state helpers (identity, capability filtering, runtime dialing info, mutable settings, refcounting).
- Important symbols/config:
  - `type Plugin`: wraps `plugin.Plugin` (`PluginObj`) with lock-protected runtime state (`pClient`, `refCount`, `timeout`, `addr`, `modifyRuntimeSpec`).
  - `ScopedPath()`: remaps paths under `Config.PropagatedMount` to host-side `.../propagated-mount`.
  - `FilterByCap()`: validates `docker` interface capability.
  - `InitEmptySettings()`: copies config defaults into mutable `Settings` (mounts/devices/env/args).
  - `Set(args []string)`: applies user `name[.field]=value` overrides after settable checks.
  - `Acquire()/Release()`: refcount changes via `plugingetter` constants.
  - `Protocol()`: plugin protocol fallback to `plugins.ProtocolSchemeHTTPV1`.
- Dependencies:
  - Moby plugin API types (`api/types/plugin`), plugin client/getter packages, OCI spec types, OCI digest.
  - Internal parser/validator helpers from `settable.go`.
- Integration role:
  - Acts as the daemon’s mutable plugin runtime object used by plugin manager/getter logic and OCI spec assembly path (`InitSpec` in platform file).
- Risks:
  - `Set()` updates mount/device via pointer fields from config structs; shallow-copy semantics can make config/settings coupling non-obvious.
  - `strings.Split(s.value, " ")` for args ignores shell quoting/escaping.
  - `Client()/SetPClient()` are deprecated but still exposed, so mixed old/new dialing patterns can coexist.
- Study notes:
  - Locking is mostly consistent; read/write access to runtime fields is guarded.
  - Capability matching requires `Prefix == "docker"` and exact capability string (after lowercasing requested capability).

---

## FILE: `sources/virtualization-containers/moby/daemon/pkg/plugin/v2/plugin_linux.go`

- Purpose: Linux-specific construction of OCI runtime spec for plugin execution.
- Important symbols/config:
  - `InitSpec(execRoot string)`: builds spec from plugin config/settings.
  - Sets rootfs, runtime mount (`/run/docker/plugins`), optional propagated mount, network/IPC/PID namespace behavior, device/cgroup permissions, process env/args/cwd, and Linux capabilities.
  - Applies optional `modifyRuntimeSpec` hook.
  - Rootless path: augments bind mount options with `mountopts.UnprivilegedMountFlags(...)`.
- Dependencies:
  - `oci.DefaultSpec`, `oci.RemoveNamespace`, `oci.DevicesFromPath`, `oci.DefaultPathEnv`.
  - Rootless helpers: `userns.RunningInUserNS`, `mountopts.UnprivilegedMountFlags`.
  - `sliceutil.Dedup` for mount option normalization.
- Integration role:
  - Main bridge from plugin metadata (`PluginObj.Config` + `PluginObj.Settings`) to actual container runtime spec consumed by OCI runtime.
- Risks:
  - Mount-source nil checks fail fast; malformed plugin configs abort startup.
  - Removing `/dev/*` mounts while iterating and mutating `s.Mounts` can skip adjacent entries.
  - Host namespace options (`host` network, `PidHost`, `IpcHost`) increase isolation risk by design.
  - Rootless bind handling depends on source path existence and mount flag query correctness.
- Study notes:
  - The method merges static config and user-overridden settings.
  - `execRoot` is plugin-ID scoped and created with `0700`.

---

## FILE: `sources/virtualization-containers/moby/daemon/pkg/plugin/v2/plugin_unsupported.go`

- Purpose: Non-Linux fallback.
- Important symbols/config:
  - `InitSpec(...)` always returns `"not supported"`.
- Dependencies:
  - Only `specs-go` type and standard `errors`.
- Integration role:
  - Build-tag guard (`!linux`) to keep API shape consistent while disabling runtime-spec generation on unsupported platforms.
- Risks:
  - Any caller not handling this error path will fail on non-Linux.
- Study notes:
  - Clear compile-time platform split with `plugin_linux.go`.

---

## FILE: `sources/virtualization-containers/moby/daemon/pkg/plugin/v2/settable.go`

- Purpose: Parser/validator for plugin `Set` arguments and env update helper.
- Important symbols/config:
  - `settable{name, field, value}`.
  - Allowed fields: env/args=`value`, devices=`path`, mounts=`source`.
  - Errors: `errInvalidFormat`, `errMultipleFields`.
  - `newSettable(arg)`: parses `<name>[.<field>][=<value>]`.
  - `isSettable(...)`: validates field against globally allowed fields and per-item settable list; auto-selects sole field when omitted.
  - `updateSettingsEnv(...)`: upsert `KEY=VALUE`.
- Dependencies:
  - stdlib only (`strings`, `slices`, `errors`, `fmt`).
- Integration role:
  - Central validation logic used by `Plugin.Set(...)`; constrains mutable surface of plugin settings.
- Risks:
  - Parsing is intentionally simple; no escaping/quoting semantics.
  - Field inference fails when multiple fields are settable and user omits field (explicit error).
- Study notes:
  - Validation is two-layered: daemon-allowed field + plugin-declared settable field.

---

## FILE: `sources/virtualization-containers/moby/daemon/pkg/plugin/v2/settable_test.go`

- Purpose: Unit coverage for parsing, settable validation, and env update behavior.
- Important symbols/config:
  - `TestNewSettable`: format parsing and invalid-prefix `=` cases.
  - `TestIsSettable`: permission matrix incl. implicit single-field selection and multi-field ambiguity error.
  - `TestUpdateSettingsEnv`: replace/append env behavior preserving order.
- Dependencies:
  - stdlib testing utilities (`testing`, `errors`, `reflect`).
- Integration role:
  - Guards critical input-validation behavior used by plugin setting mutation path.
- Risks:
  - Tests are table-driven but narrowly scoped to current grammar; no fuzz/property tests for parser edge cases.
- Study notes:
  - Good baseline regression protection for argument contract accepted by `Plugin.Set()`.

