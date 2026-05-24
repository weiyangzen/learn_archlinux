# Research: sources/virtualization-containers/qemu/scripts/qapi/introspect.py

Source group: `group-036634-f42fd3d0450f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/scripts/qapi/__init__.py`
- **Purpose:** Package marker for `qapi` Python module.
- **Important symbols/config:** None (empty file).
- **Dependencies:** Implicit Python package import mechanics.
- **Integration role:** Enables relative imports across sibling modules.
- **Risks:** None directly; behavior depends entirely on sibling modules.
- **Study notes:** Safe to treat as structural boilerplate.

## `sources/virtualization-containers/qemu/scripts/qapi/backend.py`
- **Purpose:** Defines codegen backend interface and default C backend orchestration.
- **Important symbols/config:** `QAPIBackend.generate(...)` abstract API; `QAPICBackend.generate(...)` invokes `gen_types`, `gen_features`, `gen_visit`, `gen_commands`, `gen_events`, `gen_introspect` in fixed order.
- **Dependencies:** `schema.QAPISchema`; generator modules (`types`, `visit`, `commands`, etc.).
- **Integration role:** Central backend entrypoint used by CLI (`main.py`) to run full schema-to-C pipeline.
- **Risks:** Ordering is meaningful; changing call order can break cross-file dependencies (types/visitors needed before command/event glue).
- **Study notes:** Good extension point for non-C backends via `-B MODULE.CLASS`.

## `sources/virtualization-containers/qemu/scripts/qapi/commands.py`
- **Purpose:** Generates QMP command declarations, marshalling functions, registration, and optional tracing hooks.
- **Important symbols/config:** `gen_command_decl`, `gen_marshal`, `gen_call`, `gen_register_command`; `QAPISchemaGenCommandVisitor`; flags (`success-response`, `allow-oob`, `allow-preconfig`, `coroutine`).
- **Dependencies:** `gen.build_params/ifcontext/gen_features`, `common.c_name/mcgen`, schema command metadata, QMP registry and visitor runtime in generated C.
- **Integration role:** Produces `qapi-commands*.{c,h}` plus optional `.trace-events`; ties schema commands to runtime dispatch.
- **Risks:** Complex generated control flow (error paths, dealloc visitor cleanup, tracing conditionals) is regression-prone; argument expansion assumes no conditional members unless boxed.
- **Study notes:** Follow flow `input visitor -> typed args -> qmp_* call -> output visitor` when debugging command marshaling bugs.

## `sources/virtualization-containers/qemu/scripts/qapi/common.py`
- **Purpose:** Shared string/codegen helpers for identifier mapping, indentation, include guards, and conditional-expression rendering.
- **Important symbols/config:** `c_name`, `camel_to_upper`, `c_enum_const`, `mcgen/cgen`, `gen_ifcond`, global `indent`, `EATSPACE` sentinel.
- **Dependencies:** Python `re`; consumed by nearly all generator modules.
- **Integration role:** Normalizes schema names to safe C identifiers and shapes textual output formatting.
- **Risks:** `c_name` reserved-word logic is safety-critical; subtle changes can introduce C symbol collisions or ABI drift.
- **Study notes:** Understand `protect=True/False` behavior; it intentionally reserves `q_` namespace and prefixes risky identifiers.

## `sources/virtualization-containers/qemu/scripts/qapi/error.py`
- **Purpose:** Base error hierarchy for QAPI tooling with source-location-aware formatting.
- **Important symbols/config:** `QAPIError`, `QAPISourceError` (`info`, `msg`, `col`), `QAPISemError`.
- **Dependencies:** `source.QAPISourceInfo`.
- **Integration role:** Uniform exception contract across parser, validator, schema construction, and CLI.
- **Risks:** `QAPISourceError.__str__` asserts `info` presence; callers must pass source context for user-facing diagnostics.
- **Study notes:** Parsing errors are extended in `parser.py` via `QAPIParseError`.

## `sources/virtualization-containers/qemu/scripts/qapi/events.py`
- **Purpose:** Generates QMP event send APIs and event enum/emitter plumbing.
- **Important symbols/config:** `gen_event_send`, `gen_param_var`, `QAPISchemaGenEventVisitor`; feature-gated output suppression via `compat_policy.<feature>_output`.
- **Dependencies:** `types.gen_enum/gen_enum_lookup`, visitors, compat policy runtime, qobject visitor runtime.
- **Integration role:** Emits event serializers and event identifiers used by runtime event emission path.
- **Risks:** Commented known collision risk between local variable names and exploded event member names; const-cast for strings could hide misuse.
- **Study notes:** Enum members are generated regardless of `ifcond` to keep target-independent event enum stability.

