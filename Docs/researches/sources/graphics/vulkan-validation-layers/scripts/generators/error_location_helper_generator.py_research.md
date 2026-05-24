# Research: sources/graphics/vulkan-validation-layers/scripts/generators/error_location_helper_generator.py

Source group: `group-022087-973b819ab49a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: sources/graphics/vulkan-validation-layers/scripts/generators/api_version_generator.py
- Purpose: Generates API version helper code (`vk_api_version` style output), including enum values and a lightweight `APIVersion` C++ wrapper.
- Important symbols/configuration: `APISpecific.genAPIVersionEnum`, `APISpecific.genAPIVersionSource`, `VVL_UNRECOGNIZED_API_VERSION`, `NormalizeApiVersion`.
- Dependencies: `BaseGenerator`, `self.vk.versions`, Vulkan macros (`VK_API_VERSION_*`, `VK_API_VERSION_MAJOR/MINOR/PATCH`).
- Integration role: Provides shared version typing/formatting used by other generated helpers (notably extension/version requirement logic).
- Risks: Hardcoded Vulkan-only and hardcoded normalization ceiling (`1.4`) require manual updates as new core versions appear; missing `match` fallback can silently return `None`.
- Study notes: Track where `APIVersion` is consumed (extension helpers, error strings) before changing enum/value semantics.

## FILE: sources/graphics/vulkan-validation-layers/scripts/generators/best_practices_generator.py
- Purpose: Generates best-practices `PostCallRecord*` declarations/definitions for instance/device methods and result logging paths.
- Important symbols/configuration: `no_autogen_list`, `extra_parameter_map`, `pipeline_parameter_map`, `manual_postcallrecord_list`, `hasNonVkSuccess`.
- Dependencies: `BaseGenerator`, `PlatformGuardHelper`, command metadata (`returnType`, `errorCodes`, `successCodes`, `alias`, `cPrototype`).
- Integration role: Autowires most best-practice post-call hooks while deferring selected commands to hand-written logic.
- Risks: Large manual skip/parameter lists can drift with new Vulkan commands; prototype rewriting via string replacement is brittle to signature format changes.
- Study notes: Compare generated declarations with manual implementations when adding pipeline/chassis-state-carrying commands.

## FILE: sources/graphics/vulkan-validation-layers/scripts/generators/command_validation_generator.py
- Purpose: Generates command-buffer implicit validation metadata table (`CommandValidationInfo`) keyed by `vvl::Func`.
- Important symbols/configuration: `buildListVUID`, `getVUID`, `CommandScope`, `GetCommandValidationTable`, per-command VUID key patterns.
- Dependencies: `validusage.json` (via `valid_usage_file`), `generator_utils`, `vulkan_object.CommandScope`.
- Integration role: Central lookup for runtime checks like recording state, queue capability, render pass/video coding scope, suspend constraints.
- Risks: Assumptions on command metadata (`primary/secondary` combinations) cause hard `sys.exit(1)` if XML shape changes; missing VUIDs degrade to `UNASSIGNED-*`.
- Study notes: Validate VUID key templates when Vulkan XML naming or validusage conventions change.

## FILE: sources/graphics/vulkan-validation-layers/scripts/generators/device_features_generator.py
- Purpose: Generates `DeviceFeatures` union-struct and extraction logic from `VkDeviceCreateInfo` + pNext feature chain.
- Important symbols/configuration: `featuresStructPattern`, `identical_but_different_features` suffixing, extension feature aliases map, 1.3 `texelBufferAlignment` override.
- Dependencies: `BaseGenerator`, Vulkan struct database (`self.vk.structs`), `vku::FindStructInPNextChain`, `APIVersion`.
- Integration role: Normalizes feature enablement into one bool struct for downstream validation decisions.
- Risks: Manual alias map and special-case promotions can go stale; typo `extension_feature_alises` indicates low-polish/manual maintenance hotspot.
- Study notes: When new feature structs land, check both pNext switch coverage and alias/promotion behavior consistency.

## FILE: sources/graphics/vulkan-validation-layers/scripts/generators/dispatch_object_generator.py
- Purpose: Generates dispatch object methods/functions and wrapping/unwrapping logic for non-dispatchable handles (NDOs).
- Important symbols/configuration: `APISpecific.getValidationLayerList`, `no_autogen_list`, `ndo_extension_structs`, `extended_query_exts`, recursive `uniquifyMembers`.
- Dependencies: `BaseGenerator`, `PlatformGuardHelper`, `vulkan_object.Member`, safe-struct types (`vku::safe_*`), dispatch tables.
- Integration role: Core chassis bridge for call forwarding plus handle translation and validation object initialization order.
- Risks: Very high complexity and many manual exception lists; recursion and special-case unions/pNext handling are fragile to XML/schema evolution.
- Study notes: Treat `uniquifyMembers` as critical path code; regression-test deferred operations, descriptor unions, and pNext unwrap behavior after edits.

## FILE: sources/graphics/vulkan-validation-layers/scripts/generators/dispatch_table_helper_generator.py
- Purpose: Generates dispatch table init helpers and fallback stubs for unavailable promoted/extension commands.
- Important symbols/configuration: per-command `Stub*` functions, `GetApiPromotedMap`, `GetApiExtensionMap`, `ApiParentExtensionEnabled`.
- Dependencies: `BaseGenerator`, `PlatformGuardHelper`, generated extension info types (`DeviceExtensions`, `InstanceExtensions`).
- Integration role: Ensures dispatch tables are populated safely and provides extension/version gating logic for API availability.
- Risks: String-based API maps and stub default returns may mask missing function resolution if used incorrectly.
- Study notes: Verify behavior for commands with multiple enabling extensions and promotion paths.

## FILE: sources/graphics/vulkan-validation-layers/scripts/generators/dispatch_vector_generator.py
- Purpose: Generates intercept ID enum and per-command dispatch vectors containing only validation objects that override each hook.
- Important symbols/configuration: `skip_intercept_id_*` lists, `BUILD_DISPATCH_VECTOR` macros, state-tracker-last ordering on destroy/free paths.
- Dependencies: `BaseGenerator`, `PlatformGuardHelper`, `APISpecific` layer list from `dispatch_object_generator`.
- Integration role: Performance optimization to avoid virtual calls into non-overridden validation hooks.
- Risks: Skip lists and macro-based reflection-by-`typeid` are easy to desynchronize from manual hook signatures.
- Study notes: Re-check destroy ordering invariants whenever layer object types or lifecycle hooks change.

## FILE: sources/graphics/vulkan-validation-layers/scripts/generators/dynamic_state_generator.py
- Purpose: Generates dynamic-state enum remapping, string helpers, command descriptions, and dependency explanation text.
- Important symbols/configuration: large manual `dynamic_state_map`, `CBDynamicState`, stage-specific constant bitsets, `DescribeDynamicStateDependency`.
- Dependencies: `BaseGenerator`, Vulkan `VkDynamicState` enum data, pipeline state API (`vvl::Pipeline`).
- Integration role: Shared human-readable diagnostics and runtime state categorization for dynamic state validation.
- Risks: Manual map is maintenance-heavy; multiple dependency message blocks appear copy/paste-prone and can become semantically inconsistent.
- Study notes: Cross-check map entries against Vulkan spec and command introductions when adding new dynamic states.

## FILE: sources/graphics/vulkan-validation-layers/scripts/generators/enum_flag_bits_generator.py
- Purpose: Generates “all bits” constants for relevant flag bitmasks actually used in params/struct members.
- Important symbols/configuration: bitmask discovery from structs/commands, `GeneratedVulkanHeaderVersion`, special handling for shader stage and pipeline shader stages.
- Dependencies: `BaseGenerator`, `PlatformGuardHelper`, Vulkan bitmask metadata.
- Integration role: Provides compact canonical masks/constants used across validation logic.
- Risks: Heuristic “used-only” filtering can miss needed future usage sites outside scanned params/structs; hardcoded exclusions require upkeep.
- Study notes: Audit constant consumers before changing inclusion/exclusion heuristics.

## FILE: sources/graphics/vulkan-validation-layers/scripts/generators/error_location_helper_generator.py
- Purpose: Generates enums/string tables for functions, structs, fields, enums, bitmasks, extensions, plus pointer-field and alias helpers.
- Important symbols/configuration: `self.fields`, `self.pointer_fields`, `union_helper`, `FindAlias`, `StypeToStruct`, `Field_*` union selectors.
- Dependencies: `BaseGenerator`, generated API version helper (`StringAPIVersion`), Vulkan metadata sets.
- Integration role: Backbone for precise error-path formatting and structured location reporting.
- Risks: Pointer-field heuristics rely on manual removals (`buffer/display/window/surface`); new naming exceptions can misclassify dot/arrow reporting.
- Study notes: Keep field enum stability in mind for logs/tests that compare textual paths.

## FILE: sources/graphics/vulkan-validation-layers/scripts/generators/extended_flags_helper_generator.py
- Purpose: Generates helpers to read flag-like fields and associated `Location` objects for selected structs.
- Important symbols/configuration: manual `.flagsextend = True` tagging on specific struct members; generated `Get<Type>` and `Get<Field>Location`.
- Dependencies: `BaseGenerator`, `error_location` types, Vulkan struct member indexing assumptions.
- Integration role: Reduces boilerplate when validating extended flag fields and emitting precise error locations.
- Risks: Relies on hardcoded member indices and manual tagging; filename checks (`extended_flags_helper_generator.h/.cpp`) must match caller expectations exactly.
- Study notes: Move tagging metadata into Vulkan object model to reduce index-coupling fragility.

## FILE: sources/graphics/vulkan-validation-layers/scripts/generators/extension_helper_generator.py
- Purpose: Generates extension/version state tracking classes (`InstanceExtensions`, `DeviceExtensions`) and requirement maps.
- Important symbols/configuration: `ExtEnabled`, `fieldName`, `requiredExpression`, dependency parsing (`dependencyBNF`), promotion maps, shader-object interaction workaround.
- Dependencies: `BaseGenerator`, `PlatformGuardHelper`, `pyparsing`, `parse_dependency`, generated API version + extension enums.
- Integration role: Central extension enablement truth source used by validation rules and dispatch availability checks.
- Risks: Dependency parsing includes regex/special-case workarounds (`VK_NV_low_latency2`); extension interaction hacks can become stale as spec/model evolves.
- Study notes: When spec dependency grammar changes, revisit `exprValues/exprToCpp` flow and workaround blocks first.

## FILE: sources/graphics/vulkan-validation-layers/scripts/generators/feature_not_present.py
- Purpose: Generates diagnostic reporting for `VK_ERROR_FEATURE_NOT_PRESENT` on `vkCreateDevice`.
- Important symbols/configuration: `DispatchInstance::ReportErrorFeatureNotPresent`, per-feature comparisons against queried supported features.
- Dependencies: `BaseGenerator`, `PlatformGuardHelper`, dispatch helpers (`DispatchGetPhysicalDeviceFeatures*`), `vku::FindStructInPNextChain`.
- Integration role: Produces actionable warning text listing unsupported requested features.
- Risks: Depends on `VkPhysicalDeviceFeatures2.extendedBy` integrity; known comment notes caching/order anomalies (`VkPhysicalDeviceFeatures` appearing unexpectedly).
- Study notes: Useful reference for feature-struct traversal patterns and guarded per-struct switch generation.

## FILE: sources/graphics/vulkan-validation-layers/scripts/generators/feature_requirements.py
- Purpose: Generates test helper enum (`vkt::Feature`) and `AddFeature` to set required feature bits via correct pNext struct insertion.
- Important symbols/configuration: `identical_but_different_features` exclusions, `getFeaturesAndOrigins`, API-version-based struct choice in `AddFeature`.
- Dependencies: `BaseGenerator`, `PlatformGuardHelper`, `pnext_chain_extraction` helpers, Vulkan feature-struct metadata.
- Integration role: Supports test framework feature enablement with less handwritten pNext manipulation.
- Risks: Heavily tied to struct-origin inference and naming conventions (`Vulkan11/12/13/14` parsing); potential mismatch if naming patterns change.
- Study notes: Regenerate and inspect when new core feature structs are added to avoid wrong struct selection by API level.

## FILE: sources/graphics/vulkan-validation-layers/scripts/generators/function_pointers_generator.py
- Purpose: Generates global Vulkan function pointer declarations/definitions and runtime loaders for core + extension commands.
- Important symbols/configuration: `InitCore`, `InitExtensionFromCore`, `InitInstanceExtension`, `InitDeviceExtension`, `ResetAllExtensions`.
- Dependencies: `BaseGenerator`, `PlatformGuardHelper`, OS dynamic loading (`LoadLibrary`/`dlopen`), generated command/extension metadata.
- Integration role: Test/util runtime symbol loader that initializes function pointers by API name and enabled extension.
- Risks: Process exits on loader failure; global mutable function pointers require careful reset/ordering in multi-test environments.
- Study notes: Pay attention to promoted-extension alias initialization to avoid duplicate symbol-fetch logic.

## FILE: sources/graphics/vulkan-validation-layers/scripts/generators/generator_utils.py
- Purpose: Shared generator utilities for VUID extraction, guard emission, object create/destroy heuristics, and SPIR-V capability filtering.
- Important symbols/configuration: `buildListVUID`, `getVUID`, `PlatformGuardHelper`, `createObject`, `destroyObject`, `IsNonVulkanSprivCapability`.
- Dependencies: `json`, filesystem checks, generator callers across scripts.
- Integration role: Common infrastructure layer used by many generators for consistent behavior.
- Risks: Utility exits (`sys.exit`) on file/load errors; typo-prone manual SPIR-V capability denylist can drift.
- Study notes: `PlatformGuardHelper.add_guard(None)` at end-of-loop is mandatory to close trailing `#ifdef`.

