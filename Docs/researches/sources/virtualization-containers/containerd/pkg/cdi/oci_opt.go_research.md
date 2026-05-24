# Research: sources/virtualization-containers/containerd/pkg/cdi/oci_opt.go

Source group: `group-028510-2d8baa45e262`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/pkg/cdi/oci_opt.go`

### Purpose
Adds a containerd OCI spec option (`oci.SpecOpts`) that injects requested CDI devices into a container’s OCI runtime spec before container creation/start.

### Important symbols and behavior
- `WithCDIDevices(devices ...string) oci.SpecOpts`
  - Returns a closure matching containerd’s spec mutation hook signature.
  - No-op if `devices` is empty.
  - Calls `cdi.Refresh()` before injection.
    - Refresh errors are logged as warnings, not returned.
  - Calls `cdi.InjectDevices(s, devices...)`.
    - Injection failure is fatal and returned as wrapped error: `"CDI device injection failed: %w"`.
- Logging path:
  - `log.G(ctx).Warnf(...)` for refresh failures.
- Critical comment:
  - CDI injection may mutate env vars, hooks, mounts in `oci.Spec`; later stack layers must not reset those fields.

### Dependencies
- External CDI library: `tags.cncf.io/container-device-interface/pkg/cdi`
  - Uses global registry refresh + device injection APIs.
- containerd internals:
  - `core/containers` (`*containers.Container` in callback signature).
  - `pkg/oci` (`SpecOpts`, `Spec`, `Client`).
- Standard library:
  - `context`, `fmt`.

### Integration role
This is an adapter between containerd’s OCI spec-option pipeline and CNCF CDI device semantics. It enables CDI-based device requests to be expressed as a standard `SpecOpts` layer in container setup flows.

### Risks / edge cases
- Non-fatal `Refresh()` failure can mask registry health issues until `InjectDevices` or runtime behavior exposes them.
- Uses global CDI registry state; potential sensitivity to concurrent or rapidly changing CDI spec files.
- Ordering-sensitive: if later spec options overwrite env/hooks/mounts, CDI effects can be lost.
- Injection errors stop container spec generation for this option path.

### Study notes
- Verify call ordering of `WithCDIDevices` relative to other `SpecOpts` in higher-level containerd code.
- Trace CDI registry lifecycle to understand when refresh is expected and how often it is invoked.
- Review `cdi.InjectDevices` return value usage: first return is ignored here, indicating side-effect-only integration on `*oci.Spec`.

