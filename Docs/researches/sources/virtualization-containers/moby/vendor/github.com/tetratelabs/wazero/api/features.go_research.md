# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/api/features.go

Source group: `group-033990-e69f158b2c31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/api/features.go`

### Purpose
Defines `api.CoreFeatures`, a bitflag model for WebAssembly core feature gates in wazero, including spec-level presets (`CoreFeaturesV1`, `CoreFeaturesV2`) and helper methods to enable/check/format feature sets.

### Important symbols / configuration
- `type CoreFeatures uint64`: central feature bitmap.
- Presets:
  - `CoreFeaturesV1 = CoreFeatureMutableGlobal`
  - `CoreFeaturesV2 = V1 + bulk-memory + multi-value + nontrapping-f2i + reference-types + sign-extension + simd`
- Individual flags:
  - `CoreFeatureBulkMemoryOperations`
  - `CoreFeatureMultiValue`
  - `CoreFeatureMutableGlobal`
  - `CoreFeatureNonTrappingFloatToIntConversion`
  - `CoreFeatureReferenceTypes`
  - `CoreFeatureSignExtensionOps`
  - `CoreFeatureSIMD`
- Helpers:
  - `SetEnabled(feature, val)`
  - `IsEnabled(feature)`
  - `RequireEnabled(feature)` (returns error if disabled)
  - `String()` (joins enabled known feature names with `|`)
  - `featureName()` maps single-bit flags to proposal-style names.

### Dependencies
- Standard library only: `fmt`, `strings`.

### Integration role
- API-level capability contract used by parser/compiler/runtime paths to decide whether instructions/types are legal.
- `String()`/`RequireEnabled()` support diagnostics and user-facing configuration errors.
- Comments explicitly encode proposal coupling: bulk-memory and reference-types should be enabled together.

### Risks / edge cases
- `IsEnabled`/`RequireEnabled` use `f&feature != 0` / `== 0`; for grouped masks this means “any-bit present” semantics, not “all required bits present.”
- Mutual dependency between `BulkMemoryOperations` and `ReferenceTypes` is documented, not enforced in `SetEnabled`.
- `String()` only prints known single-bit features; unknown/custom bits are silently omitted.
- Maintenance note (`Update experimental/features.go`) indicates cross-file sync risk when adding flags.

### Study notes
- Understand proposal-to-flag mapping and why `V1/V2` are policy presets, not parser hardcoding.
- Check callers to see whether grouped feature checks rely on any-bit vs all-bit semantics.
- Trace where `RequireEnabled` errors are surfaced to users for feature-mismatch debugging.

---

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/api/wasm.go`

### Purpose
Defines the core public wazero API surface for Wasm interop: external/value type constants, module/function/memory/global interfaces, host-function contracts, and scalar encode/decode utilities.

### Important symbols / configuration
- Type/classification constants:
  - `ExternType` + values (`Func/Table/Memory/Global`) and `ExternTypeName`.
  - `ValueType` + values (`I32/I64/F32/F64/Externref`) and `ValueTypeName`.
- Runtime object interfaces:
  - `Module`, `Function`, `Memory`, `Global`, `MutableGlobal`, `CustomSection`, `Closer`.
  - Definition metadata interfaces: `ExportDefinition`, `FunctionDefinition`, `MemoryDefinition`.
- Host function APIs:
  - `GoModuleFunction` / `GoModuleFunc` (has calling module access)
  - `GoFunction` / `GoFunc` (no module parameter)
- Encoding helpers:
  - `Encode/Decode{Externref,I32,U32,F32,F64}` and `EncodeI64`.
- Behavioral contracts documented in comments:
  - `Function.Call` is not goroutine-safe.
  - `Memory.Read` returns write-through shared slices that can detach after grow/capacity changes.
  - `Module` closure semantics and `WithCloseOnContextDone` interaction.

### Dependencies
- Standard library: `context`, `fmt`, `math`.
- Internal package: `github.com/tetratelabs/wazero/internal/internalapi` via embedded `internalapi.WazeroOnly` marker to prevent third-party implementations.

### Integration role
- This file is the primary ABI between embedder Go code and wazero runtime internals.
- Higher layers (module builders, runtime config, host bindings, WASI glue) depend on these interfaces for invocation, memory access, and export discovery.
- Encoding helpers standardize uint64 stack/register representation used by host/guest calls.

### Risks / edge cases
- Concurrency hazard: calling the same `Function` concurrently is explicitly unsafe.
- Memory view invalidation: cached slices from `Memory.Read` can become stale/disconnected after `memory.grow` or host-side reallocation.
- `Memory.Size()` overflow caveat at max pages (returns zero); callers must use `Grow(0)` workaround.
- `externref` is modeled as raw pointer-sized value (`uintptr`/`uint64` conversion); misuse can create unsafe lifetime/portability assumptions.
- API docs note host exported functions are not meant for direct `ExportedFunction` use; misuse may violate expected “importing module” semantics.

### Study notes
- Map how `internalapi.WazeroOnly` is enforced in concrete impls to keep API implementation-internal.
- Review call paths for `WithCloseOnContextDone` to understand termination/error behavior (`sys.ExitError` mentions).
- For performance-sensitive host code, compare `Call` vs `CallWithStack` and stack sizing discipline.
- Validate value-type feature gating (`externref` note references bulk-memory feature toggle) in parser/config paths.

