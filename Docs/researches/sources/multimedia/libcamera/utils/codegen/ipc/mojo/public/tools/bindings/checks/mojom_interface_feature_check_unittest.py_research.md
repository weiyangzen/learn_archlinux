# Research: sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/bindings/checks/mojom_interface_feature_check_unittest.py

Source group: `group-025495-795afb88b515`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/bindings/checks/__init__.py`
- **Purpose:** Package marker for the `checks` module namespace.
- **Important symbols/config:** None (empty file).
- **Dependencies:** Indirectly enables Python package import/discovery behavior.
- **Integration role:** Supports loading check modules from this directory.
- **Risks:** None directly; behavior depends on external loader conventions.
- **Study notes:** If check auto-registration seems broken, inspect loader logic rather than this file.

### `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/bindings/checks/mojom_attributes_check.py`
- **Purpose:** Enforces allowed Mojom attribute names by declaration context before codegen.
- **Important symbols/config:** `Check(Check)`, `_CheckAttributes`, `_CheckEnumAttributes`, per-context allow sets (`_MODULE_ATTRIBUTES`, `_METHOD_ATTRIBUTES`, etc.), `_STABLE_ONLY_ALLOWLISTED_ENUMS`.
- **Dependencies:** `mojom.generate.check` (`Check`, `CheckException`), `mojom.generate.module` object model.
- **Integration role:** Runs in generator check phase (`attributes`), preventing unsupported annotations from reaching backend generators.
- **Risks:** Validates attribute presence/name only (not semantic correctness of most values); temporary stable-enum allowlist can hide legacy inconsistencies; policy updates require touching multiple hardcoded sets.
- **Study notes:** Key policy rule is `[Stable]` enum requires `[Extensible]` except explicit allowlist; `_Respell` gives case-insensitive typo hints.

### `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/bindings/checks/mojom_attributes_check_unittest.py`
- **Purpose:** Unit tests for attribute-check registration and failure/success cases.
- **Important symbols/config:** `FakeArgs` (minimal `_Generate` inputs), `_ParseAndGenerate`, `_testValid`, `_testThrows`, `testLoads`.
- **Dependencies:** `mojom_bindings_generator.LoadChecks`, `mojom_bindings_generator._Generate`, `MojomParserTestCase`, `check.CheckException`.
- **Integration role:** Regression suite for check behavior and error messaging.
- **Risks:** Duplicate method name `testWrongMethodRequireContext` means one test overrides the other in Python class definition; `assertRaisesRegexp` is legacy API style.
- **Study notes:** Tests intentionally include syntactically odd-but-accepted examples to isolate attribute-name validation from codegen viability.

### `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/bindings/checks/mojom_definitions_check.py`
- **Purpose:** Detects duplicate type definitions (`enum/struct/union`) across imports and current module.
- **Important symbols/config:** `Check.CheckModule`, `kinds` map keyed by fully qualified type name.
- **Dependencies:** `mojom.generate.check`, module import/type metadata (`self.module.imports`, `kind.module.mojom_namespace`).
- **Integration role:** Early consistency guard against ambiguous type resolution in generation.
- **Risks:** Local loop variable `module` shadows imported `module` symbol (readability/maintenance risk); duplicate detection relies on namespace+mojom_name identity only.
- **Study notes:** Distinguishes duplicate-in-imports vs duplicate-against-current-module with different error text.

### `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/bindings/checks/mojom_interface_feature_check.py`
- **Purpose:** Enforces nullable transport for interfaces guarded by `RuntimeFeature`.
- **Important symbols/config:** `_CheckNonNullableFeatureGuardedInterface`, `_CheckFieldOrParam` recursive traversal for interface kinds, arrays, maps.
- **Dependencies:** `mojom.generate.check`, `mojom.generate.module` helpers (`IsAnyInterfaceKind`, `IsArrayKind`, `IsMapKind`).
- **Integration role:** Prevents sending non-nullable feature-gated interfaces over Mojo where receiver may not support them.
- **Risks:** Rule scope is structural transport only; if new container/kind types are added upstream, traversal must be updated.
- **Study notes:** Central invariant: `kind.kind.runtime_feature` implies transport type must be nullable (`?`).

### `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/bindings/checks/mojom_interface_feature_check_unittest.py`
- **Purpose:** Tests nullable enforcement for `RuntimeFeature`-guarded interfaces.
- **Important symbols/config:** `FakeArgs` with `checks_string='features'`, `assertValid`, `assertThrows`, scenarios for params/returns/struct/union/array/map nesting.
- **Dependencies:** Same harness pattern as other checks (`_Generate`, `LoadChecks`, `MojomParserTestCase`).
- **Integration role:** Verifies both positive paths and recursive container coverage.
- **Risks:** Uses `assertRaisesRegexp` legacy style; fixtures assume parser/generator support for inline `feature` declarations.
- **Study notes:** Good reference for all transport forms: `pending_remote`, `pending_receiver`, associated variants, arrays/maps.

### `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/bindings/checks/mojom_restrictions_check.py`
- **Purpose:** Validates `RequireContext` (interface) vs `AllowedContext` (method) compatibility when passing interface endpoints.
- **Important symbols/config:** `_IsPassedInterface`, `_CheckInterface`, `_GatherReferencedInterfaces` memoization (`kind_to_interfaces`), `_CheckParams`.
- **Dependencies:** `mojom.generate.check`, `mojom.generate.module` endpoint kind classes (`PendingReceiver/Remote/...`), `EnumValue`.
- **Integration role:** Security/privilege gating check across method parameters and response parameters, including nested struct/union fields.
- **Risks:** Nested traversal in `_GatherReferencedInterfaces` only recurses into direct `Struct/Union` fields; interfaces hidden inside array/map in nested structs may be missed; relies on enum numeric ordering semantics (lower numeric = higher privilege).
- **Study notes:** Comparison logic enforces `RequireContext <= AllowedContext` in privilege ordering, with strict enum-type match.

### `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/bindings/checks/mojom_restrictions_checks_unittest.py`
- **Purpose:** Regression tests for restrictions check across direct and nested interface passing.
- **Important symbols/config:** Shared fixtures `basic_mojoms`, `_WriteBasicMojoms`, `FakeArgs(checks_string='restrictions')`, targeted failure tests.
- **Dependencies:** Same parser/generator test harness plus imported multi-file mojom setup.
- **Integration role:** Confirms annotation presence, enum-kind matching, privilege-level enforcement, nested struct/union handling.
- **Risks:** Coverage does not explicitly test array/map-contained restricted interfaces in nested composites (potential blind spot relative to checker recursion limits).
- **Study notes:** Useful for understanding expected error contracts (`require AllowedContext`, `not a valid enum value`, `RequireContext > AllowedContext`).

