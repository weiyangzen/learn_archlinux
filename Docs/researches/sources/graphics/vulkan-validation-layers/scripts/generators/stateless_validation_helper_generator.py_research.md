# Research: sources/graphics/vulkan-validation-layers/scripts/generators/stateless_validation_helper_generator.py

Source group: `group-022088-8774d42da5e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/scripts/generators/legacy_generator.py`

- **Purpose**
  - Generates `legacy.h` / `legacy.cpp` for legacy-command warnings (promoted/obsoleted/superseded Vulkan commands/extensions).

- **Important symbols/config**
  - `LegacyGenerator(BaseGenerator)`
  - `Reason` enum + `ExtensionData`
  - `GetExtensionData(vvl::Extension)`
  - Auto-generated `PreCallValidate*` methods for instance/device commands with `command.legacy`.
  - `self.all_device_extensions` / `self.all_instance_extensions` are populated from command metadata.

- **Dependencies**
  - `BaseGenerator`, `self.vk.commands`, `self.vk.extensions`
  - Generated code depends on VVL runtime symbols: `LogWarning`, `IsExtEnabled`, `APIVersion`, `vvl::Extension`, `vvl::Version`.

- **Integration role**
  - Feeds the legacy validation object layer (`legacy::Instance` / `legacy::Device`) that emits one-time warnings when legacy APIs are used under newer core versions or enabling legacy extensions.

- **Risks**
  - `self.all_*_extensions` are collected but unused in this file (maintenance drift signal).
  - `supersededBy` command resolution is heuristic (`KHR`/`EXT` suffix guessing); fragile for future naming patterns.
  - For legacy commands with neither version nor extensions, generated path logs without setting `reported = true`, so warnings can repeat per call.

- **Study notes**
  - Best read alongside generated `legacy.cpp` to verify message wording and one-time warning behavior.
  - Check `legacy_manual.cpp` for manually handled create/device entrypoints referenced in header comments.

---

## `sources/graphics/vulkan-validation-layers/scripts/generators/object_tracker_generator.py`

- **Purpose**
  - Generates object lifetime validation hooks (`object_tracker_device_methods.h`, `object_tracker_instance_methods.h`, `object_tracker.cpp`) for handle validation, parent-child consistency, and create/destroy tracking.

- **Important symbols/config**
  - `APISpecific` contract:
    - `IsImplicitlyDestroyed`
    - `AreAllocVUIDsEnabled`
  - Large policy lists:
    - `no_autogen_list`, `no_validate_autogen_list`, `no_pre_record_autogen_list`, `no_post_record_autogen_list`
  - `manual_vuids`: extensive hardcoded VUID overrides.
  - Parenting logic:
    - `hasFieldParentVUID`, `hasParameterParentVUID`
    - `getManualParentVUID` (large exception table)
    - `validateObjects(...)` recursive struct/pNext traversal
  - `generateFunctionBody` for pre/post record and validation snippets.

- **Dependencies**
  - `buildListVUID`, `getVUID`, `createObject`, `destroyObject`, `PlatformGuardHelper`
  - Vulkan model objects (`Handle`, `Command`, `Struct`, `Member`, `Param`) and `self.vk.*` registries.

- **Integration role**
  - Core generator for object-lifetime layer behavior:
    - per-command object handle checks,
    - leak reporting/destroy cleanup,
    - object map bookkeeping on create/destroy/get patterns,
    - VUID wiring for validation messages.

- **Risks**
  - Very high exception density (manual VUID and parent rules) means spec drift can silently stale behavior.
  - `APISpecific` methods assume known API names; other targets may hit missing/default paths.
  - Recursive validation codegen is complex and brittle around nested arrays/pNext/aliasing.
  - Hardcoded command sets for partial-success and manual tracking require frequent sync with new Vulkan APIs.

- **Study notes**
  - Start with `generateFunctionBody` and `validateObjects`; those are the core mechanics.
  - Then inspect `getManualParentVUID` and list-based skip/manual controls to understand why generated output diverges from pure XML.

---

## `sources/graphics/vulkan-validation-layers/scripts/generators/object_types_generator.py`

- **Purpose**
  - Generates internal object-type mapping utilities (`vk_object_types.h/.cpp`) bridging:
    - VVL `VulkanObjectType`
    - core `VkObjectType`
    - `VkDebugReportObjectTypeEXT`
    - type traits for handle casting.

