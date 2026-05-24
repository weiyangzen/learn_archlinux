# Research: sources/graphics/vulkan-loader/tests/framework/icd/export_definitions/test_icd_7_without_exports.def

Source group: `group-021946-eeb260e102d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `test_icd_0.def`
- **Purpose**: Module-definition file for a Windows test ICD DLL that exports only legacy Vulkan entry points (no `vk_icd*` loader-ICD interface symbols).
- **Important symbols/config**:
  - `LIBRARY test_icd_export_none`
  - Exports: `vkGetInstanceProcAddr`, `vkCreateInstance`, `vkEnumerateInstanceExtensionProperties`
- **Dependencies**: Consumed by Windows linker and Vulkan loader test framework; depends on matching implementations in the paired test ICD source.
- **Integration role**: Validates loader behavior when an ICD looks like an older/legacy driver interface and lacks explicit loader negotiation/exported ICD helpers.
- **Risks**: If test expectations assume modern ICD negotiation, this export shape can trigger fallback paths or load failure.
- **Study notes**: Compare with `test_icd_negotiate_version.def` to isolate effect of adding only `vk_icdNegotiateLoaderICDInterfaceVersion`.

### `test_icd_2.def`
- **Purpose**: Defines a version-2 style ICD export surface using `vk_icd*` entry points.
- **Important symbols/config**:
  - `LIBRARY test_icd_version_2`
  - Exports: `vk_icdGetInstanceProcAddr`, `vk_icdNegotiateLoaderICDInterfaceVersion`
- **Dependencies**: Loader’s ICD negotiation logic; requires implementation of both symbols in test DLL.
- **Integration role**: Baseline for interface version 2 tests.
- **Risks**: Missing core Vulkan exports is intentional here, but could confuse debugging if someone expects `vkGetInstanceProcAddr` export in all ICD binaries.
- **Study notes**: Use as control when evaluating optional exports added in sibling `.def` files.

### `test_icd_2_enum_adapter.def`
- **Purpose**: Version-2 ICD variant that additionally exports adapter enumeration hook.
- **Important symbols/config**:
  - `LIBRARY test_icd_version_2_export_icd_enumerate_adapter_physical_devices`
  - Adds `vk_icdEnumerateAdapterPhysicalDevices`
- **Dependencies**: Loader paths that detect/use adapter-level enumeration.
- **Integration role**: Exercises optional export presence for adapter enumeration while staying at v2 negotiation baseline.
- **Risks**: If function implementation/stub mismatches expected signature, dynamic lookup may pass export check but fail at call time.
- **Study notes**: Diff behavior versus `test_icd_2.def` pinpoints loader branching on this single extra symbol.

### `test_icd_2_gpdpa.def`
- **Purpose**: Version-2 ICD variant exporting physical-device proc-addr helper.
- **Important symbols/config**:
  - `LIBRARY test_icd_version_2_export_icd_gpdpa`
  - Adds `vk_icdGetPhysicalDeviceProcAddr`
- **Dependencies**: Loader logic for resolving physical-device-level extension/function pointers.
- **Integration role**: Tests optional `vk_icdGetPhysicalDeviceProcAddr` integration independent of adapter enumeration export.
- **Risks**: Export presence without correct dispatch behavior can create subtle test flakiness.
- **Study notes**: Pair with `test_icd_2_enum_adapter.def` to separate two optional capability flags.

### `test_icd_6.def`
- **Purpose**: Defines a broader ICD export set for interface-version-6 test DLL.
- **Important symbols/config**:
  - `LIBRARY test_icd_version_6`
  - Exports negotiation + both optional helpers: `vk_icdEnumerateAdapterPhysicalDevices`, `vk_icdGetPhysicalDeviceProcAddr`
- **Dependencies**: Loader version negotiation and optional-function probing.
- **Integration role**: Represents a “fully featured” modern ICD for v6-oriented scenarios.
- **Risks**: Version label is in library name, but real negotiated version depends on implementation of `vk_icdNegotiateLoaderICDInterfaceVersion`.
- **Study notes**: Compare with v7 definitions to confirm expected parity or version-specific behavior elsewhere.

### `test_icd_7.def`
- **Purpose**: Version-7 ICD export definition with same symbol set as v6 test variant.
- **Important symbols/config**:
  - `LIBRARY test_icd_version_7`
  - Exports: `vk_icdGetInstanceProcAddr`, `vk_icdNegotiateLoaderICDInterfaceVersion`, `vk_icdEnumerateAdapterPhysicalDevices`, `vk_icdGetPhysicalDeviceProcAddr`
- **Dependencies**: Same loader mechanisms as v6; version distinction likely in C implementation logic.
- **Integration role**: Used to test loader behavior at higher negotiated interface version.
- **Risks**: `.def` alone does not enforce semantic differences between v6/v7; test validity relies on backing code/manifests.
- **Study notes**: Inspect corresponding source/json manifests to see what truly changes from v6 to v7.

### `test_icd_7_without_exports.def`
- **Purpose**: Intentionally minimal/broken-ish v7-named ICD export surface.
- **Important symbols/config**:
  - `LIBRARY test_icd_version_7_without_exports`
  - Exports only `vk_icdGetInstanceProcAddr`
- **Dependencies**: Loader fallback/error handling paths when expected negotiation/optional exports are absent.
- **Integration role**: Negative/edge-case test fixture for incomplete ICD export tables.
- **Risks**: Name implies v7 but exports do not; can mislead unless test names/assertions are explicit.
- **Study notes**: Useful for validating strictness of loader symbol requirements vs tolerant probing.

### `test_icd_gipa.def`
- **Purpose**: ICD fixture exporting only ICD-form `GetInstanceProcAddr`.
- **Important symbols/config**:
  - `LIBRARY test_icd_export_icd_gipa`
  - Export: `vk_icdGetInstanceProcAddr`
- **Dependencies**: Loader path that first looks for ICD-specific GIPA.
- **Integration role**: Isolates behavior when only the primary ICD dispatch accessor is present.
- **Risks**: Absence of negotiation symbol may force fallback/compat behavior; outcome depends on loader policy.
- **Study notes**: Contrast against `test_icd_2.def` to measure impact of adding negotiation export.

### `test_icd_negotiate_version.def`
- **Purpose**: Hybrid fixture exporting legacy Vulkan entry points plus explicit negotiation function.
- **Important symbols/config**:
  - `LIBRARY test_icd_export_negotiate_interface_version`
  - Exports legacy trio + `vk_icdNegotiateLoaderICDInterfaceVersion`
- **Dependencies**: Both legacy symbol probing and modern ICD negotiation logic.
- **Integration role**: Tests mixed export environments and precedence rules during loader initialization.
- **Risks**: Ambiguity in loader branch selection if tests do not pin expected probing order.
- **Study notes**: Key file for understanding transition behavior between old and new ICD interfaces.

### `🌋.def`
- **Purpose**: Unicode-named library definition to test non-ASCII filename/library handling in build/load pipelines.
- **Important symbols/config**:
  - `LIBRARY 🌋`
  - Exports: `vk_icdGetInstanceProcAddr`, `vk_icdNegotiateLoaderICDInterfaceVersion`
- **Dependencies**: Toolchain and test harness support for Unicode paths/names on Windows.
- **Integration role**: Edge-case internationalization/encoding coverage for ICD artifact naming.
- **Risks**: Encoding mismatches (source control, shell, linker, test runner) can cause non-functional failures unrelated to Vulkan logic.
- **Study notes**: If failures appear platform-specific, inspect codepage/UTF-8 settings before debugging loader behavior.

