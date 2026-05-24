# Research: sources/virtualization-containers/qemu/tests/qapi-schema/nested-struct-data-invalid-dict.json

Source group: `group-036868-46989d41c9b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/qapi-schema/allow-preconfig-test.err`
Purpose: Golden stderr for invalid `allow-preconfig` flag value on a command.  
Symbols/deps/integration: Validates parser/semantic rule `allow-preconfig` must be literal `true`; consumed by `test-qapi.py` diff harness and Meson test list.  
Risks/study notes: Message text is part of ABI for tests; changing validator wording breaks regression fixtures.

### `sources/virtualization-containers/qemu/tests/qapi-schema/allow-preconfig-test.json`
Purpose: Negative schema input for `allow-preconfig` type-checking.  
Symbols/deps/integration: Defines command `allow-preconfig-test` with bad string value; exercises command flag validation path.  
Risks/study notes: Confirms strict boolean-true semantics (not generic truthy values).

### `sources/virtualization-containers/qemu/tests/qapi-schema/allow-preconfig-test.out`
Purpose: Expected stdout for failing parse/semantic run (empty).  
Symbols/deps/integration: Empty output indicates failure occurs before schema dump.  
Risks/study notes: If frontend starts partially emitting output before error, this file will need update.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-any.err`
Purpose: Golden error for illegal `any` alternate branch type.  
Symbols/deps/integration: Enforces alternate branch constraints in semantic checker.  
Risks/study notes: Guards dispatch-ambiguity and generator safety.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-any.json`
Purpose: Negative alternate definition using built-in `any`.  
Symbols/deps/integration: Alternate `Alt` branch `one: any` plus `two: int`; fed to QAPI parser test harness.  
Risks/study notes: Documents policy that alternates must remain discriminable and codegen-friendly.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-any.out`
Purpose: Empty expected stdout for rejected schema.  
Symbols/deps/integration: Standard companion for `.err`-driven failures.  
Risks/study notes: Keeps fail-fast behavior explicit.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-array.err`
Purpose: No error expected for valid alternate containing object and list branches.  
Symbols/deps/integration: Confirms list branch type is accepted.  
Risks/study notes: Any future restriction on list branches would flip this fixture.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-array.json`
Purpose: Positive schema for alternate with struct and int-list branches.  
Symbols/deps/integration: Defines `One` and `Alt` (`one: One`, `two: [int]`).  
Risks/study notes: Useful baseline for “legal alternate branch shapes”.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-array.out`
Purpose: Golden frontend dump for `alternate-array.json`.  
Symbols/deps/integration: Shows generated synthetic list type `intList` and alternate tag behavior.  
Risks/study notes: Captures canonical visitor output formatting.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-base.err`
Purpose: Golden error that alternates cannot have `base`.  
Symbols/deps/integration: Unknown-key validation for alternate expressions (`base` not allowed).  
Risks/study notes: Prevents confusion with union semantics.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-base.json`
Purpose: Negative test attempting union-like `base` on alternate.  
Symbols/deps/integration: Defines `Base` then `Alt` with illegal `base`.  
Risks/study notes: Documents strict schema-key contract per metatype.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-base.out`
Purpose: Empty stdout expected due semantic rejection.  
Symbols/deps/integration: Failure-only fixture.  
Risks/study notes: None beyond regression text stability.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-branch-if-invalid.err`
Purpose: Error fixture for invalid `if` condition syntax inside alternate branch longhand.  
Symbols/deps/integration: Validates conditional-expression parser on member metadata.  
Risks/study notes: Protects against silently accepting malformed feature gating.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-branch-if-invalid.json`
Purpose: Negative alternate branch with whitespace-only `if`.  
Symbols/deps/integration: Branch `branch` uses `{type:int, if:' '}` form.  
Risks/study notes: Ensures identifier validation is applied recursively.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-branch-if-invalid.out`
Purpose: Empty stdout for failure case.  
Symbols/deps/integration: Companion artifact for harness diff.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-clash.err`
Purpose: Error fixture for illegal alternate member naming (`a_b`).  
Symbols/deps/integration: Exercises naming rule (no uppercase/underscore unless allowed).  
Risks/study notes: Also indirectly proves collision prevention before C codegen.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-clash.json`
Purpose: Negative name-collision scenario in alternate branches.  
Symbols/deps/integration: Uses `member-name-exceptions` pragma but still fails due branch naming policy.  
Risks/study notes: Comments explain why C-member collisions are structurally avoided.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-clash.out`
Purpose: Empty stdout for naming-rule violation.  
Symbols/deps/integration: Failure reference.  
Risks/study notes: None.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-conflict-bool-string.err`
Purpose: Error fixture for indistinguishable alternate scalar branches (`bool` vs `str`).  
Symbols/deps/integration: Semantic disambiguation check.  
Risks/study notes: Critical for runtime branch selection correctness.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-conflict-bool-string.json`
Purpose: Minimal conflicting alternate example.  
Symbols/deps/integration: `Alt` with `one: bool`, `two: str`.  
Risks/study notes: Encodes rule: string alternates conflict with scalars.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-conflict-bool-string.out`
Purpose: Empty stdout for rejected alternate.  
Symbols/deps/integration: Standard failure output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-conflict-dict.err`
Purpose: Error fixture for two object-typed alternate branches that cannot be distinguished.  
Symbols/deps/integration: Structural conflict detection in alternates.  
Risks/study notes: Prevents ambiguous object decoding.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-conflict-dict.json`
Purpose: Defines two object structs then conflicting alternate branches.  
Symbols/deps/integration: `One` and `Two` used by `Alt`.  
Risks/study notes: Highlights that branch distinct type names are insufficient if wire shapes collide.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-conflict-dict.out`
Purpose: Empty stdout failure fixture.  
Symbols/deps/integration: Used by diff harness.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-conflict-enum-bool.err`
Purpose: Error fixture for enum branch overlapping bool domain.  
Symbols/deps/integration: Semantic branch distinguishability check.  
Risks/study notes: Enum value set can collide with scalar lexical forms.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-conflict-enum-bool.json`
Purpose: Negative alternate using enum values (`aus`, `off`) conflicting with bool parse space.  
Symbols/deps/integration: `Enum` + `Alt`.  
Risks/study notes: Useful for parser token-domain edge cases.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-conflict-enum-bool.out`
Purpose: Empty stdout for semantic failure.  
Symbols/deps/integration: Baseline failure output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-conflict-enum-int.err`
Purpose: Error for enum branch conflicting with numeric branch.  
Symbols/deps/integration: Distinguishability checker against numeric-looking enum labels.  
Risks/study notes: Guards ambiguous numeric token handling.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-conflict-enum-int.json`
Purpose: Negative case with enum values `"1","2","3"` and `int` branch.  
Symbols/deps/integration: `Enum` + `Alt`.  
Risks/study notes: Documents lexical conflict model, not just type names.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-conflict-enum-int.out`
Purpose: Empty stdout for rejected schema.  
Symbols/deps/integration: Test harness comparison file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-conflict-lists.err`
Purpose: Error fixture showing list branches in alternates conflict by container kind.  
Symbols/deps/integration: Alternate branch disambiguation ignores differing element types for list-vs-list.  
Risks/study notes: Important for wire-format first-level type dispatch.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-conflict-lists.json`
Purpose: Negative alternate with `[int]` and `[str]` branches.  
Symbols/deps/integration: Includes unrelated `One` struct but conflict is list/list.  
Risks/study notes: Clarifies branch tagging model.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-conflict-lists.out`
Purpose: Empty stdout for failure.  
Symbols/deps/integration: Companion expected output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-conflict-num-string.err`
Purpose: Error fixture for `number` vs `str` alternate conflict.  
Symbols/deps/integration: Scalar disambiguation checker.  
Risks/study notes: Complements bool/string and int/string coverage.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-conflict-num-string.json`
Purpose: Minimal conflicting schema (`number` and `str`).  
Symbols/deps/integration: Single `alternate` definition.  
Risks/study notes: Demonstrates broad string conflict behavior.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-conflict-num-string.out`
Purpose: Empty stdout on failure.  
Symbols/deps/integration: Regression fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-conflict-string.err`
Purpose: Error fixture for `str` vs `int` conflict.  
Symbols/deps/integration: Same disambiguation rule family.  
Risks/study notes: Ensures scalar conflict matrix stays enforced.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-conflict-string.json`
Purpose: Minimal schema to trigger string conflict with numeric scalar.  
Symbols/deps/integration: Alternate `Alt`.  
Risks/study notes: None beyond rule stability.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-conflict-string.out`
Purpose: Empty stdout failure output.  
Symbols/deps/integration: Harness baseline.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-data-invalid.err`
Purpose: Error for non-object `data` in alternate.  
Symbols/deps/integration: Expression-shape validator (`data` must be object).  
Risks/study notes: Prevents malformed branch definitions.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-data-invalid.json`
Purpose: Negative schema using list for alternate `data`.  
Symbols/deps/integration: Simple type-shape misuse.  
Risks/study notes: Good parser/semantic boundary case.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-data-invalid.out`
Purpose: Empty stdout for failure case.  
Symbols/deps/integration: Standard fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-empty.err`
Purpose: Error fixture for empty alternate branches.  
Symbols/deps/integration: Enforces non-empty `data` branch map.  
Risks/study notes: Prevents unusable sum types.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-empty.json`
Purpose: Negative schema with `{}` branches.  
Symbols/deps/integration: Directly trips empty-check rule.  
Risks/study notes: Ensures explicit semantic diagnostics.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-empty.out`
Purpose: Empty stdout due failure.  
Symbols/deps/integration: Companion artifact.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-invalid-dict.err`
Purpose: Error fixture for longhand branch dict missing required `type`.  
Symbols/deps/integration: Branch-entry schema validator.  
Risks/study notes: Avoids ambiguous metadata-only branch specs.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-invalid-dict.json`
Purpose: Negative alternate with `{if: foo}` and no `type`.  
Symbols/deps/integration: Mixes valid shorthand and invalid longhand branch.  
Risks/study notes: Useful to verify per-branch independent validation.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-invalid-dict.out`
Purpose: Empty stdout for rejection.  
Symbols/deps/integration: Harness expected output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-nested.err`
Purpose: Error fixture banning alternate-as-branch-type nesting.  
Symbols/deps/integration: Semantic restriction on branch type categories.  
Risks/study notes: Prevents complex/ambiguous variant composition.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-nested.json`
Purpose: Negative nested alternate example (`Alt2` branch uses `Alt1`).  
Symbols/deps/integration: Two alternates chained.  
Risks/study notes: Documents explicit non-support for nested alternates.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-nested.out`
Purpose: Empty stdout for semantic failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-unknown.err`
Purpose: Error fixture for unknown branch type reference.  
Symbols/deps/integration: Type-resolution path in alternate branches.  
Risks/study notes: Ensures missing symbols are diagnosed with branch context.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-unknown.json`
Purpose: Negative alternate referencing `MissingType`.  
Symbols/deps/integration: Includes one valid branch for contrast.  
Risks/study notes: Helps regression of symbol table lookup.