## FILE: sources/graphics/vulkan-validation-layers/scripts/generators/layer_chassis_generator.py
- Purpose: Generates chassis interception plumbing, default validation object virtual methods, and large auto-generated API wrappers.
- Important symbols/configuration: `manual_functions`, `ignore_functions`, API-specific exposed extension lists, per-command pre/post validate-record-dispatch templates.
- Dependencies: `BaseGenerator`, `PlatformGuardHelper`, `vulkan_object.Command`, dispatch/vector/validation object runtime types.
- Integration role: Primary codegen engine connecting Vulkan entrypoints to layered validation flow and exported layer symbols.
- Risks: Very large template logic with many manual exceptions; ordering/locking/profiling hooks are subtle and regression-sensitive.
- Study notes: For debugging call flow, inspect generated wrapper sequence: PreValidate -> PreRecord -> Dispatch -> PostRecord.

## FILE: sources/graphics/vulkan-validation-layers/scripts/generators/layer_dispatch_table_generator.py
- Purpose: Generates `VkLayerInstanceDispatchTable` and `VkLayerDispatchTable` structs with all PFN members.
- Important symbols/configuration: emitted `PFN_GetPhysicalDeviceProcAddr`, instance/device command loops with platform guards.
- Dependencies: `BaseGenerator`, `PlatformGuardHelper`, command metadata split by `instance`/`device`.
- Integration role: Structural dispatch-table definition consumed by table initialization and chassis dispatch code.
- Risks: Primarily schema drift risk if command classification changes unexpectedly.
- Study notes: Baseline file for verifying command coverage when new Vulkan commands are introduced.

