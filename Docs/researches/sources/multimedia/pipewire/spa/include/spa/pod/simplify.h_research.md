# Research: sources/multimedia/pipewire/spa/include/spa/pod/simplify.h

Source group: `group-025560-4e21503cee4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/spa/include/spa/pod/body.h`
- **Purpose**: Low-level POD body validation and typed extraction helpers. Defines runtime checks for POD scalar/composite types and safe(ish) reads from raw/shared memory.
- **Important symbols/config**:
  - `struct spa_pod_frame` for nested build/parse context tracking.
  - `spa_pod_type_size()`: canonical minimum payload sizes per `SPA_TYPE_*`.
  - `spa_pod_choice_n_values()`: min/max element counts for each `SPA_CHOICE_*`.
  - `spa_pod_body_from_data()`: bounds/format check before exposing pod+body pointers.
  - `spa_pod_is_*` + `spa_pod_body_get_*` family for all primitive/composite types.
  - `SPA_POD_BODY_LOAD_ONCE` / `SPA_POD_BODY_LOAD_FIELD_ONCE`: atomic-ish field loads.
- **Dependencies**: `pod.h` layout/types, `atomic.h` barriers/load-once helpers, pointer macros (`SPA_PTROFF` etc.).
- **Integration role**: Core read/validation layer used by iterator/parser/compare/filter; all higher-level APIs rely on these type and bounds checks.
- **Risks**:
  - Mixed atomic/barrier patterns; comments note C-standard concerns (`long` path uses memcpy+barrier workaround).
  - Pointer-type POD (`SPA_TYPE_Pointer`) encodes raw addresses; portability/lifetime hazards.
  - Callers must still ensure lifetime and full-buffer validity.
- **Study notes**: Treat this as ground truth for POD decoding invariants (sizes, choice cardinality, string NUL requirement).

## `sources/multimedia/pipewire/spa/include/spa/pod/builder.h`
- **Purpose**: Stateful binary serializer for POD structures, including nested objects/structs/sequences/choices with alignment and overflow handling.
- **Important symbols/config**:
  - `struct spa_pod_builder`, `struct spa_pod_builder_state`, callbacks (`overflow`).
  - Frame stack ops: `push*`, `pop`, `reset`, `remove`.
  - Raw writers: `spa_pod_builder_raw[_padded]`, `pad`, `primitive[_body]`.
  - Type-specific constructors (`*_bool/int/string/array/object/...`).
  - Vararg interface: `spa_pod_builder_add[v]` + `SPA_POD_BUILDER_COLLECT`.
- **Dependencies**: `body.h` (frame/type helpers), `vararg.h` format conventions, `hook.h` callback infra.
- **Integration role**: Main writer used by filter/simplify and likely param/event construction code; counterpart to parser APIs.
- **Risks**:
  - Vararg format mismatch is easy and unsafe.
  - Overflow callback must preserve/relocate data correctly.
  - Builder can become “corrupted” (`offset > size`) if unchecked error handling.
- **Study notes**: Understand frame/flag behavior (`FIRST`, `BODY`) and alignment rules before modifying serialization paths.

## `sources/multimedia/pipewire/spa/include/spa/pod/command.h`
- **Purpose**: Thin POD-object wrapper for command messages.
- **Important symbols/config**:
  - `struct spa_command`, `struct spa_command_body`.
  - Macros: `SPA_COMMAND_TYPE`, `SPA_COMMAND_ID`, `SPA_COMMAND_INIT[_FULL]`.
- **Dependencies**: `pod.h` object body layout.
- **Integration role**: Type-safe semantic alias of object POD for command channels/protocols.
- **Risks**: Minimal logic; correctness depends on upstream object encoding/type-id consistency.
- **Study notes**: Nearly identical pattern to `event.h`; used for semantic clarity, not behavior.

## `sources/multimedia/pipewire/spa/include/spa/pod/compare.h`
- **Purpose**: POD equality/ordering/compatibility logic, including choices/ranges/flags semantics.
- **Important symbols/config**:
  - `spa_pod_compare_value()` scalar/composite comparator rules.
  - `spa_pod_compare()` recursive compare for struct/object/array/primitive PODs.
  - Compatibility helpers: `is_compatible_flags`, `is_step_of`, `is_in_range`, `is_valid_choice`.
  - `spa_pod_memcmp()` strict bytewise equivalence helper.