### `sources/virtualization-containers/qemu/tests/qapi-schema/alternate-unknown.out`
Purpose: Empty stdout on failure.  
Symbols/deps/integration: Test harness diff target.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-alternate.err`
Purpose: Error for command `data` being alternate type without boxing support.  
Symbols/deps/integration: Command argument type policy check.  
Risks/study notes: Keeps command argument encoding predictable.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-alternate.json`
Purpose: Negative test: define `Alt`, use as command args.  
Symbols/deps/integration: Exercises command argument admissible-type matrix.  
Risks/study notes: Clarifies alternates are disallowed for raw command `data`.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-alternate.out`
Purpose: Empty stdout for argument-type rejection.  
Symbols/deps/integration: Failure fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-any.err`
Purpose: Error fixture banning built-in `any` as command `data` type.  
Symbols/deps/integration: Command argument semantic validator.  
Risks/study notes: Avoids overly permissive QMP surface.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-any.json`
Purpose: Minimal command with invalid `data: any`.  
Symbols/deps/integration: Direct negative case.  
Risks/study notes: Distinct from member-level `any` usage.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-any.out`
Purpose: Empty stdout for rejected command definition.  
Symbols/deps/integration: Reference output file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-array-empty.err`
Purpose: Error for malformed array type declaration in command args.  
Symbols/deps/integration: Array type parser requires single type name.  
Risks/study notes: Protects against malformed list syntax.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-array-empty.json`
Purpose: Negative schema with empty list type in member declaration.  
Symbols/deps/integration: Command `oops` arg member `empty: []`.  
Risks/study notes: Good low-level type-expression validation case.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-array-empty.out`
Purpose: Empty stdout on failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-array-unknown.err`
Purpose: Error for unknown element type inside array arg.  
Symbols/deps/integration: Type resolution for list element names.  
Risks/study notes: Prevents latent unknown type generation.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-array-unknown.json`
Purpose: Negative command arg list type `NoSuchType`.  
Symbols/deps/integration: Checks unknown-type diagnostics in nested contexts.  
Risks/study notes: Complements non-array unknown tests.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-array-unknown.out`
Purpose: Empty stdout failure baseline.  
Symbols/deps/integration: Diff input for harness.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-bad-boxed.err`
Purpose: Error fixture for invalid `boxed` flag value (`false` only absence/true semantics).  
Symbols/deps/integration: Command flag validation path.  
Risks/study notes: Enforces binary feature toggles as presence semantics.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-bad-boxed.json`
Purpose: Negative command with `boxed: false`.  
Symbols/deps/integration: Minimal flag misuse case.  
Risks/study notes: Distinguishes between unsupported value and missing key.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-bad-boxed.out`
Purpose: Empty stdout for invalid flag test.  
Symbols/deps/integration: Failure fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-boxed-anon.err`
Purpose: Error fixture: boxed commands require named type in `data`.  
Symbols/deps/integration: Command arg representation rule.  
Risks/study notes: Prevents anonymous inline object with boxed wire encoding.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-boxed-anon.json`
Purpose: Negative test using inline object with `boxed: true`.  
Symbols/deps/integration: Validator expects type-name string for boxed mode.  
Risks/study notes: Helps maintain explicit reusable schema types.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-boxed-anon.out`
Purpose: Empty stdout expected for rejected input.  
Symbols/deps/integration: Harness artifact.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-boxed-string.err`
Purpose: Error fixture: boxed `data` cannot be built-in scalar type.  
Symbols/deps/integration: Command argument type restrictions in boxed mode.  
Risks/study notes: Enforces complex object payload for boxed args.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-boxed-string.json`
Purpose: Negative boxed command using `str`.  
Symbols/deps/integration: Minimal invalid-type case.  
Risks/study notes: Clarifies boxed is not “any named type”.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-boxed-string.out`
Purpose: Empty stdout for failure.  
Symbols/deps/integration: Reference fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-if-implicit.err`
Purpose: Error for conditional command members in unboxed implicit args object.  
Symbols/deps/integration: Rule requires `boxed: true` when command arguments use member `if`.  
Risks/study notes: Prevents incompatible generated visitor signatures.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-if-implicit.json`
Purpose: Negative command with inline `data` member carrying `if`.  
Symbols/deps/integration: Triggers conditional-args gating check.  
Risks/study notes: Important for config-dependent API shape.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-if-implicit.out`
Purpose: Empty stdout due semantic rejection.  
Symbols/deps/integration: Companion failure output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-if-unboxed.err`
Purpose: Error for conditional members via named arg struct used by unboxed command.  
Symbols/deps/integration: Same boxed requirement, but through type indirection.  
Risks/study notes: Ensures transitive enforcement.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-if-unboxed.json`
Purpose: Negative two-expression case (`TestIfCmdArgs` + command without boxed).  
Symbols/deps/integration: Validates dereferenced member metadata rules.  
Risks/study notes: Catches non-obvious config condition leaks.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-if-unboxed.out`
Purpose: Empty stdout on failure.  
Symbols/deps/integration: Harness fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-int.err`
Purpose: Error fixture disallowing scalar built-in `int` as command `data`.  
Symbols/deps/integration: Command argument type-policy validator.  
Risks/study notes: Distinguishes command payload object vs scalar.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-int.json`
Purpose: Minimal negative command `data: int`.  
Symbols/deps/integration: Simple invalid data type case.  
Risks/study notes: Helps keep command wire format uniform.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-int.out`
Purpose: Empty stdout for rejection.  
Symbols/deps/integration: Standard failure output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-invalid.err`
Purpose: Error fixture for wrong primitive (`false`) in command `data`.  
Symbols/deps/integration: `data` shape must be object or type name string.  
Risks/study notes: Parser-level type strictness.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-invalid.json`
Purpose: Negative command with boolean `data`.  
Symbols/deps/integration: Type guard path.  
Risks/study notes: Ensures no implicit coercion.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-invalid.out`
Purpose: Empty stdout failure fixture.  
Symbols/deps/integration: Harness input.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-member-array-bad.err`
Purpose: Error fixture for malformed member array type syntax in command args.  
Symbols/deps/integration: Array type entry must be single type-name string.  
Risks/study notes: Defends against nested inline types in list declaration.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-member-array-bad.json`
Purpose: Negative `data.member` list containing dict instead of type name.  
Symbols/deps/integration: Member-level type parser validation.  
Risks/study notes: Differentiates longhand metadata dict from type expression.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-member-array-bad.out`
Purpose: Empty stdout on failure.  
Symbols/deps/integration: Reference fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-member-case.err`
Purpose: Error fixture for invalid uppercase arg member name.  
Symbols/deps/integration: Naming-policy enforcement in command arg objects.  
Risks/study notes: Prevents C name mangling issues and style drift.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-member-case.json`
Purpose: Negative command with member `Arg`.  
Symbols/deps/integration: Uses command not in whitelist to ensure failure.  
Risks/study notes: Useful when adjusting naming exception logic.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-member-case.out`
Purpose: Empty stdout for naming failure.  
Symbols/deps/integration: Harness diff file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-member-unknown.err`
Purpose: Error fixture for unknown type in command parameter.  
Symbols/deps/integration: Symbol resolution in `data` member types.  
Risks/study notes: Ensures meaningful parameter-scoped diagnostics.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-member-unknown.json`
Purpose: Negative command with `member: NoSuchType`.  
Symbols/deps/integration: Straight unresolved-symbol case.  
Risks/study notes: Supports typo detection behavior.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-member-unknown.out`
Purpose: Empty stdout on failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-union.err`
Purpose: Error fixture that unboxed command args cannot be union type.  
Symbols/deps/integration: Requires `boxed: true` for union command `data`.  
Risks/study notes: Protects visitor/codegen assumptions for argument flattening.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-union.json`
Purpose: Negative scenario defining proper union then using as unboxed args.  
Symbols/deps/integration: Includes `Enum`, `Case1`, `Case2`, `Uni`, `oops` command.  
Risks/study notes: Good integration-style rule test across multiple definitions.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-union.out`
Purpose: Empty stdout for semantic failure.  
Symbols/deps/integration: Regression artifact.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-unknown.err`
Purpose: Error for command `data` unknown top-level type.  
Symbols/deps/integration: Command-level type lookup.  
Risks/study notes: Complements member-level unknown checks.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-unknown.json`
Purpose: Negative command with `data: NoSuchType`.  
Symbols/deps/integration: Minimal unresolved type reference.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/args-unknown.out`
Purpose: Empty stdout failure fixture.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-base.err`
Purpose: Error fixture: struct `base` must be struct, not union.  
Symbols/deps/integration: Inheritance base-type validator.  
Risks/study notes: Prevents variant-bearing bases that complicate object layout.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-base.json`
Purpose: Negative multi-definition schema culminating in invalid struct base `Union`.  
Symbols/deps/integration: Builds enum/struct/union prerequisites, then bad struct.  
Risks/study notes: Strong integration test for base-type classification.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-base.out`
Purpose: Empty stdout for failure.  
Symbols/deps/integration: Standard negative fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-data.err`
Purpose: Error fixture for invalid command `data` as list.  
Symbols/deps/integration: Enforces object-or-type-name contract.  
Risks/study notes: Basic AST schema correctness.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-data.json`
Purpose: Negative command with empty array `data`.  
Symbols/deps/integration: Tests semantic type-shape rejection.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-data.out`
Purpose: Empty stdout on failure.  
Symbols/deps/integration: Companion file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-ident.err`
Purpose: Error fixture for invalid type identifier (`*oops`).  
Symbols/deps/integration: Name lexer/validator for struct names.  
Risks/study notes: Prevents invalid C/QMP identifiers entering generation.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-ident.json`
Purpose: Negative schema with invalid struct name.  
Symbols/deps/integration: Minimal object definition.  
Risks/study notes: Good first-line syntax-semantics gate.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-ident.out`
Purpose: Empty stdout failure fixture.  
Symbols/deps/integration: Harness output reference.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-if-all.err`
Purpose: Error fixture for malformed conditional object (`all` must be array).  
Symbols/deps/integration: `if` grammar validator.  
Risks/study notes: Prevents misinterpreted condition trees.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-if-all.json`
Purpose: Negative struct with `if: {all: 'ALL'}`.  
Symbols/deps/integration: Tests conditional parser type checks.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-if-all.out`
Purpose: Empty stdout due invalid condition shape.  
Symbols/deps/integration: Companion artifact.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-if-empty-list.err`
Purpose: Error fixture for useless empty `if` list.  
Symbols/deps/integration: Semantic validation beyond syntax.  
Risks/study notes: Rejects dead/no-op condition declarations.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-if-empty-list.json`
Purpose: Negative case with `if: {all: []}`.  
Symbols/deps/integration: Condition expression quality rule.  
Risks/study notes: Useful edge case for optimizer/normalizer changes.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-if-empty-list.out`
Purpose: Empty stdout for failure.  
Symbols/deps/integration: Fixture output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-if-empty.err`
Purpose: Error fixture for empty string condition identifier.  
Symbols/deps/integration: `if` identifier validation.  
Risks/study notes: Guards parser acceptance of blank tokens.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-if-empty.json`
Purpose: Negative struct with `if: ''`.  
Symbols/deps/integration: Condition validator path.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-if-empty.out`
Purpose: Empty stdout for failed schema.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-if-key.err`
Purpose: Error fixture for unknown key in conditional object.  
Symbols/deps/integration: Allowed keys are `all/any/not`; enforced centrally.  
Risks/study notes: Prevents typos silently changing behavior.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-if-key.json`
Purpose: Negative struct using `if: {value: ...}`.  
Symbols/deps/integration: Unknown-key validation test.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-if-key.out`
Purpose: Empty stdout for rejection.  
Symbols/deps/integration: Failure fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-if-keys.err`
Purpose: Error for conflicting keys in one `if` object.  
Symbols/deps/integration: Condition object must represent one combinator node.  
Risks/study notes: Enforces unambiguous boolean AST.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-if-keys.json`
Purpose: Negative struct with both `any` and `all`.  
Symbols/deps/integration: Condition conflict checker.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-if-keys.out`
Purpose: Empty stdout on semantic failure.  
Symbols/deps/integration: Companion file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-if-list.err`
Purpose: Error fixture for invalid element in `if` list (`' '`).  
Symbols/deps/integration: Per-element identifier validation in condition lists.  
Risks/study notes: Ensures robust parse of complex condition expressions.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-if-list.json`
Purpose: Negative list condition with one valid and one invalid token.  
Symbols/deps/integration: Tests partial-list error reporting.  
Risks/study notes: Useful diagnostic-quality regression.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-if-list.out`
Purpose: Empty stdout for failure case.  
Symbols/deps/integration: Harness output fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-if-not.err`
Purpose: Error fixture for invalid `not` operand (empty string).  
Symbols/deps/integration: Unary condition operand validation.  
Risks/study notes: Preserves strict condition grammar.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-if-not.json`
Purpose: Negative condition `if: {not: ''}`.  
Symbols/deps/integration: `not` branch parser path.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-if-not.out`
Purpose: Empty stdout for rejection.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-if.err`
Purpose: Error fixture for invalid `if` type (array instead of string/object).  
Symbols/deps/integration: Top-level condition type gate.  
Risks/study notes: Prevents accidental JSON-like but unsupported forms.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-if.json`
Purpose: Negative struct with `if: ['TEST_IF_STRUCT']`.  
Symbols/deps/integration: Condition parser validation.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-if.out`
Purpose: Empty stdout on failure.  
Symbols/deps/integration: Failure output reference.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-type-bool.err`
Purpose: Parser/shape error for metatype key value not string (`struct: true`).  
Symbols/deps/integration: Expression meta-key value validation.  
Risks/study notes: Basic schema-language grammar guard.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-type-bool.json`
Purpose: Negative expression with boolean metatype name.  
Symbols/deps/integration: Parser fails before semantic model build.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-type-bool.out`
Purpose: Empty stdout for parser failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-type-dict.err`
Purpose: Error fixture where metatype name is object (`command: {}`).  
Symbols/deps/integration: Same meta-name type-check family.  
Risks/study notes: Ensures strict string-only symbol names.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-type-dict.json`
Purpose: Minimal invalid metatype value test.  
Symbols/deps/integration: Parser/validator path.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-type-dict.out`
Purpose: Empty stdout for failure.  
Symbols/deps/integration: Harness artifact.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-type-int.err`
Purpose: Lexer/parser error fixture (`stray '123'`) for numeric metatype value.  
Symbols/deps/integration: Exposes current parser limitation (comment notes future improvement).  
Risks/study notes: Diagnostic may change if integer literals become first-class tokens.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-type-int.json`
Purpose: Negative test with `struct: 123`.  
Symbols/deps/integration: Captures current behavior and FIXME intent.  
Risks/study notes: Keep in mind expected err text is parser-version sensitive.

### `sources/virtualization-containers/qemu/tests/qapi-schema/bad-type-int.out`
Purpose: Empty stdout on parse failure.  
Symbols/deps/integration: Companion file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/base-cycle-direct.err`
Purpose: Error fixture for direct inheritance cycle.  
Symbols/deps/integration: Object graph cycle detection (`Loopy` base `Loopy`).  
Risks/study notes: Critical to avoid infinite recursion in visitors/codegen.

### `sources/virtualization-containers/qemu/tests/qapi-schema/base-cycle-direct.json`
Purpose: Minimal direct cycle input.  
Symbols/deps/integration: Single struct with self-base.  
Risks/study notes: Baseline for cycle checks.

### `sources/virtualization-containers/qemu/tests/qapi-schema/base-cycle-direct.out`
Purpose: Empty stdout due semantic failure.  
Symbols/deps/integration: Failure fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/base-cycle-indirect.err`
Purpose: Error fixture for indirect inheritance cycle.  
Symbols/deps/integration: Multi-node cycle detection across `Base1`/`Base2`.  
Risks/study notes: Ensures DFS/graph detection handles non-trivial loops.

### `sources/virtualization-containers/qemu/tests/qapi-schema/base-cycle-indirect.json`
Purpose: Two-struct cyclic base references.  
Symbols/deps/integration: Indirect cycle scenario.  
Risks/study notes: Regression for topological ordering logic.

### `sources/virtualization-containers/qemu/tests/qapi-schema/base-cycle-indirect.out`
Purpose: Empty stdout for cycle failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/command-int.err`
Purpose: Error fixture for command name colliding with built-in type name `int`.  
Symbols/deps/integration: Global namespace collision checks across types/commands.  
Risks/study notes: Prevents generator symbol ambiguity.

### `sources/virtualization-containers/qemu/tests/qapi-schema/command-int.json`
Purpose: Negative command naming test.  
Symbols/deps/integration: Command named `int`.  
Risks/study notes: Ensures unified symbol table constraints.

