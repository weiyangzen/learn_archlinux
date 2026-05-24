# Research: sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/api/features.go

Source group: `group-028985-24cfe01f87db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/api/features.go`

- **Purpose**: Defines `CoreFeatures` bitflags for WebAssembly core/proposal support in wazero API, including baseline sets (`CoreFeaturesV1`, `CoreFeaturesV2`) and helper methods for toggling, checking, requiring, and stringifying feature sets.
- **Important symbols/configuration**:
  - `type CoreFeatures uint64`: canonical feature mask.
  - Version bundles: `CoreFeaturesV1` (mutable globals only) and `CoreFeaturesV2` (adds bulk-memory, multivalue, nontrapping float-to-int, reference types, sign-extension, SIMD).
  - Per-feature constants: `CoreFeatureBulkMemoryOperations`, `CoreFeatureMultiValue`, `CoreFeatureMutableGlobal`, `CoreFeatureNonTrappingFloatToIntConversion`, `CoreFeatureReferenceTypes`, `CoreFeatureSignExtensionOps`, `CoreFeatureSIMD`.
  - Methods: `SetEnabled`, `IsEnabled`, `RequireEnabled`, `String`, plus internal name mapping via `featureName`.
- **Dependencies**: Only Go stdlib (`fmt`, `strings`); semantically tied to wasm proposal naming and to other wazero code that interprets enabled feature bits.
- **Integration role**: Acts as shared policy/config surface for parser/compiler/runtime gating of wasm instructions/types; feature names are normalized for diagnostics/user-visible messages.
- **Risks**:
  - Mutual dependency of `bulk-memory-operations` and `reference-types` is documented but not enforced by `SetEnabled`; callers can create invalid combinations unless validated elsewhere.
  - `String()` only prints known bits; unknown/future bits silently omitted, which can hide configuration drift.
  - Comment warns to update `experimental/features.go`; divergence risk if maintainers forget.
- **Study notes**:
  - `RequireEnabled` checks “any bit in mask” (`f&feature == 0`), so grouped checks behave as “at least one enabled,” not “all enabled.”
  - Feature names intentionally match proposal identifiers, useful when correlating with spec docs and parser errors.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/api/wasm.go`

- **Purpose**: Primary public API contract for wazero module/function/memory/global interaction, wasm type constants, host function interfaces, and scalar encode/decode helpers.
- **Important symbols/configuration**:
  - Type tags/constants: `ExternType*`, `ExternTypeName`, `ValueType*`, `ValueTypeName`.
  - Runtime object interfaces: `Module`, `Function`, `Memory`, `Global`, `MutableGlobal`, plus metadata interfaces `ExportDefinition`, `FunctionDefinition`, `MemoryDefinition`, `CustomSection`.
  - Host callback abstractions: `GoModuleFunction`/`GoModuleFunc` and `GoFunction`/`GoFunc`.
  - Numeric marshaling helpers: `Encode/DecodeI32/U32/F32/F64/Externref` (and `EncodeI64` only; no `DecodeI64` in this file).
  - Access restriction marker `internalapi.WazeroOnly` embedded in many interfaces to prevent third-party impls.
- **Dependencies**: `context`, `fmt`, `math`, and internal package `github.com/tetratelabs/wazero/internal/internalapi`; heavily spec-aligned via comments/contracts.
- **Integration role**:
  - Serves as stable boundary between embedders and internal engine implementations.
  - Defines invocation semantics (`Call`, `CallWithStack`), lifecycle semantics (`CloseWithExitCode`, `IsClosed`), and shared memory access model (read/write + growth behavior).
  - Enables host function registration/invocation patterns used across runtime, WASI bindings, and containerd-vendored integrations.
- **Risks**:
  - `Function.Call` is explicitly not goroutine-safe; misuse can cause races/corruption.
  - `Memory.Read` returns write-through slices that can detach after growth; stale slice use is a correctness hazard.
  - `Memory.Size()` overflow caveat at max pages can mislead code relying on byte size.
  - `externref` uses raw pointer-sized values (`uintptr`/`uint64`), raising portability/lifetime/safety concerns if user code mishandles ownership.
  - Module can close asynchronously (`_start`, `proc_exit`, context-done setting); callers must handle transient closure and `sys.ExitError` paths.
- **Study notes**:
  - API design favors performance-paths (`CallWithStack`, raw uint64 stack ABI) with explicit ergonomics/safety tradeoffs.
  - Many comments encode behavioral contracts not visible in types; these comments are effectively part of the API and should be treated as normative in integration code.