## `sources/virtualization-containers/qemu/scripts/qapi/expr.py`
- **Purpose:** Context-free validation and normalization of parsed schema expressions.
- **Important symbols/config:** `check_exprs` main pass; name validators (`check_name_*`), key/flag checks, `check_if`, normalization helpers (`normalize_members`, `check_features`).
- **Dependencies:** `parser.QAPIExpression`, `error.QAPISemError`, `common.c_name`, `source.QAPISourceInfo`.
- **Integration role:** Guards schema correctness before internal IR creation in `schema.py`.
- **Risks:** Strict naming and flag rules can reject legacy schemas; `allow-oob` + `coroutine` explicitly forbidden pending semantics.
- **Study notes:** Mutation is in-place; callers should assume input AST structures are normalized after validation.

## `sources/virtualization-containers/qemu/scripts/qapi/features.py`
- **Purpose:** Generates schema feature enum header/source.
- **Important symbols/config:** `QAPISchemaGenFeatureVisitor`; enum aliasing for `QAPISchemaFeature.SPECIAL_NAMES` (`deprecated`, `unstable`).
- **Dependencies:** `gen.QAPISchemaMonolithicCVisitor`, `common.c_enum_const/c_name`, schema feature collection.
- **Integration role:** Provides feature bit positions consumed by command/event/type visitor policy checks.
- **Risks:** Bit position stability matters; feature insertion order impacts generated constants.
- **Study notes:** Newer module (copyright 2024), likely introduced to centralize feature IDs.

## `sources/virtualization-containers/qemu/scripts/qapi/gen.py`
- **Purpose:** Core generation framework for output buffers, file writes, conditional wrapping, and visitor base classes.
- **Important symbols/config:** `QAPIGen*` classes, `ifcontext`, `build_params`, module naming logic in `QAPISchemaModularCVisitor`.
- **Dependencies:** `schema` visitor/entity types, `common` formatting helpers, filesystem (`os`), CLI name (`sys.argv[0]` for banners).
- **Integration role:** Shared infrastructure underlying all concrete generators.
- **Risks:** Write strategy compares only prefix of existing file (`read(len(text)+1)`), which is intentional but non-obvious; module path logic affects include graph correctness.
- **Study notes:** `start_if/end_if` wrapping avoids empty `#if/#endif` blocks and should be preserved in refactors.

## `sources/virtualization-containers/qemu/scripts/qapi/introspect.py`
- **Purpose:** Builds introspection schema tree and emits static C `QLitObject` representation.
- **Important symbols/config:** `Annotated` wrapper (ifcond/comment), `_tree_to_qlit`, `_use_type` masking, `QAPISchemaGenIntrospectVisitor`.
- **Dependencies:** schema IR classes, `gen.QAPISchemaMonolithicCVisitor`, `common.c_name/mcgen`.
- **Integration role:** Generates runtime-accessible introspection payload for QMP clients.
- **Risks:** Masking/unmasking behavior changes wire representation; recursive tree rendering has strict assumptions (e.g., no annotations on dict values).
- **Study notes:** Two-pass strategy: first gather commands/events and used types, then visit only needed types in `visit_end`.

## `sources/virtualization-containers/qemu/scripts/qapi/main.py`
- **Purpose:** CLI entrypoint for QAPI code generation.
- **Important symbols/config:** options `--builtins`, `--output-dir`, `--prefix`, `--unmask-non-abi-names`, `--backend`, `--suppress-tracing`; `create_backend`.
- **Dependencies:** `argparse`, dynamic imports (`import_module`), `schema.QAPISchema`, `backend.QAPIBackend`.
- **Integration role:** Top-level executable path (`gapi-gen`) invoked by build tooling.
- **Risks:** Dynamic backend import/instantiation broadens failure surface; prefix validation permits only `[A-Za-z_.-][A-Za-z0-9_.-]*`.
- **Study notes:** Error handling is centralized: catches `QAPIError`, emits stderr, returns process status.