### `sources/virtualization-containers/qemu/tests/qapi-schema/command-int.out`
Purpose: Empty stdout for rejected definition.  
Symbols/deps/integration: Standard failure fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/comments.err`
Purpose: No-error fixture confirming comments parse cleanly.  
Symbols/deps/integration: Lexer comment handling (unindented, inline, indented).  
Risks/study notes: Guards against regressions in comment stripping.

### `sources/virtualization-containers/qemu/tests/qapi-schema/comments.json`
Purpose: Positive schema demonstrating legal comment placements.  
Symbols/deps/integration: Defines enum `Status`; includes inline and standalone comments.  
Risks/study notes: Useful for parser readability/stability tests.

### `sources/virtualization-containers/qemu/tests/qapi-schema/comments.out`
Purpose: Golden dump for comment-tolerant parse.  
Symbols/deps/integration: Shows comments are non-semantic; only enum appears.  
Risks/study notes: Formatting changes in visitor output affect this file.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-alternate-member.err`
Purpose: Doc-validation error for documenting nonexistent alternate members.  
Symbols/deps/integration: Documentation cross-check between comment args and schema branches.  
Risks/study notes: Keeps API docs synchronized with schema definitions.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-alternate-member.json`
Purpose: Negative doc block with extra `@aa/@bb` for alternate `AorB`.  
Symbols/deps/integration: Exercises doc parser + symbol member binding.  
Risks/study notes: Good test for stale docs detection.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-alternate-member.out`
Purpose: Empty stdout since doc validation fails.  
Symbols/deps/integration: Failure fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-boxed-command-arg.err`
Purpose: Error fixture for documenting boxed command args directly under command symbol.  
Symbols/deps/integration: Doc rules: boxed command args belong to boxed type docs, not command arg list.  
Risks/study notes: Prevents duplicate/misplaced generated manual content.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-boxed-command-arg.json`
Purpose: Negative doc case with `@a` under `@cmd-boxed`.  
Symbols/deps/integration: Defines `Args` struct + boxed command using it.  
Risks/study notes: Captures subtle doc semantics of boxed commands.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-boxed-command-arg.out`
Purpose: Empty stdout for doc validation failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-command-arg.err`
Purpose: Error fixture for undocumented/extra command arg references in docs.  
Symbols/deps/integration: Checks doc args against command `data` members.  
Risks/study notes: Maintains doc-schema consistency.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-command-arg.json`
Purpose: Negative command doc with extra `@b`.  
Symbols/deps/integration: Simple `foo` command with only `a`.  
Risks/study notes: Useful for CI enforcement when args change.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-command-arg.out`
Purpose: Empty stdout due doc mismatch failure.  
Symbols/deps/integration: Harness artifact.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-enum-member.err`
Purpose: Error for doc member not present in enum.  
Symbols/deps/integration: Enum doc/member reconciliation.  
Risks/study notes: Prevents stale docs after enum edits.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-enum-member.json`
Purpose: Negative enum docs include nonexistent `@a`.  
Symbols/deps/integration: Enum `Foo` has only `b`.  
Risks/study notes: Straightforward doc integrity case.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-enum-member.out`
Purpose: Empty stdout on doc error.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-event-arg.err`
Purpose: Error fixture for documenting event arg that event lacks.  
Symbols/deps/integration: Event doc/member validation.  
Risks/study notes: Keeps event manuals accurate.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-event-arg.json`
Purpose: Negative doc block with `@a` for no-arg event `FOO`.  
Symbols/deps/integration: Doc parser + event schema bind.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-event-arg.out`
Purpose: Empty stdout for doc mismatch.  
Symbols/deps/integration: Failure fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-feature.err`
Purpose: Error fixture for documenting nonexistent feature.  
Symbols/deps/integration: Feature doc cross-check logic.  
Risks/study notes: Prevents drift between feature tags and docs.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-feature.json`
Purpose: Negative command docs list feature `a` but command has none.  
Symbols/deps/integration: Tests `Features:` doc section validator.  
Risks/study notes: Important with growing feature-gated APIs.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-feature.out`
Purpose: Empty stdout due doc error.  
Symbols/deps/integration: Harness baseline.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-indent.err`
Purpose: Parser error fixture for inconsistent doc indentation.  
Symbols/deps/integration: Doc-comment lexer indentation rules (>=2 spaces continuation).  
Risks/study notes: Formatting strictness may frustrate contributors but ensures parse determinism.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-indent.json`
Purpose: Negative doc example with bad continuation indentation.  
Symbols/deps/integration: Command doc for `foo`.  
Risks/study notes: Good authoring guideline reference.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-indent.out`
Purpose: Empty stdout for malformed docs.  
Symbols/deps/integration: Companion file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-space-between-sentences.err`
Purpose: Style-enforcement error requiring two spaces between sentences in docs.  
Symbols/deps/integration: Doc linter pass.  
Risks/study notes: This is policy-heavy; changes in style rules will churn fixtures.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-space-between-sentences.json`
Purpose: Negative style doc with single-space sentence separation.  
Symbols/deps/integration: Command `foo` doc-only focus.  
Risks/study notes: Rare semantic impact, mostly documentation consistency.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-space-between-sentences.out`
Purpose: Empty stdout due style lint failure.  
Symbols/deps/integration: Failure fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-symbol.err`
Purpose: Error for doc symbol mismatch (`@food` before command `foo`).  
Symbols/deps/integration: Symbol-to-next-definition binding check.  
Risks/study notes: Prevents accidental misattachment of docs.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-symbol.json`
Purpose: Negative mismatched doc symbol case.  
Symbols/deps/integration: One command expression.  
Risks/study notes: Important when renaming symbols.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-symbol.out`
Purpose: Empty stdout for doc-definition mismatch.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-union-member.err`
Purpose: Error fixture for documenting nonexistent union members.  
Symbols/deps/integration: Union doc cross-check against branch names.  
Risks/study notes: Maintains correctness for complex variant docs.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-union-member.json`
Purpose: Negative union docs (`@a/@b`) when union branch is `nothing`.  
Symbols/deps/integration: Includes supporting base/enum/empty struct types.  
Risks/study notes: Integration-heavy doc validation case.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-bad-union-member.out`
Purpose: Empty stdout due doc mismatch.  
Symbols/deps/integration: Failure fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-before-include.err`
Purpose: Error when definition doc is separated from definition by include directive.  
Symbols/deps/integration: Doc adjacency rule.  
Risks/study notes: Ensures deterministic doc association in multi-file schemas.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-before-include.json`
Purpose: Negative doc placement with intermediate include.  
Symbols/deps/integration: `@foo` doc then include then struct `foo`.  
Risks/study notes: Useful when modularizing schemas.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-before-include.out`
Purpose: Empty stdout for adjacency violation.  
Symbols/deps/integration: Companion artifact.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-before-pragma.err`
Purpose: Error for doc not directly followed by definition due pragma expression.  
Symbols/deps/integration: Same doc adjacency rules as include case.  
Risks/study notes: Prevents ambiguous doc ownership.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-before-pragma.json`
Purpose: Negative placement with `pragma` in between doc and struct.  
Symbols/deps/integration: Tests non-defining expressions barrier.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-before-pragma.out`
Purpose: Empty stdout for failure.  
Symbols/deps/integration: Fixture file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-duplicate-features.err`
Purpose: Error fixture for duplicate `Features:` header in one doc block.  
Symbols/deps/integration: Doc section parser uniqueness checks.  
Risks/study notes: Prevents ambiguous feature descriptions.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-duplicate-features.json`
Purpose: Negative doc format with repeated features section.  
Symbols/deps/integration: Command `foo` with one feature.  
Risks/study notes: Guards parser state machine robustness.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-duplicate-features.out`
Purpose: Empty stdout due doc syntax failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-duplicated-arg.err`
Purpose: Error for duplicate argument name in doc comments.  
Symbols/deps/integration: Doc arg table uniqueness enforcement.  
Risks/study notes: Avoids overwritten descriptions.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-duplicated-arg.json`
Purpose: Minimal malformed doc block with repeated `@a`.  
Symbols/deps/integration: Pure doc parser test; no expression required.  
Risks/study notes: Tightens authoring correctness.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-duplicated-arg.out`
Purpose: Empty stdout for doc parsing error.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-duplicated-return.err`
Purpose: Error for repeated `Returns` section.  
Symbols/deps/integration: Tagged section uniqueness check.  
Risks/study notes: Prevents conflicting contract documentation.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-duplicated-return.json`
Purpose: Minimal malformed doc block with duplicate returns.  
Symbols/deps/integration: Doc parser test.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-duplicated-return.out`
Purpose: Empty stdout on doc syntax failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-duplicated-since.err`
Purpose: Error for duplicate `Since` section.  
Symbols/deps/integration: Section cardinality validation.  
Risks/study notes: Ensures version metadata unambiguous.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-duplicated-since.json`
Purpose: Malformed doc with two Since tags.  
Symbols/deps/integration: Doc parser regression case.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-duplicated-since.out`
Purpose: Empty stdout on parsing failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-empty-arg.err`
Purpose: Error fixture for invalid empty arg name `@:`.  
Symbols/deps/integration: Doc symbol/arg lexer validation.  
Risks/study notes: Prevents malformed doc keys.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-empty-arg.json`
Purpose: Minimal invalid doc argument marker test.  
Symbols/deps/integration: Pure doc parser path.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-empty-arg.out`
Purpose: Empty stdout due doc parse failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-empty-features.err`
Purpose: Error when `Features:` is not followed by feature entries.  
Symbols/deps/integration: Doc section content expectations.  
Risks/study notes: Ensures feature docs are actionable.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-empty-features.json`
Purpose: Negative doc structure with empty features section.  
Symbols/deps/integration: Command `foo` expression included.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-empty-features.out`
Purpose: Empty stdout for doc validation failure.  
Symbols/deps/integration: Failure fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-empty-section.err`
Purpose: Error for tagged section (`Errors:`) with no text.  
Symbols/deps/integration: Doc parser content non-empty rule.  
Risks/study notes: Prevents meaningless section headings.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-empty-section.json`
Purpose: Negative command doc with empty `Errors:` section.  
Symbols/deps/integration: Tests section body enforcement.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-empty-section.out`
Purpose: Empty stdout due doc parse error.  
Symbols/deps/integration: Companion file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-empty-symbol.err`
Purpose: Error for empty documentation symbol marker `@:`.  
Symbols/deps/integration: Start-of-doc symbol parsing validation.  
Risks/study notes: Guards malformed heading parse.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-empty-symbol.json`
Purpose: Minimal invalid doc-symbol block.  
Symbols/deps/integration: Pure doc lexer/parser test.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-empty-symbol.out`
Purpose: Empty stdout for parse failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-good.err`
Purpose: No-error fixture for comprehensive valid documentation schema.  
Symbols/deps/integration: End-to-end doc parser/validator should succeed.  
Risks/study notes: Core positive baseline for documentation pipeline.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-good.json`
Purpose: Large positive stress test for doc syntax, sections, symbols, features, conditionals, boxed/unboxed commands/events.  
Symbols/deps/integration: Uses `pragma doc-required`, freeform docs, symbol docs (`Enum`, `Base`, `Object`, `cmd`), conditional expressions, features, qmp-example blocks. Drives both schema frontend and Sphinx doc generation tests.  
Risks/study notes: High coupling to parser and formatting rules; edits often cascade to `.out` and `.txt` golden outputs.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-good.out`
Purpose: Golden frontend textual dump for `doc-good.json`, including schema AST and parsed doc sections.  
Symbols/deps/integration: Produced by `QAPISchemaTestVisitor` + `schema.docs` iteration in `test-qapi.py`.  
Risks/study notes: Very sensitive to visitor formatting and doc normalization behavior.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-good.rst`
Purpose: Minimal Sphinx driver document invoking `.. qapi-doc::` for `doc-good.json`.  
Symbols/deps/integration: Used by Meson custom target to render plain text docs for regression diffing.  
Risks/study notes: If Sphinx directive behavior changes, downstream `.txt` expectations may drift.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-good.txt`
Purpose: Golden plain-text Sphinx output for QAPI docs from `doc-good.rst/json`.  
Symbols/deps/integration: Compared (after CR stripping) by Meson `diff -u` test target.  
Risks/study notes: Dependent on Sphinx output stability; comments in Meson acknowledge potential version sensitivity.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-interleaved-section.err`
Purpose: Error fixture for illegal interleaving of arg docs after tagged sections.  
Symbols/deps/integration: Doc state-machine ordering constraints (args before sections).  
Risks/study notes: Protects parser determinism and readable output structure.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-interleaved-section.json`
Purpose: Negative doc ordering case around `TODO` and later `@foobar`.  
Symbols/deps/integration: Struct `TestStruct` with two members.  
Risks/study notes: Useful for contributors writing long docs.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-interleaved-section.out`
Purpose: Empty stdout due doc syntax violation.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-invalid-end.err`
Purpose: Error for doc comment not properly terminated with `##`.  
Symbols/deps/integration: Doc lexer block boundary validation.  
Risks/study notes: Prevents accidental capture of subsequent schema lines.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-invalid-end.json`
Purpose: Unterminated documentation block sample.  
Symbols/deps/integration: Pure parser robustness case.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-invalid-end.out`
Purpose: Empty stdout due parse failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-invalid-end2.err`
Purpose: Error fixture for junk trailing text on doc terminator line.  
Symbols/deps/integration: Strict `##` termination syntax.  
Risks/study notes: Enforces unambiguous delimiter semantics.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-invalid-end2.json`
Purpose: Negative example with `## invalid`.  
Symbols/deps/integration: Doc lexer test.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-invalid-end2.out`
Purpose: Empty stdout on parse failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-invalid-return.err`
Purpose: Error fixture banning `Returns` section on non-command symbol (event).  
Symbols/deps/integration: Doc semantic validation by symbol kind.  
Risks/study notes: Keeps docs semantically meaningful.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-invalid-return.json`
Purpose: Negative event doc containing `Returns`.  
Symbols/deps/integration: Event `FOO` with invalid section.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-invalid-return.out`
Purpose: Empty stdout due doc semantic error.  
Symbols/deps/integration: Harness artifact.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-invalid-return2.err`
Purpose: Error for command docs having `Returns` when command defines no return type.  
Symbols/deps/integration: Doc-schema cross-check for return contract.  
Risks/study notes: Prevents misleading docs.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-invalid-return2.json`
Purpose: Negative command doc with return text but no `returns` in schema.  
Symbols/deps/integration: Command `foo`.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-invalid-return2.out`
Purpose: Empty stdout for semantic mismatch.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-invalid-section.err`
Purpose: Error fixture for forbidden tagged section syntax in freeform docs (`@note:`).  
Symbols/deps/integration: Distinguishes freeform vs symbol documentation grammar.  
Risks/study notes: Avoids accidental parsing of freeform as structured doc.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-invalid-section.json`
Purpose: Negative freeform doc with section-like tag.  
Symbols/deps/integration: Doc parser mode checking.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-invalid-section.out`
Purpose: Empty stdout due doc syntax violation.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-invalid-start.err`
Purpose: Error for junk after opening `##` line in doc block.  
Symbols/deps/integration: Strict comment start syntax.  
Risks/study notes: Prevents malformed heading detection.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-invalid-start.json`
Purpose: Negative start delimiter format sample.  
Symbols/deps/integration: Lexer test for doc opening.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-invalid-start.out`
Purpose: Empty stdout for parser error.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-long-line.err`
Purpose: Style-lint error for docs longer than 70 chars.  
Symbols/deps/integration: Documentation line-length enforcement.  
Risks/study notes: Policy-driven; likely to churn if style rules change.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-long-line.json`
Purpose: Negative style test with exactly 71-char doc line.  
Symbols/deps/integration: Command `foo` minimal expression.  
Risks/study notes: Handy boundary-condition check.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-long-line.out`
Purpose: Empty stdout due style failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-missing-colon.err`
Purpose: Error for symbol header missing trailing colon.  
Symbols/deps/integration: Doc symbol declaration grammar.  
Risks/study notes: Prevents ambiguous heading parsing.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-missing-colon.json`
Purpose: Negative doc heading `@missing-colon` without `:`.  
Symbols/deps/integration: Doc parser strictness test.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-missing-colon.out`
Purpose: Empty stdout for doc parse failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-missing-expr.err`
Purpose: Error when symbol doc block is not followed by actual definition.  
Symbols/deps/integration: Doc-to-expression adjacency/consumption validator.  
Risks/study notes: Prevents orphaned API docs.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-missing-expr.json`
Purpose: Minimal orphaned `@bar:` doc block.  
Symbols/deps/integration: No subsequent schema expression.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-missing-expr.out`
Purpose: Empty stdout for doc association failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-missing-space.err`
Purpose: Error for missing space after `#` in doc line.  
Symbols/deps/integration: Doc line tokenization requirements.  
Risks/study notes: Strict formatting but aids parser simplicity.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-missing-space.json`
Purpose: Negative doc sample with `#wef`.  
Symbols/deps/integration: Doc lexer behavior test.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-missing-space.out`
Purpose: Empty stdout due doc lexing error.  
Symbols/deps/integration: Companion file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-missing.err`
Purpose: Error fixture for missing required docs under `doc-required` pragma.  
Symbols/deps/integration: Global doc policy enforcement.  
Risks/study notes: Supports documentation coverage guarantees.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-missing.json`
Purpose: Negative schema enabling `doc-required` then defining undocumented command.  
Symbols/deps/integration: `pragma` + command expression interplay.  
Risks/study notes: Essential for doc completeness CI.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-missing.out`
Purpose: Empty stdout due required-doc violation.  
Symbols/deps/integration: Failure fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-no-symbol.err`
Purpose: Error for definition doc block without `@symbol:` header.  
Symbols/deps/integration: Structured definition docs require explicit symbol marker.  
Risks/study notes: Prevents accidental freeform/definition confusion.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-no-symbol.json`
Purpose: Negative doc block `foo:` (missing `@`).  
Symbols/deps/integration: Command `foo` follows.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-no-symbol.out`
Purpose: Empty stdout for doc format error.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-undoc-feature.err`
Purpose: Error fixture for schema feature lacking doc entry when docs present.  
Symbols/deps/integration: Feature documentation completeness check.  
Risks/study notes: Keeps feature flags discoverable.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-undoc-feature.json`
Purpose: Negative command with features `undoc`/`doc` but docs only for `doc`.  
Symbols/deps/integration: `Features:` section validator.  
Risks/study notes: Valuable when adding new features.

### `sources/virtualization-containers/qemu/tests/qapi-schema/doc-undoc-feature.out`
Purpose: Empty stdout for doc completeness failure.  
Symbols/deps/integration: Failure artifact.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/double-type.err`
Purpose: Error fixture for expression containing multiple metatype keys.  
Symbols/deps/integration: Top-level expression must have exactly one of enum/struct/union/alternate/command/event.  
Risks/study notes: Fundamental schema-language constraint.

