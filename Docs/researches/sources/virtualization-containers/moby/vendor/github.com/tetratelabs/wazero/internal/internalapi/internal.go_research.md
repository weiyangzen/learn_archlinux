# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/internalapi/internal.go

Source group: `group-034011-f3dc6527327d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/internalapi/internal.go`

### Purpose
Defines a minimal internal marker API used to restrict certain types/functions to wazero-internal usage patterns.

### Important symbols / configuration
- `type WazeroOnly interface { wazeroOnly() }`
  - Marker interface requiring an unexported method.
  - Because the method is unexported (`wazeroOnly`), only code in this package path context can intentionally satisfy it.
- `type WazeroOnlyType struct{}`
  - Zero-size marker struct.
- `func (WazeroOnlyType) wazeroOnly() {}`
  - No-op method implementing `WazeroOnly`.

No runtime config, constants, or state.

### Dependencies
- No imports.
- Pure Go type-level pattern; compile-time gating mechanism.

### Integration role
- Acts as an internal capability token in function signatures or embedded fields elsewhere in wazero internals.
- In vendored `moby` context, this helps preserve upstream encapsulation contracts and prevent accidental external API use.

### Risks
- Very low runtime risk (no logic).
- Main risk is architectural misuse:
  - If this marker stops being threaded through internal-only APIs, encapsulation boundaries can weaken.
  - Refactors that export/relocate symbols could unintentionally broaden access.

### Study notes
- This is a common Go “sealed interface” style using unexported methods.
- Search follow-up targets:
  - Usages of `WazeroOnly` and `WazeroOnlyType` in the vendored wazero tree.
  - Function signatures that require this token to understand internal boundary design.