## `sources/virtualization-containers/qemu/scripts/qapi/parser.py`
- **Purpose:** Tokenizer/parser for QAPI schema syntax plus documentation block parsing/validation.
- **Important symbols/config:** `QAPISchemaParser`, `QAPIExpression`, `QAPIParseError`, `QAPIDoc` model; pragma handling (`doc-required`, exception lists).
- **Dependencies:** `common.must_match`, `error.QAPISemError/QAPISourceError`, `source.QAPISourceInfo`.
- **Integration role:** Front door from raw schema text into parsed expressions/docs consumed by `expr.py` and `schema.py`.
- **Risks:** Custom lexer/parser is strict (ASCII-only strings, doc formatting rules, spacing rules, line length caps); can break on unconventional formatting.
- **Study notes:** Includes cycle detection and deduplication for `include`; docs and schema are parsed in one pass with attachment rules.

## `sources/virtualization-containers/qemu/scripts/qapi/pylintrc`
- **Purpose:** Local lint policy for QAPI scripts.
- **Important symbols/config:** disables several style/complexity warnings; `good-names-rgxs=^[_a-z][_a-z0-9]?$`; `ignore-imports=yes` for similarity checks.
- **Dependencies:** Pylint toolchain.
- **Integration role:** Keeps lint noise manageable for historically complex generator code.
- **Risks:** Disabled checks may hide maintainability issues; especially many-arguments/branches in generator-heavy modules.
- **Study notes:** Config reflects pragmatic tolerance for dense codegen logic.

## `sources/virtualization-containers/qemu/scripts/qapi/schema.py`
- **Purpose:** Main internal schema IR and semantic validation engine.
- **Important symbols/config:** large class hierarchy (`QAPISchemaType`, object/enum/alternate/command/event classes), module model, feature tracking, predefined builtins, implicit type synthesis (`q_obj_*`), `QAPISchema.check()`.
- **Dependencies:** `parser`, `expr.check_exprs`, `source`, `common` condition/code helpers, error classes.
- **Integration role:** Canonical semantic model visited by all backend generators.
- **Risks:** High complexity and heavy invariants (re-entrancy guards, clash detection, branch validation, feature count <=64); easy to introduce subtle semantic regressions.
- **Study notes:** Key pipeline is parse -> expr normalize/validate -> define entities -> semantic check -> module assignment -> visitor traversal.

## `sources/virtualization-containers/qemu/scripts/qapi/source.py`
- **Purpose:** Source-location and pragma context carrier across parser/validator/schema stages.
- **Important symbols/config:** `QAPISchemaPragma`, `QAPISourceInfo` (`fname`, `line`, `parent`, definition context).
- **Dependencies:** `copy` for immutable-ish line advancement.
- **Integration role:** Enables precise multi-include error reporting and pragma inheritance.
- **Risks:** Pragmas are shared via parent reference; mutation is intentional global behavior but can surprise if assumed per-file isolated.
- **Study notes:** `__str__` composes include stack + definition context + current location for rich diagnostics.

## `sources/virtualization-containers/qemu/scripts/qapi/types.py`
- **Purpose:** Generates C type declarations/definitions, enums, structs/unions, arrays, and free helpers.
- **Important symbols/config:** `gen_enum`, `gen_object`, `gen_variants`, cleanup generators; `QAPISchemaGenTypeVisitor`; global `objects_seen` recursion guard.
- **Dependencies:** `gen` modular visitor infrastructure, `common`, schema IR, generated visit functions for cleanup.
- **Integration role:** Produces foundational `qapi-types*` artifacts consumed by command/event/visit code.
- **Risks:** Global `objects_seen` state can be fragile if generator reused unexpectedly; recursive object emission ordering is subtle.
- **Study notes:** Implicit types (`q_*`) avoid public cleanup APIs; explicit types get `qapi_free_*` + autoptr cleanup macro.

## `sources/virtualization-containers/qemu/scripts/qapi/visit.py`
- **Purpose:** Generates visitor functions for enum/list/object/alternate serialization-deserialization and policy-gated member handling.
- **Important symbols/config:** `gen_visit_object_members`, `gen_visit_list`, `gen_visit_alternate`; `QAPISchemaGenVisitVisitor`; feature-policy checks (`visit_policy_reject/skip`).
- **Dependencies:** `types` outputs (`qapi_free_*`, structs), visitor runtime APIs, schema IR, `gen_features`.
- **Integration role:** Core runtime glue between C structs and QObjects for input/output/dealloc visitors.
- **Risks:** Complex control flow around optional/feature-conditional fields and cleanup on parse failure; memory safety depends on correct generated error paths.
- **Study notes:** Distinguish member-level visitor (`visit_type_*_members`) vs allocating wrapper (`visit_type_*`) for explicit object types.