### `sources/virtualization-containers/qemu/tests/qapi-schema/double-type.json`
Purpose: Negative expression with both `command` and `struct`.  
Symbols/deps/integration: Ambiguous metatype case.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/double-type.out`
Purpose: Empty stdout for metatype ambiguity failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/duplicate-key.err`
Purpose: Parser error fixture for duplicate object key in one dict.  
Symbols/deps/integration: Lexer/parser duplicate-key detection.  
Risks/study notes: Prevents silent overwrites.

### `sources/virtualization-containers/qemu/tests/qapi-schema/duplicate-key.json`
Purpose: Minimal duplicate key input.  
Symbols/deps/integration: Non-schema-specific parser guard test.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/duplicate-key.out`
Purpose: Empty stdout due parse error.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/empty.err`
Purpose: No-error fixture for empty schema file.  
Symbols/deps/integration: Parser should allow empty input and still load built-ins.  
Risks/study notes: Baseline sanity test.

### `sources/virtualization-containers/qemu/tests/qapi-schema/empty.json`
Purpose: Empty test input file.  
Symbols/deps/integration: Used to verify default built-in module emission.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/empty.out`
Purpose: Golden output showing only built-in module/types and local module header.  
Symbols/deps/integration: Verifies startup schema state.  
Risks/study notes: Changes in built-in definitions require broad fixture updates.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-bad-member.err`
Purpose: Error fixture for non-string enum member entry.  
Symbols/deps/integration: Enum `data` item type validation.  
Risks/study notes: Rejects malformed enum declaration forms.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-bad-member.json`
Purpose: Negative enum with nested list member.  
Symbols/deps/integration: Parser/semantic check for enum member forms.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-bad-member.out`
Purpose: Empty stdout on semantic failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-bad-name.err`
Purpose: Error fixture for invalid enum value naming (escape/backslash).  
Symbols/deps/integration: Enum member identifier validator for C mapping safety.  
Risks/study notes: Comment notes escape rendering quirk in diagnostics.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-bad-name.json`
Purpose: Negative enum member name containing escaped backslash.  
Symbols/deps/integration: Name sanitization and error reporting edge case.  
Risks/study notes: Good target when fixing escaped-name diagnostics.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-bad-name.out`
Purpose: Empty stdout for naming failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-bad-prefix.err`
Purpose: Error fixture for invalid enum `prefix` type (must be string).  
Symbols/deps/integration: Enum optional property typing checks.  
Risks/study notes: Prefix impacts generated C identifiers.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-bad-prefix.json`
Purpose: Negative enum with list-valued `prefix`.  
Symbols/deps/integration: Property type validator.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-bad-prefix.out`
Purpose: Empty stdout due property type error.  
Symbols/deps/integration: Companion file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-clash-member.err`
Purpose: Error fixture for enum value collisions after C-name mangling (`one-two` vs `one_two`).  
Symbols/deps/integration: Collision detection aware of naming normalization.  
Risks/study notes: Critical for generated enum compile correctness.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-clash-member.json`
Purpose: Negative collision test using `member-name-exceptions` pragma.  
Symbols/deps/integration: Confirms exceptions do not disable collision safety.  
Risks/study notes: Regression guard for mangling algorithm changes.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-clash-member.out`
Purpose: Empty stdout on collision failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-dict-member-unknown.err`
Purpose: Error fixture for unknown key in enum member dict.  
Symbols/deps/integration: Allowed keys for dict-form enum member: `name/if/features`.  
Risks/study notes: Prevents silent ignored metadata.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-dict-member-unknown.json`
Purpose: Negative enum member dict includes `bad-key`.  
Symbols/deps/integration: Dict-form member validation path.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-dict-member-unknown.out`
Purpose: Empty stdout for key-validation failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-dict-no-name.err`
Purpose: Error fixture for dict-form enum member missing `name`.  
Symbols/deps/integration: Required-key enforcement in enum member longhand.  
Risks/study notes: Prevents incomplete member definitions.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-dict-no-name.json`
Purpose: Negative minimal `{}` member in enum `data`.  
Symbols/deps/integration: Required-field validator test.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-dict-no-name.out`
Purpose: Empty stdout on failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-if-invalid.err`
Purpose: Error fixture for malformed `if` object under enum member metadata.  
Symbols/deps/integration: Conditional validator inside enum member dict form.  
Risks/study notes: Ensures recursive condition checking.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-if-invalid.json`
Purpose: Negative enum with member `{name:bar, if:{val:foo}}`.  
Symbols/deps/integration: Unknown key in condition object.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-if-invalid.out`
Purpose: Empty stdout for semantic failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-int-member.err`
Purpose: Parser-level error fixture for integer enum member token.  
Symbols/deps/integration: Current parser reports stray token for numeric literal in list.  
Risks/study notes: Comment flags expected diagnostic improvement once integers are parsed differently.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-int-member.json`
Purpose: Negative enum using numeric member.  
Symbols/deps/integration: Edge case of literal handling.  
Risks/study notes: Diagnostic text may evolve with parser upgrades.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-int-member.out`
Purpose: Empty stdout due parse failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-member-case.err`
Purpose: Error fixture for uppercase enum member name outside whitelist.  
Symbols/deps/integration: Naming policy + pragma exception behavior.  
Risks/study notes: Protects consistent naming and C compatibility.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-member-case.json`
Purpose: Mixed case test with one whitelisted enum (`UuidInfo`) then failing enum.  
Symbols/deps/integration: Validates whitelist scoping and non-leakage.  
Risks/study notes: Good regression for pragma application boundaries.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-member-case.out`
Purpose: Empty stdout because second enum fails.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-missing-data.err`
Purpose: Error fixture for missing required enum `data` key.  
Symbols/deps/integration: Required-key validation for enum expressions.  
Risks/study notes: Basic schema completeness enforcement.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-missing-data.json`
Purpose: Negative enum declaration without members.  
Symbols/deps/integration: Minimal key omission case.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-missing-data.out`
Purpose: Empty stdout for required-key failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-wrong-data.err`
Purpose: Error fixture for enum `data` wrong type (object vs array).  
Symbols/deps/integration: Type validation of required field.  
Risks/study notes: Prevents downstream parser assumptions breakage.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-wrong-data.json`
Purpose: Negative enum with object-form `data`.  
Symbols/deps/integration: Field type checker path.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/enum-wrong-data.out`
Purpose: Empty stdout for failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/escape-outside-string.err`
Purpose: Parser error fixture for stray backslash outside string context.  
Symbols/deps/integration: Lexer escaping rules.  
Risks/study notes: Prevents malformed token streams.

### `sources/virtualization-containers/qemu/tests/qapi-schema/event-args-if-unboxed.err`
Purpose: Error fixture: unboxed event `data` members cannot have conditional `if`.  
Symbols/deps/integration: Event argument policy parallels command boxed rules.  
Risks/study notes: Ensures stable event payload layout.

### `sources/virtualization-containers/qemu/tests/qapi-schema/event-args-if-unboxed.json`
Purpose: Negative event with inline data member `bar` conditioned by `if`.  
Symbols/deps/integration: Conditional member semantics for events.  
Risks/study notes: Useful for feature-gated event design constraints.

### `sources/virtualization-containers/qemu/tests/qapi-schema/event-args-if-unboxed.out`
Purpose: Empty stdout on semantic failure.  
Symbols/deps/integration: Failure fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/event-boxed-empty.err`
Purpose: Error fixture requiring `data` when `boxed: true` on events.  
Symbols/deps/integration: Event flag consistency checks.  
Risks/study notes: Prevents nonsensical boxed events.

### `sources/virtualization-containers/qemu/tests/qapi-schema/event-boxed-empty.json`
Purpose: Negative boxed event without payload type.  
Symbols/deps/integration: Minimal invalid event flag use.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/event-boxed-empty.out`
Purpose: Empty stdout due validation failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/event-case.err`
Purpose: Error fixture enforcing event naming convention (uppercase, no `-`).  
Symbols/deps/integration: Event identifier naming rules.  
Risks/study notes: Keeps alignment with QMP event style and generated macros.

### `sources/virtualization-containers/qemu/tests/qapi-schema/event-case.json`
Purpose: Negative lowercase event name sample.  
Symbols/deps/integration: Single event expression.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/event-case.out`
Purpose: Empty stdout for naming failure.  
Symbols/deps/integration: Companion file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/event-member-invalid-dict.err`
Purpose: Error fixture for dict-form event member missing `type`.  
Symbols/deps/integration: Event member longhand schema validation.  
Risks/study notes: Distinguishes metadata dict from inline object type (unsupported).

### `sources/virtualization-containers/qemu/tests/qapi-schema/event-member-invalid-dict.json`
Purpose: Negative event data where member `a` uses inline object keys.  
Symbols/deps/integration: Clarifies longhand syntax requirements.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/event-member-invalid-dict.out`
Purpose: Empty stdout on validation failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/event-nest-struct.err`
Purpose: Error fixture for nested inline struct in event member type.  
Symbols/deps/integration: Event member type must be type name or array, not inline object in `type`.  
Risks/study notes: Prevents unsupported inline complex typing.