- **Important symbols/config**
  - `self.debugReportObject` mapping from handle type to debug-report enum.
  - Generated converters:
    - `ConvertVulkanObjectToCoreObject`
    - `ConvertCoreObjectToVulkanObject`
    - `ConvertCoreObjectToDebugReportObject`
    - `ConvertDebugReportObjectToVulkanObject`
  - `VkHandleInfo<>` / `VulkanObjectTypeInfo<>` specializations.
  - `VulkanTypedHandle` wrapper + hash support.

- **Dependencies**
  - `BaseGenerator`, `PlatformGuardHelper`, `self.vk.handles`, `self.vk.enums`.
  - Generated code depends on VVL utility headers (`cast_utils`, `hash_util`, range/containers).

- **Integration role**
  - Foundational type-conversion layer used broadly by tracking, logging, and handle-typed containers across validation subsystems.

- **Risks**
  - Enum ordinal assignment follows handle iteration order; stability depends on deterministic registry ordering.
  - Lookup arrays are indexed by enum value without runtime bounds checks.
  - Debug-report mapping is best-effort (`UNKNOWN_EXT` fallback), which can hide missing coverage.

- **Study notes**
  - Useful as canonical mapping source when debugging object-type mismatch errors in other generated layers.
  - Review both header and source generation together; some mappings are constexpr switches, others static arrays.

---

## `sources/graphics/vulkan-validation-layers/scripts/generators/pnext_chain_extraction_generator.py`

- **Purpose**
  - Generates pNext chain utilities (`pnext_chain_extraction.h/.cpp`) for selective extraction/copying of known extension structs.

- **Important symbols/config**
  - `target_structs = ['VkPhysicalDeviceImageFormatInfo2']` controls specialization emission.
  - Utility APIs:
    - `PnextChainAdd`, `PnextChainRemoveLast`, `PnextChainFree`
    - `PnextChainScopedAdd` RAII helper
    - `PnextChainExtract<T>` template specializations.

- **Dependencies**
  - `BaseGenerator`, `PlatformGuardHelper`, `self.vk.structs`.
  - Generated code uses `vku::FindStructInPNextChain` and `vk_struct_helper.hpp`.

- **Integration role**
  - Provides reusable mechanism for validators/state code that need filtered pNext snapshots without hand-walking every chain.

- **Risks**
  - `PnextChainExtract` performs shallow field copy (documented): pointer members are not deep-copied.
  - `PnextChainFree` assumes dynamically allocated nodes matching known `sType`; misuse on stack/static data is unsafe.
  - Unknown `sType` in free path hits `assert(false)`.

- **Study notes**
  - Extend by editing `target_structs`; generator auto-builds tuple alias + extraction specialization.
  - Keep ownership/lifetime semantics explicit when integrating extracted chains.

---

## `sources/graphics/vulkan-validation-layers/scripts/generators/spirv_grammar_generator.py`

- **Purpose**
  - Consumes SPIR-V JSON grammar and generates `spirv_grammar_helper.h/.cpp` for opcode/operand/type classification and enum-string helpers.

- **Important symbols/config**
  - Grammar parsing buckets:
    - opcode table (`self.opcodes`)
    - category lists (`kindId`, `kindLiteral`, etc.)
    - capability/operation groups (`atomicsOps`, image op families, `typeOps`)
    - operand position maps (`memoryScopePosition`, `imageOperandsPosition`, etc.)
  - Generated helpers:
    - `OpcodeHasType/Result`
    - `AtomicOperation`, `GroupOperation`
    - image operand/access position helpers
    - `SpvType` + `GetSpvType`
    - `GetOperandInfo`.

- **Dependencies**
  - JSON grammar input file (SPIRV-Headers), `IsNonVulkanSprivCapability`.
  - Uses regex classification and explicit exceptions for control-flow ops.

- **Integration role**
  - Central SPIR-V metadata layer used by shader validation paths (especially fast classification without reparsing grammar at runtime).

- **Risks**
  - Several fixed-size position arrays rely on assumed max operand indices; grammar expansion can break generation.
  - Multiple `sys.exit(1)` hard stops on unhandled grammar patterns.
  - Regex heuristics and manual opcode exceptions need periodic synchronization with evolving SPIR-V specs.

- **Study notes**
  - Read `parseGrammar()` first; generation is mostly direct serialization of parsed buckets.
  - Provisional filtering is deliberate for some consumers (notably GPU-AV paths).

---

## `sources/graphics/vulkan-validation-layers/scripts/generators/spirv_tool_commit_id_generator.py`

- **Purpose**
  - Generates a header macro `SPIRV_TOOLS_COMMIT_ID` from `scripts/known_good.json`.

