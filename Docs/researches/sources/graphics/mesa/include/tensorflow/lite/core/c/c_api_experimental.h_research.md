# Research: sources/graphics/mesa/include/tensorflow/lite/core/c/c_api_experimental.h

Source group: `group-020667-9ff22f3cb79d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/include/tensorflow/lite/core/c/builtin_op_data.h`

**Purpose**  
Defines C structs/enums for built-in TFLite operator parameter payloads (`builtin_data`), with explicit ABI/backward-compat constraints.

**Important symbols/configuration**  
- `TFLITE_RESHAPE_PARAMS_MAX_DIMENSION_COUNT` and fixed-size arrays (no dynamic members in params structs).  
- Core enums: `TfLitePadding`, `TfLiteFusedActivation`, `TfLiteLSTMKernelType`, etc.  
- Many op-specific params: `TfLiteConvParams`, `TfLiteDepthwiseConvParams`, `TfLiteLSTMParams`, `TfLiteResizeBilinearParams`, `TfLiteGatherParams`, etc.  
- Compatibility rule: “add new struct members only at end”.

**Dependencies**  
- `stdint.h`, `tensorflow/lite/core/c/common.h` (for `TfLiteType`, `bool`, shared types).

**Integration role**  
- Consumed by kernel implementations and interpreter node setup (`TfLiteNode::builtin_data`) to pass parsed FlatBuffer op options into runtime ops/delegates.

**Risks**  
- ABI break risk if struct field order changes.  
- Fixed-size fields (`reshape`, `squeeze`) can constrain unusual models.  
- Some fields are legacy/delegate-specific (`depth_multiplier`, old reshape fields), so misuse can cause behavior drift across runtimes/delegates.

**Study notes**  
- Treat these structs as schema mirrors for runtime, not general-purpose APIs.  
- Version comments in structs are key for understanding model/op version compatibility behavior.

---

## FILE: `sources/graphics/mesa/include/tensorflow/lite/core/c/c_api.h`

**Purpose**  
Primary stable C inference API for TFLite runtime: model loading, interpreter/options lifecycle, tensor I/O, invoke, custom op registration (external form), cancellation.

**Important symbols/configuration**  
- Opaque handles: `TfLiteModel`, `TfLiteInterpreterOptions`, `TfLiteInterpreter`, `TfLiteTensor`.  
- Lifecycle APIs: `TfLiteModelCreate*`, `TfLiteInterpreterCreate/Delete`, `AllocateTensors`, `Invoke`.  
- Tensor access/copy APIs: `TfLiteTensorCopyFromBuffer`, `TfLiteTensorCopyToBuffer`, metadata accessors.  
- Options knobs: threads, delegates, error reporter, cancellation enablement.  
- Experimental external registration path: `TfLiteRegistrationExternal*` setters (`SetInit/Prepare/Invoke/...`).

**Dependencies**  
- `tensorflow/lite/builtin_ops.h`  
- `tensorflow/lite/core/async/c/types.h`  
- `tensorflow/lite/core/c/c_api_types.h`

**Integration role**  
- ABI boundary for language bindings/shared libraries.  
- Connects model FlatBuffer + runtime + delegate/custom-op ecosystem without exposing C++ internals.

**Risks**  
- Lifetime hazards: model buffer/file must outlive interpreter use; delegate/registration ownership stays with caller in many APIs.  
- Pointer invalidation after resize/reallocation or graph mutation.  
- Experimental APIs may change and are less stability-safe.

**Study notes**  
- Follow strict call sequence: create -> allocate -> copy input -> invoke -> copy output.  
- Distinguish input/output index arrays vs global tensor indices (`GetTensor` semantics).

---

## FILE: `sources/graphics/mesa/include/tensorflow/lite/core/c/c_api_experimental.h`

**Purpose**  
Experimental extensions to base C API: selective op resolver wiring, delegate fallback toggles, signature runner interface, telemetry hook, extra interpreter controls.

**Important symbols/configuration**  
- Op registration/resolver APIs: `AddBuiltinOp`, `AddCustomOp`, `SetOpResolverExternal` (+ deprecated V1/V2 resolver forms).  
- Delegate behavior toggles: `SetUseNNAPI`, `SetEnableDelegateFallback`, `ModifyGraphWithDelegate`.  
- Signature APIs via `TfLiteSignatureRunner` (`GetSignatureRunner`, named input/output APIs, invoke/cancel).  
- `TfLiteInterpreterCreateWithSelectedOps`, `ResetVariableTensors`, telemetry profiler setter.

**Dependencies**  
- Depends on `c_api.h`, `common.h`, `builtin_ops.h`.

**Integration role**  
- Advanced/embedding use cases: constrained op sets, signature-based serving, delegate experimentation, runtime instrumentation.

**Risks**  
- Marked experimental broadly; API/behavior churn likely.  
- Mixing signature APIs and interpreter tensor APIs can cause hard-to-debug shared-state side effects.  
- Delegate fallback can invalidate tensor addresses/state assumptions.