### `sources/virtualization-containers/qemu/tests/qapi-schema/event-nest-struct.json`
Purpose: Negative event with member `a: {type:{integer:int}}`.  
Symbols/deps/integration: Event argument type expression validator.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/event-nest-struct.out`
Purpose: Empty stdout due semantic rejection.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/features-bad-type.err`
Purpose: Error fixture for non-string feature list entry.  
Symbols/deps/integration: Feature entry type validation (string or dict with `name`).  
Risks/study notes: Prevents invalid feature metadata shapes.

### `sources/virtualization-containers/qemu/tests/qapi-schema/features-bad-type.json`
Purpose: Negative struct with feature entry as nested array.  
Symbols/deps/integration: Feature parser robustness.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/features-bad-type.out`
Purpose: Empty stdout for feature parsing failure.  
Symbols/deps/integration: Companion file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/features-deprecated-type.err`
Purpose: Error fixture: `deprecated` feature is unsupported on types.  
Symbols/deps/integration: Feature semantics differentiated by symbol kind.  
Risks/study notes: Policy enforcement for deprecation scope.

### `sources/virtualization-containers/qemu/tests/qapi-schema/features-deprecated-type.json`
Purpose: Negative type-level deprecated feature usage.  
Symbols/deps/integration: Struct `Foo` with `features:['deprecated']`.  
Risks/study notes: Important when extending feature taxonomy.

### `sources/virtualization-containers/qemu/tests/qapi-schema/features-deprecated-type.out`
Purpose: Empty stdout due semantic violation.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/features-duplicate-name.err`
Purpose: Error fixture for duplicate feature names on a symbol.  
Symbols/deps/integration: Feature list deduplication check.  
Risks/study notes: Prevents ambiguous conditional metadata merging.

### `sources/virtualization-containers/qemu/tests/qapi-schema/features-duplicate-name.json`
Purpose: Negative struct features `foo, bar, foo`.  
Symbols/deps/integration: Duplicate detection path.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/features-duplicate-name.out`
Purpose: Empty stdout on duplicate-feature failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/features-if-invalid.err`
Purpose: Error fixture for invalid feature `if` type (`false`).  
Symbols/deps/integration: Feature conditional parser requires string/object.  
Risks/study notes: Ensures consistent condition semantics across constructs.

### `sources/virtualization-containers/qemu/tests/qapi-schema/features-if-invalid.json`
Purpose: Negative conditional feature example.  
Symbols/deps/integration: Struct with longhand feature dict.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/features-if-invalid.out`
Purpose: Empty stdout for validation failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/features-missing-name.err`
Purpose: Error fixture for feature dict missing `name`.  
Symbols/deps/integration: Required-key validation in longhand features.  
Risks/study notes: Avoids unnamed feature entries.

### `sources/virtualization-containers/qemu/tests/qapi-schema/features-missing-name.json`
Purpose: Negative feature entry with only `if`.  
Symbols/deps/integration: Struct-level feature parser case.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/features-missing-name.out`
Purpose: Empty stdout due invalid feature entry.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/features-name-bad-type.err`
Purpose: Error for non-string `name` inside feature dict.  
Symbols/deps/integration: Feature name type validation.  
Risks/study notes: Preserves symbol consistency.

### `sources/virtualization-containers/qemu/tests/qapi-schema/features-name-bad-type.json`
Purpose: Negative feature with object-valued `name`.  
Symbols/deps/integration: Longhand feature schema check.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/features-name-bad-type.out`
Purpose: Empty stdout for failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/features-no-list.err`
Purpose: Error fixture for `features` not being array.  
Symbols/deps/integration: Field type validator.  
Risks/study notes: Prevents shorthand ambiguity.

### `sources/virtualization-containers/qemu/tests/qapi-schema/features-no-list.json`
Purpose: Negative struct with `features: 'bar'`.  
Symbols/deps/integration: Basic type check.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/features-no-list.out`
Purpose: Empty stdout due validation failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/features-too-many.err`
Purpose: Error fixture enforcing max feature count (64 total schema features incl specials).  
Symbols/deps/integration: Global/command feature budget validator.  
Risks/study notes: Hard limit may need adjustment if feature usage grows.

### `sources/virtualization-containers/qemu/tests/qapi-schema/features-too-many.json`
Purpose: Negative command with many features (`f00`..`f3e`).  
Symbols/deps/integration: Boundary/limit stress case.  
Risks/study notes: Good for overflow or bitset-size regressions.

### `sources/virtualization-containers/qemu/tests/qapi-schema/features-too-many.out`
Purpose: Empty stdout due feature-limit rejection.  
Symbols/deps/integration: Failure fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/features-unknown-key.err`
Purpose: Error fixture for unknown key in feature dict.  
Symbols/deps/integration: Allowed keys: `name`, `if`.  
Risks/study notes: Prevents silent metadata typos.

### `sources/virtualization-containers/qemu/tests/qapi-schema/features-unknown-key.json`
Purpose: Negative feature entry with extra `colour`.  
Symbols/deps/integration: Longhand feature key validation.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/features-unknown-key.out`
Purpose: Empty stdout on schema failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/funny-char.err`
Purpose: Parser error fixture for stray semicolon token.  
Symbols/deps/integration: Lexer token whitelist for schema language.  
Risks/study notes: Ensures schema grammar stays strict.

### `sources/virtualization-containers/qemu/tests/qapi-schema/funny-char.json`
Purpose: Negative enum with semicolon after list.  
Symbols/deps/integration: Syntax robustness test.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/funny-char.out`
Purpose: Empty stdout due parse error.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/funny-word.err`
Purpose: Parser error for unquoted key token (`command`).  
Symbols/deps/integration: Requires single-quoted strings for keys.  
Risks/study notes: Captures language’s Python-like quoting constraints.

### `sources/virtualization-containers/qemu/tests/qapi-schema/funny-word.json`
Purpose: Negative object with bareword key.  
Symbols/deps/integration: Syntax rule test.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/funny-word.out`
Purpose: Empty stdout due parse failure.  
Symbols/deps/integration: Companion file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/ident-with-escape.err`
Purpose: Parser error for unsupported `\u` escapes in identifiers/strings.  
Symbols/deps/integration: Escape handling supports limited set only.  
Risks/study notes: Encoding constraints are strict ASCII-oriented.

### `sources/virtualization-containers/qemu/tests/qapi-schema/ident-with-escape.json`
Purpose: Negative input using unicode escape sequences in keys/values.  
Symbols/deps/integration: Confirms escapes are not generalized JSON escapes.  
Risks/study notes: Important for downstream extension naming assumptions.

### `sources/virtualization-containers/qemu/tests/qapi-schema/ident-with-escape.out`
Purpose: Empty stdout for lexer rejection.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-before-err.err`
Purpose: Error propagation test when syntax error occurs after successful include.  
Symbols/deps/integration: Parser should report local error position post-include.  
Risks/study notes: Validates include stack handling with subsequent parsing.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-before-err.json`
Purpose: Include valid file then malformed command line.  
Symbols/deps/integration: Tests mixed include + syntax error flow.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-before-err.out`
Purpose: Empty stdout due parse failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-cycle-b.json`
Purpose: Intermediate file in include-cycle chain.  
Symbols/deps/integration: Includes `include-cycle-c.json`; used with cycle detector tests.  
Risks/study notes: Not standalone; context depends on root include file.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-cycle-c.json`
Purpose: Third file in include loop, points back to root.  
Symbols/deps/integration: Includes `include-cycle.json` to create cycle.  
Risks/study notes: Ensures multi-hop loop detection.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-cycle.err`
Purpose: Golden include stack trace for inclusion loop.  
Symbols/deps/integration: Demonstrates nested “In file included from …” context formatting.  
Risks/study notes: Error text and stack ordering are test-sensitive.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-cycle.json`
Purpose: Root file for include loop scenario.  
Symbols/deps/integration: Includes `include-cycle-b.json`.  
Risks/study notes: Used only with companion include files.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-cycle.out`
Purpose: Empty stdout due inclusion loop failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-extra-junk.err`
Purpose: Error fixture: include directive must be sole key in expression.  
Symbols/deps/integration: Directive-shape validator.  
Risks/study notes: Prevents ambiguous mixed directives/data.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-extra-junk.json`
Purpose: Negative include expression with extra `junk` member.  
Symbols/deps/integration: Include parsing rules.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-extra-junk.out`
Purpose: Empty stdout due directive validation failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-nested-err.err`
Purpose: Error fixture showing parse errors in included files are reported with include stack.  
Symbols/deps/integration: Include error propagation/path reporting.  
Risks/study notes: Critical for debugging large modular schemas.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-nested-err.json`
Purpose: Root file including malformed `missing-colon.json`.  
Symbols/deps/integration: Tests nested error location accuracy.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-nested-err.out`
Purpose: Empty stdout due parse failure in included file.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-no-file.err`
Purpose: Error fixture for missing include target file.  
Symbols/deps/integration: Include file I/O error handling.  
Risks/study notes: Path resolution and message text are platform-sensitive.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-no-file.json`
Purpose: Negative include pointing to nonexistent file.  
Symbols/deps/integration: File resolution check.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-no-file.out`
Purpose: Empty stdout due I/O failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-non-file.err`
Purpose: Error fixture for non-string include value.  
Symbols/deps/integration: Directive argument type validation.  
Risks/study notes: Prevents malformed include AST nodes.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-non-file.json`
Purpose: Negative include with object value `{}`.  
Symbols/deps/integration: Include parser type check.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-non-file.out`
Purpose: Empty stdout due validation failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-repetition-sub.json`
Purpose: Sub-file for repeated include behavior tests.  
Symbols/deps/integration: Includes same file twice; used to verify include handling retains directives in dump.  
Risks/study notes: Behavior here is intentionally permissive (no dedup at parse level).

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-repetition.err`
Purpose: No-error fixture for repeated includes.  
Symbols/deps/integration: Ensures duplicate includes don’t trigger hard errors.  
Risks/study notes: If include dedup semantics change, this may need updates.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-repetition.json`
Purpose: Root repeated-include test with direct and nested repeats.  
Symbols/deps/integration: Includes `comments.json` multiple times and subfile.  
Risks/study notes: Captures current include recording behavior.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-repetition.out`
Purpose: Golden output showing repeated include entries preserved in module dump.  
Symbols/deps/integration: Validates visitor include reporting and module traversal order.  
Risks/study notes: Ordering-sensitive fixture.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-self-cycle.err`
Purpose: Error fixture for immediate self-include cycle.  
Symbols/deps/integration: Include loop detection fast-path.  
Risks/study notes: Basic guard against recursion explosion.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-self-cycle.json`
Purpose: Minimal self-referential include input.  
Symbols/deps/integration: Includes itself directly.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-self-cycle.out`
Purpose: Empty stdout due loop detection.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-simple-sub.json`
Purpose: Included submodule providing enum `Status`.  
Symbols/deps/integration: Used by `include-simple.json`; validates include content loading.  
Risks/study notes: Reference dependency for several include tests.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-simple.err`
Purpose: No-error fixture for basic include success.  
Symbols/deps/integration: Positive include path baseline.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-simple.json`
Purpose: Root schema with single include directive.  
Symbols/deps/integration: Includes `include-simple-sub.json`.  
Risks/study notes: Minimal integration path for include mechanism.

### `sources/virtualization-containers/qemu/tests/qapi-schema/include-simple.out`
Purpose: Golden module/include/object dump for simple include case.  
Symbols/deps/integration: Verifies include directive recording and child module contents emission.  
Risks/study notes: Output ordering/regression sensitive.

### `sources/virtualization-containers/qemu/tests/qapi-schema/indented-expr.err`
Purpose: No-error fixture for leading-space tolerance before top-level expressions.  
Symbols/deps/integration: Parser should ignore top-level indentation differences.  
Risks/study notes: Protects user formatting flexibility.

### `sources/virtualization-containers/qemu/tests/qapi-schema/indented-expr.json`
Purpose: Positive file with two commands, second indented.  
Symbols/deps/integration: Syntax tolerance test only.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/indented-expr.out`
Purpose: Golden dump confirming both commands parsed and emitted.  
Symbols/deps/integration: Validates parser robustness to whitespace.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/leading-comma-list.err`
Purpose: Parser error fixture for leading comma in list literal.  
Symbols/deps/integration: Strict list grammar.  
Risks/study notes: Basic syntax correctness.

### `sources/virtualization-containers/qemu/tests/qapi-schema/leading-comma-list.json`
Purpose: Negative enum data list with leading comma.  
Symbols/deps/integration: List parsing path.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/leading-comma-list.out`
Purpose: Empty stdout for parse error.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/leading-comma-object.err`
Purpose: Parser error fixture for leading comma in object literal.  
Symbols/deps/integration: Object grammar validation.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/leading-comma-object.json`
Purpose: Negative object with comma before first key.  
Symbols/deps/integration: Syntax parser test.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/leading-comma-object.out`
Purpose: Empty stdout due parse failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/meson.build`
Purpose: Test orchestration build script for QAPI schema regression and doc-generation checks.  
Symbols/deps/integration: Defines `schemas` list, runs `test-qapi.py`, sets PYTHONPATH, creates `QAPI doc` generation target, optional Sphinx text rendering + CR normalization + `diff` test. Integrates with Meson suites `qapi-schema/qapi-frontend/qapi-doc`.  
Risks/study notes: High-maintenance manifest; adding/removing schema files requires list updates. Sphinx output stability and platform newline behavior are known risk areas.

### `sources/virtualization-containers/qemu/tests/qapi-schema/missing-array-rsqb.err`
Purpose: Parser error for unclosed array literal.  
Symbols/deps/integration: End-of-input handling in list parser.  
Risks/study notes: Good EOF diagnostics coverage.

### `sources/virtualization-containers/qemu/tests/qapi-schema/missing-array-rsqb.json`
Purpose: Truncated list input for syntax error testing.  
Symbols/deps/integration: Non-schema-specific parser robustness sample.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/missing-array-rsqb.out`
Purpose: Empty stdout due parse failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/missing-colon.err`
Purpose: Parser error for missing key/value colon.  
Symbols/deps/integration: Object member syntax validator.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/missing-colon.json`
Purpose: Negative enum expression missing colon after `enum`.  
Symbols/deps/integration: Grammar test.  
Risks/study notes: Also reused by include-nested-err as included failure target.

