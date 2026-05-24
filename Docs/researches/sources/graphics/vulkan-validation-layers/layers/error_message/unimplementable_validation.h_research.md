# Research: sources/graphics/vulkan-validation-layers/layers/error_message/unimplementable_validation.h

Source group: `group-022023-6b7aad832786`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-validation-layers/layers/error_message/error_location.cpp`
- **Purpose:** Implements `Location` string construction and matching logic used to pinpoint where a validation error occurred (function, struct field path, pNext traversal, array indices).
- **Important symbols/config:** `Location::AppendFields`, `Location::Message`, `PrintPNextChain`, `vvl::LocationCapture`, `operator==(Key, Location)`, `operator<(Key, Key)`.
- **Dependencies:** `generated/error_location_helper.h` (`vvl::Func/Struct/Field`, string helpers, `StypeToStruct`, `kNoIndex32`), Vulkan base structs (`VkBaseInStructure`).
- **Integration role:** Core formatting/matching substrate for log messages and VUID table lookup; `LocationCapture` stabilizes `prev` pointer chains when copying/moving temporary `Location` objects.
- **Risks:** Pointer-chain logic is subtle (`prev` rewiring, duplicate-field suppression on `.dot(sub_index)`); incorrect connector selection (`.` vs `->`) or pNext formatting could degrade diagnostics without compile-time failure.
- **Study notes:** The matching model is intentionally “fuzzy” (optional function/struct, recursive field scan), enabling compact VUID tables while still matching deep nested paths.

### `sources/graphics/vulkan-validation-layers/layers/error_message/error_location.h`
- **Purpose:** Declares `Location`, `ErrorObject`, VUID lookup keying (`Key`, `Entry`, `FindVUID`), and capture/adapter helpers around error localization.
- **Important symbols/config:** `Location::dot/brackets/pNext`, `ErrorObject`, `LocationVuidAdapter`, `LocationCapture`, `Key::hash`, templated `FindVUID` overloads.
- **Dependencies:** `generated/error_location_helper.h`, `logging.h` (`LogObjectList`, `VulkanTypedHandle`), `chassis_handle_data.h`, custom containers/hash utilities.
- **Integration role:** Shared contract between validation checks and logging: checks build `Location` paths, then query VUID tables and pass location/object context to logging.
- **Risks:** `Location` stores raw pointers (`prev`, `debug_region`) and relies on lifetime discipline; incorrect `Key` construction can silently miss/overmatch VUID entries.
- **Study notes:** `FindAlias(loc.function)` normalization in `FindVUID` is key for promoted-command handling and prevents duplicate table entries per alias.

### `sources/graphics/vulkan-validation-layers/layers/error_message/error_strings.cpp`
- **Purpose:** Provides detailed stringification helpers for complex Vulkan structures used in validation messages.
- **Important symbols/config:** `string_VkDependencyInfo`, `string_BuffersFromAddress`, AS build/geometry printers (`string_VkAccelerationStructure*` family).
- **Dependencies:** `error_strings.h`, `logging.h` (`Logger::FormatHandle`), state tracking (`DeviceState`, `Buffer`), generated flag helpers.
- **Integration role:** Enriches errors with field-level diffs and resource context (notably dependency barriers and buffer-address-to-buffer mapping).
- **Risks:** Very branch-heavy compare logic in `string_VkDependencyInfo`; likely copy/paste hazards (e.g., layout fields shown via `string_VkAccessFlags2`), and only first detected mismatch per barrier list is surfaced.
- **Study notes:** The output style favors actionable “set vs wait” diffs over full dumps, minimizing log noise while preserving key mismatch signal.

### `sources/graphics/vulkan-validation-layers/layers/error_message/error_strings.h`
- **Purpose:** Header-side catalog of small `static` formatting helpers plus declarations for heavier out-of-line formatters.
- **Important symbols/config:** `string_VkExtent*`, `string_VkOffset*`, `string_VkImageSubresource*`, `string_LevelCount`, `string_LayerCount`, `string_VkDependencyInfo`.
- **Dependencies:** Vulkan enum string helper (`vk_enum_string_helper.h`), forward declarations (`Logger`, `vvl::DeviceState`).
- **Integration role:** Common utility layer for readable, consistent value rendering across many validation checks.
- **Risks:** Many inline `static` functions increase compile footprint; semantic correctness depends on keeping helper wording synchronized with Vulkan semantics (e.g., “remaining” sentinel expansion).
- **Study notes:** Pattern is intentionally lightweight and allocation-minimal for high-frequency logging paths.

### `sources/graphics/vulkan-validation-layers/layers/error_message/log_message_type.h`
- **Purpose:** Defines internal message severity/type bits compatible with legacy debug-report usage.
- **Important symbols/config:** `LogMessageTypeBits` (`kInformationBit`, `kWarningBit`, `kPerformanceWarningBit`, `kErrorBit`, `kVerboseBit`), `using LogMessageTypeFlags = VkFlags`.
- **Dependencies:** `vulkan_core.h`.
- **Integration role:** Shared flag vocabulary consumed by `Logger` and `DebugReport` conversion to `VK_EXT_debug_utils` severities/types.
- **Risks:** Parallel flag systems (internal vs Vulkan enums) can drift if mapping isn’t maintained.
- **Study notes:** Comments indicate historical reason: predates direct use of `VkDebugReportFlagBitsEXT`.

### `sources/graphics/vulkan-validation-layers/layers/error_message/logging.cpp`
- **Purpose:** Implements central validation message pipeline: filtering, dedup limiting, object/label enrichment, callback fanout, and text/JSON formatting.
- **Important symbols/config:** `DebugReport::LogMessage`, `CreateMessageText`, `CreateMessageJson`, callback lifecycle (`LayerCreate*`, `LayerDestroyCallback`, instance activation/deactivation), default callbacks (`MessengerLogCallback`, `MessengerBreakCallback`).
- **Dependencies:** `logging.h`, `error_location.h`, generated VUID/spec maps, enum/object helpers, platform-specific APIs (Win32/Android), `text::VFormat`.
- **Integration role:** Runtime hub connecting all checks to user-visible output through either debug utils or deprecated debug report callbacks.
- **Risks:** Concurrency sensitivity around `debug_output_mutex`; duplicate limit behavior keyed by VUID hash only (not full message); JSON escaping is minimal (only newline escaping in `MainMessage`), so special chars in names/messages may affect strict JSON consumers.
- **Study notes:** Early exits (severity/type filter, message-id filter, duplicate limit) are deliberate hot-path optimizations.

### `sources/graphics/vulkan-validation-layers/layers/error_message/logging.h`
- **Purpose:** Declares logging data structures and API surface (`DebugReport`, `Logger`, callback state, object list, label tracking).
- **Important symbols/config:** `LogObjectList`, `VkLayerDbgFunctionState`, `LoggingLabel/LoggingLabelState`, `MessageFormatSettings`, `DebugReport`, `Logger` severity helpers, `DECORATE_PRINTF`.
- **Dependencies:** Vulkan helpers (`vk_struct_helper`, enum string helpers), generated object type mappings, custom containers.
- **Integration role:** Primary interface consumed throughout validation code for consistent object-aware, location-aware message emission.
- **Risks:** Template-heavy `FormatHandle`/`LogObjectList` are powerful but can obscure compile errors; pointer-based callback/user-data ownership assumptions must hold externally.
- **Study notes:** `Logger` is a thin convenience wrapper over `DebugReport`, preserving central policy (filtering/formatting) in one place.

### `sources/graphics/vulkan-validation-layers/layers/error_message/record_object.h`
- **Purpose:** Defines `RecordObject`, context carrier for `PreCallRecord`/`PostCallRecord` paths.
- **Important symbols/config:** `location`, mutable outcome fields (`result`, `device_address`), `HasResult()`.
- **Dependencies:** `chassis_handle_data.h`, generated location helper types.
- **Integration role:** Lightweight per-call record context for post-call state updates and error location tagging.
- **Risks:** Uses sentinel `VK_RESULT_MAX_ENUM` to indicate “no result”; correctness depends on all call sites honoring that convention.
- **Study notes:** Mirrors `ErrorObject` pattern but intentionally mutable for post-call population.

### `sources/graphics/vulkan-validation-layers/layers/error_message/spirv_logging.cpp`
- **Purpose:** Extracts source-level context from SPIR-V debug info (`OpLine/OpSource` and NonSemantic Shader DebugInfo) for shader-related validation/debug-printf logs.
- **Important symbols/config:** `FindShaderSource`, `GetShaderSourceInfo`, `GetDebugLineOffset`, `ReadOpSource`, `ReadDebugSource`, `FindGlobalName`, `FindOpStructFromBDA`, helpers `GetOpString`/`GetConstantValue`.
- **Dependencies:** `spirv_logging.h`, SPIR-V instruction helpers/state tracker, SPIR-V grammar enums, `std::regex` (with GCC13 warning workaround pragmas).
- **Integration role:** Converts low-level instruction offsets into file/line/column snippets, significantly improving actionable shader diagnostics.
- **Risks:** Assumes structurally valid instruction streams and specific operand layouts; partial robustness checks exist but malformed streams can still hit `assert`; regex/#line interpretation may miss atypical preprocessor patterns.
- **Study notes:** Dual-path design (legacy `OpLine` vs NonSemantic debug info) is critical for broad compiler/toolchain compatibility.

### `sources/graphics/vulkan-validation-layers/layers/error_message/spirv_logging.h`
- **Purpose:** Declares SPIR-V logging helper API for source lookup, naming, and lightweight instruction-stream queries.
- **Important symbols/config:** `FindShaderSource`, `FindGlobalName`, `FindOpStructFromBDA`, `GetOpString`, `GetConstantValue`, `GetExecutionModelNames`.
- **Dependencies:** forward-declared `spirv::Instruction`, STL containers/streams.
- **Integration role:** Shared interface for GPU-AV and shader-validation paths that need fast diagnostics without constructing full instruction objects everywhere.
- **Risks:** Interface expects callers to pass valid instruction vectors/offsets; misuse can produce weak diagnostics or assertion paths.
- **Study notes:** Comments explicitly document performance motivation: avoid expensive conversion to richer instruction representations mid-frame.

### `sources/graphics/vulkan-validation-layers/layers/error_message/unimplementable_validation.h`
- **Purpose:** Non-compiled catalog (`#if 0`) of VUIDs considered unimplementable, intentionally deferred, or deprecated-complex in VVL.
- **Important symbols/config:** arrays `unimplementable_validation`, `not_going_to_do`, `deprecated_validation` with rationale comments and issue/MR references.
- **Dependencies:** None at build time (intentionally excluded from compilation).
- **Integration role:** Project governance/documentation artifact for validation coverage boundaries and historical decisions.
- **Risks:** Since it is not compiled, syntax drift and stale/duplicate entries can accumulate unnoticed; easy for runtime behavior and documented status to diverge.
- **Study notes:** Valuable for roadmap triage and avoiding duplicate effort; many entries encode “can’t validate in a layer” constraints (pointer size/lifetime, offline replay state, loader-owned behavior).