- **Dependencies**: `iter.h` traversal/find helpers, `builder.h` type-size logic via includes, param flags/types.
- **Integration role**: Decision engine for negotiation/filtering/simplification.
- **Risks**:
  - Floating-point direct compare (`SPA_CMP`) may be strict for negotiated values.
  - Struct compare loop appears non-terminating in shape unless iterator bounds fail; relies on `spa_pod_is_inside` failure path.
  - Returns mix of ordering and errno-like failures; callers must interpret carefully.
- **Study notes**: Choice semantics are central; verify how “default + alternatives” are interpreted across enum/range/step/flags.

## `sources/multimedia/pipewire/spa/include/spa/pod/dynamic.h`
- **Purpose**: Auto-growing wrapper around `spa_pod_builder` via overflow callback + realloc.
- **Important symbols/config**:
  - `struct spa_pod_dynamic_builder` with `extend` growth quantum.
  - `spa_pod_dynamic_builder_overflow()`, `init`, `continue`, `clean`.
  - Auto-cleanup macro `SPA_DEFINE_AUTO_CLEANUP(...)`.
- **Dependencies**: `builder.h`, cleanup utilities, libc `realloc/free`.
- **Integration role**: Scratch/temporary builder used when output size is unknown (notably in filter/simplify).
- **Risks**:
  - Internal buffer migration when initial data points into external memory.
  - `continue()` chooses fixed `4096` extend when source builder has callbacks.
- **Study notes**: Key for two-phase operations: build into dynamic temp, then copy into destination builder.

## `sources/multimedia/pipewire/spa/include/spa/pod/event.h`
- **Purpose**: Thin POD-object wrapper for event messages.
- **Important symbols/config**:
  - `struct spa_event`, `struct spa_event_body`.
  - Macros: `SPA_EVENT_TYPE`, `SPA_EVENT_ID`, `SPA_EVENT_INIT[_FULL]`.
- **Dependencies**: `pod.h`.
- **Integration role**: Semantic event envelope over generic object POD.
- **Risks**: Same as command wrapper; mostly type/id discipline.
- **Study notes**: Mirrors `command.h`; shared convention aids protocol readability.

## `sources/multimedia/pipewire/spa/include/spa/pod/filter.h`
- **Purpose**: Intersects/filters PODs (especially object properties with choice semantics) to produce compatible negotiation results.
- **Important symbols/config**:
  - `spa_pod_filter_prop()` large compatibility matrix across choice types.
  - `spa_pod_filter_part()` recursive struct/object filtering and mandatory/drop flag handling.
  - `spa_pod_filter()` public entry with optional dynamic temp builder.
  - `spa_pod_filter_object_make()` fixates valid choices into concrete defaults.
- **Dependencies**: `iter.h`, `builder.h`, `compare.h`, `dynamic.h`, param prop flags.
- **Integration role**: Core parameter negotiation primitive; likely used in capability matching.
- **Risks**:
  - Complex branch matrix; subtle behavior differences between enum/range/step/flags.
  - Mixed error meanings (`-EINVAL`, `-ENOTSUP`, etc.) may propagate into negotiation failures.
  - Direct mutation in “make/fixate” paths changes in-memory pods.
- **Study notes**: This is the most behavior-dense file; map each choice-pair branch before altering negotiation logic.

## `sources/multimedia/pipewire/spa/include/spa/pod/iter.h`
- **Purpose**: Safe iteration/traversal utilities and convenience getters over POD containers.
- **Important symbols/config**:
  - Bounds helpers: `spa_pod_is_inside`, `spa_pod_prop_is_inside`, `spa_pod_control_is_inside`.
  - Cursor helpers: `spa_pod_next`, `*_first`, `*_next`.
  - FOREACH macros for POD/struct/object/array/choice/sequence.
  - High-level helpers: `spa_pod_get_*`, `spa_pod_get_values`, property lookup/fixate checks.
- **Dependencies**: `pod.h` layout, `body.h` typed getters.
- **Integration role**: Shared traversal facade used throughout compare/filter/parser-adjacent code.
- **Risks**:
  - Macro iteration is powerful but easy to misuse with invalid sizes/types.
  - `spa_pod_get_values()` silently maps non-choice PODs to single-value semantics.
- **Study notes**: Use these helpers instead of manual pointer math to preserve bounds/alignment invariants.