### `sources/virtualization-containers/qemu/tests/qapi-schema/missing-colon.out`
Purpose: Empty stdout for parse error.  
Symbols/deps/integration: Companion file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/missing-comma-list.err`
Purpose: Parser error for missing comma between list elements.  
Symbols/deps/integration: List grammar enforcement.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/missing-comma-list.json`
Purpose: Negative enum list with adjacent strings.  
Symbols/deps/integration: Syntax parser case.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/missing-comma-list.out`
Purpose: Empty stdout due syntax failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/missing-comma-object.err`
Purpose: Parser error for missing comma between object members.  
Symbols/deps/integration: Object grammar enforcement.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/missing-comma-object.json`
Purpose: Negative object missing comma after first member.  
Symbols/deps/integration: Syntax test.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/missing-comma-object.out`
Purpose: Empty stdout on parse failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/missing-object-member-element.err`
Purpose: Parser error for truncated object member value.  
Symbols/deps/integration: EOF/expected-token diagnostics.  
Risks/study notes: Useful for robust error messages on incomplete files.

### `sources/virtualization-containers/qemu/tests/qapi-schema/missing-object-member-element.json`
Purpose: Minimal truncated object input.  
Symbols/deps/integration: Generic parser case.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/missing-object-member-element.out`
Purpose: Empty stdout due parse error.  
Symbols/deps/integration: Companion file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/missing-schema.err`
Purpose: Error fixture for missing top-level schema file argument.  
Symbols/deps/integration: Harness file open error handling.  
Risks/study notes: Path text may vary by runner environment if changed.

### `sources/virtualization-containers/qemu/tests/qapi-schema/missing-schema.out`
Purpose: Empty stdout when input file cannot be opened.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/missing-type.err`
Purpose: Error fixture for expression lacking metatype key.  
Symbols/deps/integration: Top-level key-set validation.  
Risks/study notes: Fundamental schema-language rule enforcement.

### `sources/virtualization-containers/qemu/tests/qapi-schema/missing-type.json`
Purpose: Negative expression with only `data`.  
Symbols/deps/integration: Ambiguous/invalid declaration shape.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/missing-type.out`
Purpose: Empty stdout due validation failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/nested-struct-data-invalid-dict.err`
Purpose: Error fixture for command member dict missing `type` (misused inline struct).  
Symbols/deps/integration: Command member longhand validator.  
Risks/study notes: Distinguishes metadata dict vs nested type syntax.

### `sources/virtualization-containers/qemu/tests/qapi-schema/nested-struct-data-invalid-dict.json`
Purpose: Negative command data with member `a` as dict containing fields, not longhand metadata.  
Symbols/deps/integration: Member typing rules check.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/nested-struct-data-invalid-dict.out`
Purpose: Empty stdout on semantic failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/nested-struct-data.err`
Purpose: Error fixture for invalid nested type object in member `type`.  
Symbols/deps/integration: Member `type` must be type name or array.  
Risks/study notes: Prevents unsupported anonymous deep types.

### `sources/virtualization-containers/qemu/tests/qapi-schema/nested-struct-data.json`
Purpose: Negative command with `a: {type:{}}`.  
Symbols/deps/integration: Type expression checker path.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/nested-struct-data.out`
Purpose: Empty stdout due validation error.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/non-objects.err`
Purpose: Error fixture requiring top-level expressions to be objects.  
Symbols/deps/integration: Parser/top-level AST validation.  
Risks/study notes: Prevents loose top-level values in schema files.

### `sources/virtualization-containers/qemu/tests/qapi-schema/non-objects.json`
Purpose: Negative file with top-level string and list expressions.  
Symbols/deps/integration: Input-shape guard test.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/non-objects.out`
Purpose: Empty stdout on failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/oob-coroutine.err`
Purpose: Error fixture for incompatible command flags `allow-oob` and `coroutine`.  
Symbols/deps/integration: Command flag compatibility matrix validation.  
Risks/study notes: Important for runtime execution model correctness.

### `sources/virtualization-containers/qemu/tests/qapi-schema/oob-coroutine.json`
Purpose: Negative command combining incompatible flags.  
Symbols/deps/integration: Minimal flag-conflict case.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/oob-coroutine.out`
Purpose: Empty stdout for flag conflict failure.  
Symbols/deps/integration: Companion file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/oob-test.err`
Purpose: Error fixture for invalid `allow-oob` value (must be `true`).  
Symbols/deps/integration: Command flag value typing.  
Risks/study notes: Consistent with other presence/true-only flags.

### `sources/virtualization-containers/qemu/tests/qapi-schema/oob-test.json`
Purpose: Negative command with string `allow-oob`.  
Symbols/deps/integration: Flag validator path.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/oob-test.out`
Purpose: Empty stdout due flag-value failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/pragma-extra-junk.err`
Purpose: Error fixture: pragma directive must be sole key.  
Symbols/deps/integration: Directive shape validation similar to include.  
Risks/study notes: Prevents mixed semantics in one expression.

### `sources/virtualization-containers/qemu/tests/qapi-schema/pragma-extra-junk.json`
Purpose: Negative pragma expression with additional key `junk`.  
Symbols/deps/integration: Pragma parser strictness.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/pragma-extra-junk.out`
Purpose: Empty stdout on directive failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/pragma-non-dict.err`
Purpose: Error fixture for non-object pragma value.  
Symbols/deps/integration: Pragma value must be dict of known keys.  
Risks/study notes: Prevents malformed global settings.

### `sources/virtualization-containers/qemu/tests/qapi-schema/pragma-non-dict.json`
Purpose: Negative pragma value `[]`.  
Symbols/deps/integration: Pragma type check.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/pragma-non-dict.out`
Purpose: Empty stdout due validation failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/pragma-unknown.err`
Purpose: Error fixture for unknown pragma key.  
Symbols/deps/integration: Pragma key whitelist enforcement.  
Risks/study notes: Safeguards against typos and unsupported knobs.

### `sources/virtualization-containers/qemu/tests/qapi-schema/pragma-unknown.json`
Purpose: Negative pragma with `no-such-pragma`.  
Symbols/deps/integration: Unknown-key parser path.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/pragma-unknown.out`
Purpose: Empty stdout for unknown pragma failure.  
Symbols/deps/integration: Companion file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/pragma-value-not-bool.err`
Purpose: Error fixture for boolean pragma (`doc-required`) with non-bool value.  
Symbols/deps/integration: Per-pragma value type validation.  
Risks/study notes: Strong typing prevents ambiguous behavior.

### `sources/virtualization-containers/qemu/tests/qapi-schema/pragma-value-not-bool.json`
Purpose: Negative pragma where `doc-required` is `{}`.  
Symbols/deps/integration: Value type checker path.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/pragma-value-not-bool.out`
Purpose: Empty stdout for pragma type failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/pragma-value-not-list-of-str.err`
Purpose: Error fixture for list-of-string pragma with bad nested list entry.  
Symbols/deps/integration: Validates `command-returns-exceptions` schema.  
Risks/study notes: Ensures downstream exception matching remains predictable.

### `sources/virtualization-containers/qemu/tests/qapi-schema/pragma-value-not-list-of-str.json`
Purpose: Negative pragma containing mixed valid string and invalid list value.  
Symbols/deps/integration: Per-element type validation.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/pragma-value-not-list-of-str.out`
Purpose: Empty stdout due pragma value failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/pragma-value-not-list.err`
Purpose: Error fixture for list-required pragma set to boolean.  
Symbols/deps/integration: `member-name-exceptions` type check.  
Risks/study notes: Prevents malformed exception configuration.

### `sources/virtualization-containers/qemu/tests/qapi-schema/pragma-value-not-list.json`
Purpose: Negative pragma with false list value.  
Symbols/deps/integration: Basic pragma typing path.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/pragma-value-not-list.out`
Purpose: Empty stdout for validation failure.  
Symbols/deps/integration: Companion file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/qapi-schema-test.err`
Purpose: No-error fixture for the large canonical positive stress schema.  
Symbols/deps/integration: Must parse/compile cleanly end-to-end.  
Risks/study notes: Any semantic rule change may surface here first.

### `sources/virtualization-containers/qemu/tests/qapi-schema/qapi-schema-test.json`
Purpose: Comprehensive positive coverage of QAPI constructs (struct/enum/union/alternate/command/event/include/if/features/flags/pragmas/downstream names).  
Symbols/deps/integration: Central integration corpus used by frontend visitor dump and codegen sanity expectations; references submodules and many edge naming/typing constructs.  
Risks/study notes: High blast radius file; edits can affect many generated entities and should be validated with full suite.

### `sources/virtualization-containers/qemu/tests/qapi-schema/qapi-schema-test.out`
Purpose: Golden canonical textual AST/IR dump for `qapi-schema-test.json`.  
Symbols/deps/integration: Verifies resolved types, synthetic objects/arrays, features, conditionals, includes, command/event flags.  
Risks/study notes: Extremely sensitive to visitor output and semantic ordering; useful for spotting regressions but noisy for intentional refactors.

### `sources/virtualization-containers/qemu/tests/qapi-schema/quoted-structural-chars.err`
Purpose: Error fixture showing quoted punctuation tokens do not form object structure.  
Symbols/deps/integration: Top-level expression still must be actual object syntax, not string tokens.  
Risks/study notes: Clarifies grammar is structural, not token-stream interpreted.

### `sources/virtualization-containers/qemu/tests/qapi-schema/quoted-structural-chars.json`
Purpose: Negative input composed entirely of quoted structural characters.  
Symbols/deps/integration: Parser type-shape rejection case.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/quoted-structural-chars.out`
Purpose: Empty stdout due parse/shape failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/redefined-command.err`
Purpose: Error fixture for duplicate command definition with previous-definition reference.  
Symbols/deps/integration: Symbol table duplicate detection with secondary context location.  
Risks/study notes: Diagnostic ordering important for developer usability.

### `sources/virtualization-containers/qemu/tests/qapi-schema/redefined-command.json`
Purpose: Negative schema defining command `foo` twice.  
Symbols/deps/integration: Duplicate name resolution path.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/redefined-command.out`
Purpose: Empty stdout due duplicate-definition failure.  
Symbols/deps/integration: Companion artifact.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/redefined-event.err`
Purpose: Error fixture for duplicate event definition.  
Symbols/deps/integration: Event namespace duplicate checks with previous-definition note.  
Risks/study notes: Ensures namespace integrity across conditionally defined events.

### `sources/virtualization-containers/qemu/tests/qapi-schema/redefined-event.json`
Purpose: Negative schema with two `EVENT_A` definitions.  
Symbols/deps/integration: Includes variant with `if` to prove condition doesn’t permit duplicate symbol.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/redefined-event.out`
Purpose: Empty stdout for duplicate event error.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/redefined-predefined.err`
Purpose: Error fixture for redefining built-in predefined type (`QType`).  
Symbols/deps/integration: Built-in symbol protection in type table.  
Risks/study notes: Prevents shadowing of core runtime concepts.

### `sources/virtualization-containers/qemu/tests/qapi-schema/redefined-predefined.json`
Purpose: Negative struct named `QType`.  
Symbols/deps/integration: Built-in collision case.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/redefined-predefined.out`
Purpose: Empty stdout due symbol collision failure.  
Symbols/deps/integration: Companion file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/redefined-type.err`
Purpose: Error fixture for duplicate type name across metatypes (struct then enum `Foo`).  
Symbols/deps/integration: Unified type namespace enforcement.  
Risks/study notes: Prevents ambiguous generated symbols.

### `sources/virtualization-containers/qemu/tests/qapi-schema/redefined-type.json`
Purpose: Negative redefinition scenario.  
Symbols/deps/integration: Struct then enum same name.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/redefined-type.out`
Purpose: Empty stdout on duplicate type failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/reserved-command-q.err`
Purpose: Error fixture for reserved command naming collision pattern (`q-` prefixed).  
Symbols/deps/integration: Name mangling collision prevention rules.  
Risks/study notes: Avoids generated C identifier overlap.

### `sources/virtualization-containers/qemu/tests/qapi-schema/reserved-command-q.json`
Purpose: Negative command name reserved-case test (`unix` then `q-unix`).  
Symbols/deps/integration: Demonstrates collision reasoning.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/reserved-command-q.out`
Purpose: Empty stdout due invalid reserved name.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/reserved-enum-q.err`
Purpose: Error fixture for reserved enum member name pattern collision (`q-Unix`).  
Symbols/deps/integration: Enum value naming constraints tied to C mangling.  
Risks/study notes: Prevents duplicate symbol generation.

### `sources/virtualization-containers/qemu/tests/qapi-schema/reserved-enum-q.json`
Purpose: Negative enum with conflicting members `unix` and `q-Unix`.  
Symbols/deps/integration: Name validity checker.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/reserved-enum-q.out`
Purpose: Empty stdout due invalid enum member name.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/reserved-member-has.err`
Purpose: Error fixture for reserved member prefix `has-` collision with optional presence flags.  
Symbols/deps/integration: Member naming reserved-word checks.  
Risks/study notes: Protects generated struct field namespace.

### `sources/virtualization-containers/qemu/tests/qapi-schema/reserved-member-has.json`
Purpose: Negative command with optional `*a` and member `has-a`.  
Symbols/deps/integration: Demonstrates concrete collision scenario.  
Risks/study notes: TODO comment notes possible future mangle-based relaxation.