**Study notes**  
- Prefer one inference style per interpreter session (signature runner or raw interpreter).  
- Deprecated resolver variants exist for compatibility; favor `SetOpResolverExternal`.

---

## FILE: `sources/graphics/mesa/include/tensorflow/lite/core/c/c_api_opaque.h`

**Purpose**  
Opaque access layer for delegates/custom ops that need stable C-facing access to tensors, nodes, and contexts without internal struct coupling.

**Important symbols/configuration**  
- Opaque tensor accessors: type, dims/signature dims, allocation type, quantization, data copy.  
- Opaque node/context traversal: input/output tensors, execution plan, node+registration lookup, subgraph/tensor enumeration, resize, replacement with delegate kernels.  
- Error/reporting and guard macros: `TF_LITE_OPAQUE_*` (`ENSURE`, `ENSURE_EQ`, logging).  
- Delegation utilities: mark subgraphs delegation-skippable, subgraph context retrieval.

**Dependencies**  
- `c_api.h`, `c_api_types.h`, `common.h` (plus `va_list` use).

**Integration role**  
- Bridge for stable-ABI delegate/custom-kernel implementations to inspect/modify graph state and report errors safely.

**Risks**  
- Pointer lifetime/invalidation is nuanced (graph rewrites, resize, delegate un-apply can invalidate cached pointers).  
- Ownership rules vary by API (`ReplaceNodeSubsets...` takes ownership of registration_external but not nodes/delegate).  
- Macros may evaluate args multiple times (`ENSURE_EQ`-style caveat).

**Study notes**  
- Use accessors over assumptions about underlying structs.  
- Treat all returned arrays/pointers as runtime-owned, potentially transient views.

---

## FILE: `sources/graphics/mesa/include/tensorflow/lite/core/c/c_api_types.h`

**Purpose**  
Defines core ABI-level types/macros used by C API surface: export macro, status codes, tensor element types, opaque forward declarations, delegate type aliases.

**Important symbols/configuration**  
- `TFL_CAPI_EXPORT` platform/build visibility logic (`_WIN32`, static/shared, SWIG).  
- `TfLiteStatus` enum including delegate and cancellation statuses.  
- `TfLiteType` enum (includes newer/compact types like `kTfLiteInt4`).  
- `TfLiteQuantizationParams` legacy per-tensor quantization struct.  
- Opaque type declarations and conditional `TfLiteOpaqueDelegate` typedef based on `TFLITE_WITH_STABLE_ABI` / `TFLITE_USE_OPAQUE_DELEGATE`.

**Dependencies**  
- Only `stdint.h` plus compile-time macros.

**Integration role**  
- Common type contract shared by `c_api.h`, `common.h`, and opaque APIs; key for binary compatibility across consumers.

**Risks**  
- Build-macro differences alter type identity/ABI expectations (`TfLiteOpaqueDelegate` aliasing).  
- Callers must not assume status enum is closed/final (comments explicitly warn future additions).

**Study notes**  
- This file is the minimal ABI root; many higher-level headers depend on it transitively.  
- Handle `TfLiteStatus` defensively (non-`kTfLiteOk` rather than hardcoded exhaustive switches).

---

## FILE: `sources/graphics/mesa/include/tensorflow/lite/core/c/common.h`

**Purpose**  
Defines core runtime C structs/macros for ops/delegates/interpreter internals: tensors, nodes, context callbacks, registrations, delegate interfaces, quantization/sparsity containers.

**Important symbols/configuration**  
- Fundamental containers: `TfLiteIntArray`, `TfLiteFloatArray` and helpers.  
- Error macros: `TF_LITE_ENSURE*`, `TF_LITE_KERNEL_LOG*`.  
- Core data structs: `TfLiteTensor`, `TfLiteNode`, `TfLiteEvalTensor`, `TfLiteContext`, `TfLiteRegistration`, `TfLiteDelegate`, `TfLiteOpaqueDelegateBuilder`.  
- Compile-time shape variants via `TF_LITE_STATIC_MEMORY` (reduced tensor/node layouts for micro runtime).  
- Delegation flags and delegate buffer-handle interfaces.  
- Memory/quantization/sparsity APIs and ownership semantics.

**Dependencies**  
- `c_api_types.h` and standard C headers (`stdarg.h`, `stdbool.h`, `stddef.h`, `stdint.h`).

**Integration role**  
- Internal C contract between interpreter and kernels/delegates; `c_api` and opaque APIs build on these primitives.  
- Central point for callback-based graph manipulation and tensor memory management.

**Risks**  
- “Semi-ABI stable” note: field append-only discipline is critical.  
- Many function pointers are experimental and may be unavailable/changed on some platforms.  
- Extensive ownership/lifetime complexity (runtime-owned plans/tensors vs caller-owned delegates/metadata).  
- Macro behavior can mask side effects if arguments are not pure.

**Study notes**  
- Understand `TfLiteContext` callback table first; it defines what kernels/delegates can legally do at each stage.  
- Pay attention to micro vs full-runtime struct differences when auditing portability or binary assumptions.