## `sources/multimedia/pipewire/spa/include/spa/pod/parser.h`
- **Purpose**: Stateful deserializer/parser over POD streams with nested frame support and vararg-based extraction API.
- **Important symbols/config**:
  - `struct spa_pod_parser`, parser state/frame stack.
  - Header-safe read path: `spa_pod_parser_read_header()` with alignment+size checks.
  - Navigation: `current`, `next`, `advance`, `push/pop` struct/object/sequence frames.
  - Vararg extraction: `spa_pod_parser_get[v]`, `SPA_POD_PARSER_COLLECT_BODY`.
  - Convenience macros: `spa_pod_parser_get_object`, `spa_pod_parse_object`, etc.
- **Dependencies**: `body.h` validators/getters, `vararg.h` format conventions.
- **Integration role**: Main reader counterpart to builder for protocol/param decode.
- **Risks**:
  - Vararg type mismatches are UB-prone.
  - `-EPROTO/-ESRCH` distinction depends on optional markers and missing props.
  - Shared-memory safety relies on barriers + caller consistency.
- **Study notes**: Learn format-char contract (`b/I/i/.../V/W`) and optional `?` handling; it drives most ergonomic parse code.

## `sources/multimedia/pipewire/spa/include/spa/pod/pod.h`
- **Purpose**: Canonical POD ABI definitions: core struct layouts, size/type macros, container/value structs, choice/object/sequence/property flags.
- **Important symbols/config**:
  - Global limits/alignment: `SPA_POD_ALIGN=8`, `SPA_POD_MAX_SIZE`.
  - Core header `struct spa_pod { size, type; }` and macros for body/content access.
  - Typed wrappers (`spa_pod_int`, `spa_pod_fraction`, etc.).
  - Composite bodies: array/choice/object/struct/pointer/sequence/control/prop.
  - Property flags (`MANDATORY`, `DONT_FIXATE`, `DROP`, etc.).
- **Dependencies**: base defs and type IDs from `spa/utils/type.h`.
- **Integration role**: Foundational schema all other pod headers build upon.
- **Risks**:
  - ABI-sensitive: padding/size assumptions must stay stable.
  - Miscomputed sizes can break traversal and memory safety.
- **Study notes**: Start here when understanding any POD path; all higher APIs encode/decode this exact binary contract.

## `sources/multimedia/pipewire/spa/include/spa/pod/simplify.h`
- **Purpose**: Simplifies/merges POD structs of object alternatives into more compact forms.
- **Important symbols/config**:
  - `spa_pod_simplify_merge()` merges two object pods, allowing at most one differing property and turning it into enum-choice.
  - `spa_pod_simplify_struct()` folds sequential struct members via merge attempts.
  - `spa_pod_simplify()` public wrapper with dynamic temp builder.
- **Dependencies**: `iter.h`, `builder.h`, `dynamic.h`, `compare.h`, debug headers.
- **Integration role**: Post-processing/normalization tool for negotiated parameter sets.
- **Risks**:
  - Strict merge constraints (`count > 1` fails) may surprise callers expecting broader reduction.
  - Relies on in-buffer `memmove` after remove/merge; offset correctness is critical.
- **Study notes**: Focus on merge eligibility rules and failure codes (`-ENOENT`, `-EINVAL`, `-ENOTSUP`) to predict simplification outcomes.

## `sources/multimedia/pipewire/spa/include/spa/pod/vararg.h`
- **Purpose**: Declarative macro DSL for builder/parser vararg formats.
- **Important symbols/config**:
  - Property/control wrappers: `SPA_POD_Prop`, `SPA_POD_Propf`, `SPA_POD_Control`.
  - Choice convenience macros (`RANGE/STEP/ENUM/FLAGS`).
  - Format-spec macros for all scalar/composite/pod-body variants (`SPA_POD_Int`, `SPA_POD_PodBodyObject`, etc.).
  - Optional variants (`SPA_POD_OPT_*`) defined in parser header use this grammar.
- **Dependencies**: `pod.h` type constants and structs.
- **Integration role**: Shared contract layer between `builder_addv` and `parser_getv`.
- **Risks**:
  - Macro-driven varargs hide type expectations; compile-time checking is limited.
  - Inconsistent uppercase/lowercase specifiers are easy to misuse.
- **Study notes**: Treat this as the formal format language reference for all vararg POD APIs.