### `sources/virtualization-containers/qemu/tests/qapi-schema/reserved-member-has.out`
Purpose: Empty stdout due reserved-name violation.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/reserved-member-q.err`
Purpose: Error fixture for reserved member name pattern `q-unix`.  
Symbols/deps/integration: C mangling collision avoidance.  
Risks/study notes: Ensures deterministic generated field names.

### `sources/virtualization-containers/qemu/tests/qapi-schema/reserved-member-q.json`
Purpose: Negative struct member naming conflict sample.  
Symbols/deps/integration: Struct-level name validator.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/reserved-member-q.out`
Purpose: Empty stdout for invalid member name.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/reserved-member-u.err`
Purpose: Error fixture reserving member name `u` (union-internal namespace).  
Symbols/deps/integration: Name reservation to protect generated union wrappers.  
Risks/study notes: Restrictive rule may affect schema ergonomics but prevents deep codegen collisions.

### `sources/virtualization-containers/qemu/tests/qapi-schema/reserved-member-u.json`
Purpose: Negative struct with optional member `*u`.  
Symbols/deps/integration: Reserved member validator.  
Risks/study notes: Comments explain forward-compat rationale.

### `sources/virtualization-containers/qemu/tests/qapi-schema/reserved-member-u.out`
Purpose: Empty stdout due reserved-name failure.  
Symbols/deps/integration: Companion file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/reserved-member-underscore.err`
Purpose: Error fixture banning single-leading-underscore names.  
Symbols/deps/integration: Identifier policy around reserved C namespace.  
Risks/study notes: Supports ABI-safe generated code and downstream extension conventions.

### `sources/virtualization-containers/qemu/tests/qapi-schema/reserved-member-underscore.json`
Purpose: Negative struct with `_oops` member.  
Symbols/deps/integration: Name validator path.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/reserved-member-underscore.out`
Purpose: Empty stdout due invalid identifier.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/reserved-type-list.err`
Purpose: Error fixture reserving type names ending in `List` for generated array helpers.  
Symbols/deps/integration: Type-name policy preventing auto-generated type collisions.  
Risks/study notes: Could be relaxed with smarter naming, but currently hard rule.

### `sources/virtualization-containers/qemu/tests/qapi-schema/reserved-type-list.json`
Purpose: Negative struct named `FooList`.  
Symbols/deps/integration: Type naming validator.  
Risks/study notes: Impacts user naming choices for manual types.

### `sources/virtualization-containers/qemu/tests/qapi-schema/reserved-type-list.out`
Purpose: Empty stdout for reserved suffix violation.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/returns-alternate.err`
Purpose: Error fixture disallowing alternate return types for commands.  
Symbols/deps/integration: Command return-type admissibility checks.  
Risks/study notes: Keeps result decoding simpler/consistent.

### `sources/virtualization-containers/qemu/tests/qapi-schema/returns-alternate.json`
Purpose: Negative case: define alternate `Alt`, use in command returns.  
Symbols/deps/integration: Return type-policy coverage.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/returns-alternate.out`
Purpose: Empty stdout due invalid return type.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/returns-array-bad.err`
Purpose: Error fixture for malformed returns array type (multiple entries).  
Symbols/deps/integration: Array type expression validator in `returns`.  
Risks/study notes: Prevents ambiguous list type declarations.

### `sources/virtualization-containers/qemu/tests/qapi-schema/returns-array-bad.json`
Purpose: Negative command returns with two element types.  
Symbols/deps/integration: Return type parser path.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/returns-array-bad.out`
Purpose: Empty stdout due validation failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/returns-bad-type.err`
Purpose: Error fixture for non-whitelisted command returning disallowed scalar array type.  
Symbols/deps/integration: `command-returns-exceptions` pragma enforcement and return policy checks.  
Risks/study notes: Shows mixed allowed and disallowed return forms in one file.

### `sources/virtualization-containers/qemu/tests/qapi-schema/returns-bad-type.json`
Purpose: Negative/positive mixed return policy file with whitelist then failing command.  
Symbols/deps/integration: Uses commands `human-monitor-command`, `query-tpm-models`, `guest-get-time`, and failing `no-way...`.  
Risks/study notes: Integration-heavy; updates to exception rules will require synchronized edits.

### `sources/virtualization-containers/qemu/tests/qapi-schema/returns-bad-type.out`
Purpose: Empty stdout because file intentionally ends in semantic failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/returns-dict.err`
Purpose: Error fixture forbidding inline object literal in command `returns`.  
Symbols/deps/integration: Returns must be type name or array thereof.  
Risks/study notes: Encourages reusable named types.

### `sources/virtualization-containers/qemu/tests/qapi-schema/returns-dict.json`
Purpose: Negative command with inline object return schema.  
Symbols/deps/integration: Return-shape validator.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/returns-dict.out`
Purpose: Empty stdout due return schema failure.  
Symbols/deps/integration: Companion file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/returns-unknown.err`
Purpose: Error fixture for unknown return type symbol.  
Symbols/deps/integration: Type resolution for command returns.  
Risks/study notes: Ensures unresolved returns fail early.

### `sources/virtualization-containers/qemu/tests/qapi-schema/returns-unknown.json`
Purpose: Negative command returning `NoSuchType`.  
Symbols/deps/integration: Symbol table lookup path.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/returns-unknown.out`
Purpose: Empty stdout on unknown-type failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/string-code-point-127.err`
Purpose: Error fixture for non-printable ASCII in string literal (DEL, codepoint 127).  
Symbols/deps/integration: String character range enforcement (printable ASCII only).  
Risks/study notes: Locale/encoding assumptions are strict.

### `sources/virtualization-containers/qemu/tests/qapi-schema/string-code-point-127.json`
Purpose: Negative command name containing DEL char.  
Symbols/deps/integration: Lexer character validation.  
Risks/study notes: Helps detect hidden control chars in schemas.

### `sources/virtualization-containers/qemu/tests/qapi-schema/string-code-point-127.out`
Purpose: Empty stdout due string char validation failure.  
Symbols/deps/integration: Companion file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/string-code-point-31.err`
Purpose: Error fixture for control character 31 in string literal.  
Symbols/deps/integration: Same printable-ASCII enforcement boundary (below 32).  
Risks/study notes: Prevents invisible control chars in identifiers.

### `sources/virtualization-containers/qemu/tests/qapi-schema/string-code-point-31.json`
Purpose: Negative command name containing control char.  
Symbols/deps/integration: Lexer validation path.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/string-code-point-31.out`
Purpose: Empty stdout due char-range failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/struct-base-clash-deep.err`
Purpose: Error fixture for deep inherited member name collision.  
Symbols/deps/integration: Member collision detection across multi-level bases.  
Risks/study notes: Critical for wire-key uniqueness and struct flattening.

### `sources/virtualization-containers/qemu/tests/qapi-schema/struct-base-clash-deep.json`
Purpose: Negative `Base`->`Mid`->`Sub` hierarchy with duplicate `name`.  
Symbols/deps/integration: Collision detection even when one duplicate optional.  
Risks/study notes: Shows collision logic ignores optionality.

### `sources/virtualization-containers/qemu/tests/qapi-schema/struct-base-clash-deep.out`
Purpose: Empty stdout due collision failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/struct-base-clash.err`
Purpose: Error fixture for direct base/member collision in struct inheritance.  
Symbols/deps/integration: Duplicate member validator.  
Risks/study notes: Prevents duplicate keys on wire.

### `sources/virtualization-containers/qemu/tests/qapi-schema/struct-base-clash.json`
Purpose: Negative `Sub` redefines `name` from `Base`.  
Symbols/deps/integration: Direct collision case.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/struct-base-clash.out`
Purpose: Empty stdout for collision rejection.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/struct-data-invalid.err`
Purpose: Error for struct `data` invalid primitive type (`false`).  
Symbols/deps/integration: Struct data shape validator.  
Risks/study notes: Enforces object-only member definitions.

### `sources/virtualization-containers/qemu/tests/qapi-schema/struct-data-invalid.json`
Purpose: Negative struct with boolean `data`.  
Symbols/deps/integration: Type check case.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/struct-data-invalid.out`
Purpose: Empty stdout on validation failure.  
Symbols/deps/integration: Companion file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/struct-data-typename.err`
Purpose: Error fixture showing struct `data` cannot be type-name indirection.  
Symbols/deps/integration: Struct data must be explicit object members, unlike command/event boxed data.  
Risks/study notes: Clarifies metatype-specific field semantics.

### `sources/virtualization-containers/qemu/tests/qapi-schema/struct-data-typename.json`
Purpose: Negative second struct with `data: 'Stru1'`.  
Symbols/deps/integration: Contrasts valid empty struct then invalid typed data.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/struct-data-typename.out`
Purpose: Empty stdout due semantic error.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/struct-member-if-invalid.err`
Purpose: Error fixture for invalid member-level `if` type in struct (`true`).  
Symbols/deps/integration: Recursive condition type validation.  
Risks/study notes: Consistency with other conditional contexts.

### `sources/virtualization-containers/qemu/tests/qapi-schema/struct-member-if-invalid.json`
Purpose: Negative struct member longhand with `if: true`.  
Symbols/deps/integration: Member metadata checker.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/struct-member-if-invalid.out`
Purpose: Empty stdout due semantic failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/struct-member-invalid-dict.err`
Purpose: Error fixture for member longhand dict missing `type`.  
Symbols/deps/integration: Struct member longhand schema requirement.  
Risks/study notes: Avoids inline object misuse.

### `sources/virtualization-containers/qemu/tests/qapi-schema/struct-member-invalid-dict.json`
Purpose: Negative struct member `*a: {case:'foo'}`.  
Symbols/deps/integration: Member metadata parser path.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/struct-member-invalid-dict.out`
Purpose: Empty stdout for validation failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/struct-member-invalid.err`
Purpose: Error fixture for invalid member type literal (`false`).  
Symbols/deps/integration: Member type expression checker.  
Risks/study notes: Prevents non-type values in object schema.

### `sources/virtualization-containers/qemu/tests/qapi-schema/struct-member-invalid.json`
Purpose: Negative struct with member `a: false`.  
Symbols/deps/integration: Basic member typing test.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/struct-member-invalid.out`
Purpose: Empty stdout due invalid member type.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/struct-member-name-clash.err`
Purpose: Error fixture for member names colliding after mangling (`a-b` vs `a_b`).  
Symbols/deps/integration: Member collision detection with pragma exception context.  
Risks/study notes: Prevents duplicate generated C fields.

### `sources/virtualization-containers/qemu/tests/qapi-schema/struct-member-name-clash.json`
Purpose: Negative struct with deliberate mangle collision.  
Symbols/deps/integration: Uses `member-name-exceptions` to permit names but still catch collisions.  
Risks/study notes: Distinguishes “allowed name” from “safe unique name”.

### `sources/virtualization-containers/qemu/tests/qapi-schema/struct-member-name-clash.out`
Purpose: Empty stdout on collision error.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/sub-sub-module.json`
Purpose: Deep included module defining enum `Status` for submodule inclusion tests.  
Symbols/deps/integration: Referenced via `include/sub-module.json` in `qapi-schema-test.json`; enables `StatusList` generation path.  
Risks/study notes: Include path expectations are important in modular schema tests.

### `sources/virtualization-containers/qemu/tests/qapi-schema/test-qapi.py`
Purpose: Core Python harness running schema frontend tests and diffing expected `.out/.err` fixtures.  
Symbols/deps/integration: Uses `QAPISchema`, custom `QAPISchemaTestVisitor`, captures stdout, compares with golden files, supports update mode via `-u`/`QEMU_TEST_REGENERATE`. Integrated via Meson `test('QAPI schema regression tests', ...)`.  
Risks/study notes: Output formatting is contract-critical; small print changes break many fixtures. Update mode can mask unintended regressions if used indiscriminately.

### `sources/virtualization-containers/qemu/tests/qapi-schema/trailing-comma-list.err`
Purpose: Parser error fixture for trailing comma in list.  
Symbols/deps/integration: Strict list grammar (no trailing commas).  
Risks/study notes: Potential pain point if users expect JSON5-like syntax.

### `sources/virtualization-containers/qemu/tests/qapi-schema/trailing-comma-list.json`
Purpose: Negative enum list with terminal comma.  
Symbols/deps/integration: List parser behavior test.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/trailing-comma-list.out`
Purpose: Empty stdout due parse failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/trailing-comma-object.err`
Purpose: Parser error for trailing comma in object.  
Symbols/deps/integration: Strict object grammar.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/trailing-comma-object.json`
Purpose: Negative object with trailing comma after last member.  
Symbols/deps/integration: Syntax test.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/trailing-comma-object.out`
Purpose: Empty stdout due parse failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/type-bypass-bad-gen.err`
Purpose: Error fixture for invalid `gen` flag value (may only be `false`).  
Symbols/deps/integration: Command codegen-bypass flag validation.  
Risks/study notes: Prevents ambiguous generation control semantics.

### `sources/virtualization-containers/qemu/tests/qapi-schema/type-bypass-bad-gen.json`
Purpose: Negative command with string-valued `gen`.  
Symbols/deps/integration: Flag validator path.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/type-bypass-bad-gen.out`
Purpose: Empty stdout for invalid flag usage.  
Symbols/deps/integration: Companion file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/type-case.err`
Purpose: Error fixture enforcing CamelCase type names.  
Symbols/deps/integration: Type naming policy validator.  
Risks/study notes: Supports consistent generated identifiers.

### `sources/virtualization-containers/qemu/tests/qapi-schema/type-case.json`
Purpose: Negative struct named `not-a-camel`.  
Symbols/deps/integration: Naming rule test.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/type-case.out`
Purpose: Empty stdout due naming violation.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/unclosed-list.err`
Purpose: Parser error fixture for unclosed list in object value.  
Symbols/deps/integration: Bracket balancing diagnostics.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/unclosed-list.json`
Purpose: Truncated list negative sample.  
Symbols/deps/integration: Syntax robustness test.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/unclosed-list.out`
Purpose: Empty stdout due parse failure.  
Symbols/deps/integration: Companion file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/unclosed-object.err`
Purpose: Parser error fixture for unclosed object literal.  
Symbols/deps/integration: Brace balancing diagnostics.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/unclosed-object.json`
Purpose: Truncated object negative sample.  
Symbols/deps/integration: Syntax parser test.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/unclosed-object.out`
Purpose: Empty stdout due syntax failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/unclosed-string.err`
Purpose: Lexer error fixture for unterminated single-quoted string.  
Symbols/deps/integration: String literal termination checks.  
Risks/study notes: Helpful for quick user feedback on typo.