- **Important symbols/config**
  - Reads repo entry where `name == 'SPIRV-Tools'`.
  - Validates commit format as 40-char hex SHA-1 before emitting define.

- **Dependencies**
  - `known_good.json` schema (`repos` list with `name`/`commit` fields), `BaseGenerator`.

- **Integration role**
  - Embeds pinned SPIRV-Tools revision into generated code for traceability/version reporting.

- **Risks**
  - Assumes SPIRV-Tools entry exists; missing/renamed entry triggers index failure.
  - Strict SHA-1 validation will fail if upstream moves to non-SHA1 revision identifiers.

- **Study notes**
  - Minimal generator; failures here usually indicate dependency metadata drift, not codegen logic issues.

---

## `sources/graphics/vulkan-validation-layers/scripts/generators/spirv_validation_generator.py`

- **Purpose**
  - Generates `spirv_validation_helper.h/.cpp` implementing SPIR-V capability/extension requirement validation against Vulkan API version, features, extensions, and selected properties.

- **Important symbols/config**
  - Capability discovery from grammar:
    - `capabilityList`, `provisionalList`
  - Vulkan-side requirement modeling:
    - `RequiredSpirvInfo` (version/feature/extension/property discriminator)
    - `createMapValue(...)`
    - `propertyInfo` accumulation and generated property-switch checks
  - Special policy lists:
    - `promotedFeatures` (alias/promoted feature structs to ignore)
    - `propertyMap` for state-tracker property sources.
  - Main generated validation method:
    - `SpirvValidator::ValidateShaderCapabilitiesAndExtensions(...)`.

- **Dependencies**
  - SPIR-V grammar JSON, `self.vk.spirv`, `self.vk.formats`
  - `IsNonVulkanSprivCapability`
  - runtime types: `DeviceFeatures`, `DeviceExtensions`, shader module/insn wrappers.

- **Integration role**
  - Enforces Vulkan rules for `OpCapability`/`OpExtension`; emits VUID-specific errors and textual requirement diagnostics.

- **Risks**
  - Hard failure (`sys.exit`) if XML introduces unsupported enable forms (e.g., extension property requirements path not implemented).
  - Property-check plumbing depends on limited `propertyMap`; new property structs may require manual map expansion.
  - Requirement-string lookup helpers assume caller already filtered unknown entries.

- **Study notes**
  - Track `SPV_KHR_non_semantic_info` special handling; it intentionally suppresses false positives tied to Debug Printf flow.
  - Good file to diff when Vulkan XML adds new SPIR-V capabilities/extensions.

---

## `sources/graphics/vulkan-validation-layers/scripts/generators/stateless_validation_helper_generator.py`

- **Purpose**
  - Major generator for stateless parameter/struct validation (`stateless_instance_methods.h`, `stateless_device_methods.h`, `stateless_validation_helper.cpp`).

- **Important symbols/config**
  - Large policy sets:
    - `functionsWithManualChecks`
    - `blacklist`
    - `structsWithManualChecks`
    - `structMemberValidationConditions`
    - `generateStructHelper`
    - `layerExtensionFunctions`
  - Template-based code assembly:
    - `TemplateData`, `validatedStructs`, `applyStringTemplate`, `scrubStringTemplate`
  - Core generation logic:
    - `genFuncBody(...)` recursive member validation emitter
    - pointer/array helpers (`makePointerCheck`)
    - VUID resolution (`GetVuid`)
    - pNext content validators (`genStructBody`, `ValidatePnext*` outputs)
  - Extended flag bridging via `ExtendedFlag` and `extended_structs`.

- **Dependencies**
  - `buildListVUID`, `PlatformGuardHelper`, Vulkan model (`Member`, `Struct`), XML registry (`self.registry.reg`), Python `Template`/`dataclass`.

- **Integration role**
  - Produces the bulk of automatic API/struct argument checks used by stateless validation layer, then chains into manual checks where autogen is insufficient.

- **Risks**
  - High complexity and exception-heavy behavior; spec evolution often requires manual list maintenance.
  - String-template substitution over generated C++ is powerful but hard to reason about/debug.
  - Several “unsupported case” branches raise exceptions, which can break generation on new XML patterns.
  - Many correctness-critical behaviors depend on blacklist/manual-check curation.

- **Study notes**
  - Understand in this order: `genFuncBody` -> `generateSource` command loop -> manual-check insertion.
  - When adding new Vulkan APIs/struct patterns, expect to touch both policy lists and lower-level validation emitters.

