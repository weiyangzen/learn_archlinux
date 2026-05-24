# Research: sources/virtualization-containers/moby/daemon/internal/libcontainerd/shimopts/convert.go

Source group: `group-032467-d35bf241e0bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/internal/libcontainerd/shimopts/convert.go`

### Purpose
`Generate(runtimeType string, opts map[string]any) (any, error)` converts generic daemon-provided shim options into a concrete runtime options struct that containerd can serialize (via `typeurl.Any`), based on runtime type.

### Important Symbols / Configuration
- `Generate(...)`: only exported function in this file.
- Runtime-type switch:
  - `plugins.RuntimeRuncV2` → `*runcoptions.Options`
  - `"io.containerd.runhcs.v1"` → `*runhcsoptions.Options`
  - default → `*runtimeoptions.Options`
- Conversion mechanism:
  - `toml.Marshal(opts)` then `toml.Unmarshal(..., out)` to map dynamic input into typed struct fields.

### Dependencies
- `github.com/containerd/containerd/v2/plugins` for runtime constant(s).
- containerd API option types:
  - `runc/options`
  - `runtimeoptions/v1`
- Windows shim options:
  - `github.com/Microsoft/hcsshim/.../options`
- `github.com/pelletier/go-toml/v2` for map→struct conversion bridge.

### Integration Role
This is an adapter layer between Docker/Moby daemon config structures (`map[string]any`) and containerd’s stricter typed runtime option payloads. It centralizes runtime-specific option materialization before values are passed into containerd APIs.

### Risks / Edge Cases
- Weak typing at API boundary (`map[string]any` input, `any` output) defers many errors to runtime.
- Runtime selection relies partly on a string literal (`"io.containerd.runhcs.v1"`), which can drift if upstream identifiers change.
- TOML round-trip adds overhead and potential subtle coercion differences versus direct decoding.
- Unknown/misspelled keys may be silently ignored depending on unmarshal behavior, causing config to be accepted but ineffective.
- Default branch may mask unsupported runtime types by producing generic `runtimeoptions.Options` instead of hard-failing.

### Study Notes
- Verify caller expectations for unsupported `runtimeType` (fallback vs explicit error policy).
- Check whether consumers validate resulting struct contents after `Generate`.
- Compare behavior with CRI/containerd shim option handling to confirm compatibility intent (comment indicates parity goal).
- If debugging option issues, inspect serialized TOML output from `opts` to catch key/type mismatches quickly.