### `sources/virtualization-containers/qemu/tests/qapi-schema/unclosed-string.json`
Purpose: Truncated string sample for lexing failure.  
Symbols/deps/integration: Generic parser robustness case.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/unclosed-string.out`
Purpose: Empty stdout due lexing error.  
Symbols/deps/integration: Companion file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-array-branch.err`
Purpose: Error fixture requiring union branches to be type names (not arrays).  
Symbols/deps/integration: Union branch type admissibility validation.  
Risks/study notes: Keeps union variants object-like and dispatchable.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-array-branch.json`
Purpose: Negative union with branch `value1: ['TestTypeB']`.  
Symbols/deps/integration: Enum/base/branch setup included.  
Risks/study notes: Integration-style branch validation case.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-array-branch.out`
Purpose: Empty stdout due invalid union branch type.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-bad-base.err`
Purpose: Error fixture for base-member collision with branch member in union.  
Symbols/deps/integration: Flattened-member collision detection between base and branch payloads.  
Risks/study notes: Essential for unique wire member keys.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-bad-base.json`
Purpose: Negative anonymous-base union where base `string` clashes with branch struct member.  
Symbols/deps/integration: Union semantic collision logic.  
Risks/study notes: Validates anonymous base behavior too.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-bad-base.out`
Purpose: Empty stdout due collision failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-bad-discriminator.err`
Purpose: Error fixture for non-string discriminator field.  
Symbols/deps/integration: Union `discriminator` key type validation.  
Risks/study notes: Prevents malformed dispatch configuration.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-bad-discriminator.json`
Purpose: Negative union with `discriminator: {}`.  
Symbols/deps/integration: Includes old-style anonymous union context.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-bad-discriminator.out`
Purpose: Empty stdout due validation failure.  
Symbols/deps/integration: Companion file.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-base-any.err`
Purpose: Error fixture: union base must be struct type, not built-in `any`.  
Symbols/deps/integration: Base-type classification rule.  
Risks/study notes: Prevents unstructured base payloads.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-base-any.json`
Purpose: Negative union with `base: any`.  
Symbols/deps/integration: Base validation path.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-base-any.out`
Purpose: Empty stdout for semantic failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-base-empty.err`
Purpose: Error fixture when discriminator is absent from empty base struct.  
Symbols/deps/integration: Discriminator must be a concrete base member.  
Risks/study notes: Ensures runtime dispatch key exists.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-base-empty.json`
Purpose: Negative union using empty base `Empty` and discriminator `type`.  
Symbols/deps/integration: Base/discriminator linkage check.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-base-empty.out`
Purpose: Empty stdout due discriminator lookup failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-base-no-discriminator.err`
Purpose: Error fixture for missing required `discriminator` in unions with base.  
Symbols/deps/integration: Required-key validation.  
Risks/study notes: Hard requirement for tagged unions.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-base-no-discriminator.json`
Purpose: Negative union definition omitting discriminator.  
Symbols/deps/integration: Uses valid branch types/base to isolate missing key.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-base-no-discriminator.out`
Purpose: Empty stdout for required-key failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-base-union.err`
Purpose: Error fixture disallowing union type as base of another union.  
Symbols/deps/integration: Base must be non-variant struct currently.  
Risks/study notes: Comment notes potential future extension with complex clash analysis.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-base-union.json`
Purpose: Negative case constructing `UnionBase` then using it as `TestUnion` base.  
Symbols/deps/integration: Multi-union composition policy test.  
Risks/study notes: Important design constraint for schema authors.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-base-union.out`
Purpose: Empty stdout for base-type policy failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-branch-if-invalid.err`
Purpose: Error fixture for invalid branch `if` condition content.  
Symbols/deps/integration: Conditional validation inside union branch longhand.  
Risks/study notes: Maintains consistency of conditional syntax in nested metadata.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-branch-if-invalid.json`
Purpose: Negative union with branch condition `{'all':['']}`.  
Symbols/deps/integration: Enum + struct + union setup.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-branch-if-invalid.out`
Purpose: Empty stdout on semantic failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-branch-invalid-dict.err`
Purpose: Error fixture for union branch longhand dict missing `type`.  
Symbols/deps/integration: Branch metadata required-field validation.  
Risks/study notes: Avoids ambiguous branch declarations.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-branch-invalid-dict.json`
Purpose: Negative union with branch `integer: {if:'foo'}`.  
Symbols/deps/integration: Longhand branch parser path.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-branch-invalid-dict.out`
Purpose: Empty stdout for validation error.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-clash-member.err`
Purpose: Error fixture for branch member colliding with optional base member.  
Symbols/deps/integration: Collision checks across union base and branch structs.  
Risks/study notes: Optionality does not relax collision rule.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-clash-member.json`
Purpose: Negative union where `Base.*name` collides with `Branch1.name`.  
Symbols/deps/integration: Enum/base/branch composition test.  
Risks/study notes: Reinforces flattened wire-key uniqueness.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-clash-member.out`
Purpose: Empty stdout due collision failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-discriminator-bad-name.err`
Purpose: Error fixture where discriminator name includes optional marker and thus not found in base.  
Symbols/deps/integration: Discriminator lookup uses canonical member names, not `*` syntax.  
Risks/study notes: Clarifies schema authors must reference plain member id.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-discriminator-bad-name.json`
Purpose: Negative union with base optional `*switch` and discriminator `*switch`.  
Symbols/deps/integration: Member naming vs discriminator mapping test.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-discriminator-bad-name.out`
Purpose: Empty stdout due discriminator lookup failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-empty.err`
Purpose: Error fixture for union with no branches.  
Symbols/deps/integration: Union branch non-empty constraint (and practical discriminator usefulness).  
Risks/study notes: Prevents degenerate tagged unions.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-empty.json`
Purpose: Negative union using empty enum discriminator and empty data object.  
Symbols/deps/integration: Checks branch presence rule.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-empty.out`
Purpose: Empty stdout on semantic failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-inline-invalid-dict.err`
Purpose: Error fixture for inline dict branch missing required `type`.  
Symbols/deps/integration: Union branch longhand schema requirements.  
Risks/study notes: Rejects implicit inline struct branch declarations.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-inline-invalid-dict.json`
Purpose: Negative union branches as `{string:'str'}` / `{integer:'int'}` dicts.  
Symbols/deps/integration: Branch parser distinguishes metadata dict from type declaration.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-inline-invalid-dict.out`
Purpose: Empty stdout for validation failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-int-branch.err`
Purpose: Error fixture requiring union branches be struct-like, not scalar built-in `int`.  
Symbols/deps/integration: Branch type-policy validator.  
Risks/study notes: Ensures branch payloads support object-member merging semantics.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-int-branch.json`
Purpose: Negative union with one scalar branch and one struct branch.  
Symbols/deps/integration: Confirms per-branch validation.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-int-branch.out`
Purpose: Empty stdout due branch type rejection.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-invalid-base.err`
Purpose: Error fixture for built-in scalar base type in union.  
Symbols/deps/integration: Base must resolve to struct type.  
Risks/study notes: Core union structural invariant.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-invalid-base.json`
Purpose: Negative union with `base: int`.  
Symbols/deps/integration: Base/discriminator fields intentionally invalid.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-invalid-base.out`
Purpose: Empty stdout due base-type failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-invalid-branch-key.err`
Purpose: Error fixture for branch key not present in discriminator enum values.  
Symbols/deps/integration: Union branch map must align with enum member names.  
Risks/study notes: Prevents unreachable or undefined tag values.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-invalid-branch-key.json`
Purpose: Negative union with `value_wrong` key mismatching `TestEnum`.  
Symbols/deps/integration: Enum/base/branches setup.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-invalid-branch-key.out`
Purpose: Empty stdout due branch-key mismatch.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-invalid-data.err`
Purpose: Error fixture for non-object union `data`.  
Symbols/deps/integration: Union branch table must be object map.  
Risks/study notes: Prevents malformed union branch declarations.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-invalid-data.json`
Purpose: Negative union with list-valued `data`.  
Symbols/deps/integration: Field type check.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-invalid-data.out`
Purpose: Empty stdout on validation failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-invalid-discriminator.err`
Purpose: Error fixture where discriminator not a member of base due name normalization mismatch (`type_tag` vs `type-tag`).  
Symbols/deps/integration: Discriminator member lookup is exact schema name.  
Risks/study notes: Highlights hyphen/underscore non-equivalence in semantic keys.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-invalid-discriminator.json`
Purpose: Negative anonymous-base union with mismatched discriminator spelling.  
Symbols/deps/integration: Name lookup check in base object.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-invalid-discriminator.out`
Purpose: Empty stdout due discriminator lookup failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-invalid-if-discriminator.err`
Purpose: Error fixture disallowing conditional discriminator member.  
Symbols/deps/integration: Union discriminator must always exist (non-conditional).  
Risks/study notes: Critical for runtime dispatch determinism.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-invalid-if-discriminator.json`
Purpose: Negative union where base discriminator field has `if: FOO`.  
Symbols/deps/integration: Conditional metadata interaction with union rules.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-invalid-if-discriminator.out`
Purpose: Empty stdout due discriminator condition violation.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-invalid-union-subfield.err`
Purpose: Error fixture for collision between top-level base member and nested union branch member.  
Symbols/deps/integration: Deep collision analysis across nested union sub-variants.  
Risks/study notes: Complex but essential to prevent duplicate wire keys in composed unions.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-invalid-union-subfield.json`
Purpose: Negative nested-union composition where `teeth` conflicts across layers.  
Symbols/deps/integration: Multi-enum, multi-union integration scenario.  
Risks/study notes: Strong regression test for recursive member-collision algorithms.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-invalid-union-subfield.out`
Purpose: Empty stdout due deep collision failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-invalid-union-subtype.err`
Purpose: Error fixture for collision between outer base member and inner union base member (`type`).  
Symbols/deps/integration: Recursive base-member collision detection across union-of-union branches.  
Risks/study notes: Important for safe composition of tagged unions.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-invalid-union-subtype.json`
Purpose: Negative nested union where inner union base `type` conflicts with outer base `type`.  
Symbols/deps/integration: Multi-layer union semantics test.  
Risks/study notes: Captures subtle composition hazards.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-invalid-union-subtype.out`
Purpose: Empty stdout due recursive collision error.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-no-base.err`
Purpose: Error fixture requiring `base` in tagged union declarations.  
Symbols/deps/integration: Union required-key rule for this schema model.  
Risks/study notes: Distinguishes from alternates/unboxed constructs.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-no-base.json`
Purpose: Negative union missing base key.  
Symbols/deps/integration: Includes branches/discriminator to isolate missing base.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-no-base.out`
Purpose: Empty stdout for required-key failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-optional-discriminator.err`
Purpose: Error fixture requiring discriminator member not optional.  
Symbols/deps/integration: Discriminator field must be always present in base struct.  
Risks/study notes: Runtime dispatch correctness depends on this.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-optional-discriminator.json`
Purpose: Negative union with optional `*switch` discriminator.  
Symbols/deps/integration: Base field optionality rule enforcement.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-optional-discriminator.out`
Purpose: Empty stdout due discriminator optionality failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-string-discriminator.err`
Purpose: Error fixture requiring discriminator member type be enum (not string).  
Symbols/deps/integration: Tagged union dispatch domain must be finite enum set.  
Risks/study notes: Prevents unbounded tag values and branch mismatch.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-string-discriminator.json`
Purpose: Negative union with discriminator `kind: str`.  
Symbols/deps/integration: Base/enum/branch setup for targeted type check.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-string-discriminator.out`
Purpose: Empty stdout due invalid discriminator type.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-unknown.err`
Purpose: Error fixture for unknown union branch type.  
Symbols/deps/integration: Branch type resolution in union context.  
Risks/study notes: Ensures unresolved symbols fail with branch-specific context.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-unknown.json`
Purpose: Negative union with branch type `MissingType`.  
Symbols/deps/integration: Includes enum+base for proper union framing.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/union-unknown.out`
Purpose: Empty stdout for unknown-type failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/unknown-escape.err`
Purpose: Lexer error fixture for unsupported `\x` escape.  
Symbols/deps/integration: Escape parser only allows limited set (not `\x`).  
Risks/study notes: Helps catch accidental C-style escapes in schema strings.

### `sources/virtualization-containers/qemu/tests/qapi-schema/unknown-escape.json`
Purpose: Negative command with escaped key `dat\x61`.  
Symbols/deps/integration: Key string lexing path.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/unknown-escape.out`
Purpose: Empty stdout due escape parse failure.  
Symbols/deps/integration: Companion fixture.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/unknown-expr-key.err`
Purpose: Error fixture for unknown top-level keys on struct expression.  
Symbols/deps/integration: Per-metatype allowed-key whitelist validation with full valid-key list in message.  
Risks/study notes: Prevents silently ignored typo keys.

### `sources/virtualization-containers/qemu/tests/qapi-schema/unknown-expr-key.json`
Purpose: Negative struct with extra keys `bogus`, `phony`.  
Symbols/deps/integration: Key validator path.  
Risks/study notes: N/A.

### `sources/virtualization-containers/qemu/tests/qapi-schema/unknown-expr-key.out`
Purpose: Empty stdout due key-validation failure.  
Symbols/deps/integration: Companion output.  
Risks/study notes: N/A.

---

Study summary for this work item: this directory is a golden-file regression matrix for QAPI frontend parsing/semantic validation and doc rendering. `*.json` are inputs, `*.err`/`*.out` are expected stderr/stdout, `test-qapi.py` is the diff harness, and `meson.build` wires everything (including Sphinx doc text regression via `doc-good.*`). The dominant risk is fixture churn from intentional parser/message/visitor formatting changes; update workflows must distinguish intentional behavior changes from regressions.

