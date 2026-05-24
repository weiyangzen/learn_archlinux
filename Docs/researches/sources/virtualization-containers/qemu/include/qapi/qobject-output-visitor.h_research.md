# Research: sources/virtualization-containers/qemu/include/qapi/qobject-output-visitor.h

Source group: `group-036445-bbf3e28ede9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/qapi/clone-visitor.h`
- **Purpose:** Defines clone-visitor constructors and high-level macros for deep-copying QAPI object graphs.
- **Important symbols/config:** `qapi_clone_visitor_new()`, `qapi_clone_members_visitor_new()`, `QAPI_CLONE(type, src)`, `QAPI_CLONE_MEMBERS(type, dst, src)`.
- **Dependencies:** `qapi/error.h` (`error_abort`), `qapi/visitor.h`, generated `visit_type_<Type>()` / `visit_type_<Type>_members()` functions.
- **Integration role:** Used by generated QAPI code and callers needing structural deep copies without manual per-field duplication.
- **Risks:** GNU statement-expression macros (`({ ... })`), casts away `const`, unsupported for scalars and objects involving `any`; misuse can cause compile/runtime issues.
- **Study notes:** Track where `QAPI_CLONE*` is invoked to see concrete object types and generated visit entry points.

### `sources/virtualization-containers/qemu/include/qapi/compat-policy.h`
- **Purpose:** Declares compatibility-policy hooks for deprecated/unstable management interfaces.
- **Important symbols/config:** global `compat_policy`, `compat_policy_input_ok()`, `qobject_input_visitor_new_qmp()`, `qobject_output_visitor_new_qmp()`.
- **Dependencies:** `qapi/error.h`, `qapi/qapi-types-compat.h`, QObject/QAPI visitor stack.
- **Integration role:** Applies `-compat` policy consistently at QMP input/output conversion boundaries.
- **Risks:** Global policy state can make behavior context-sensitive; wrong policy use can silently accept/reject fields.
- **Study notes:** Correlate with command dispatch path to see where policy checks are enforced versus skipped.

### `sources/virtualization-containers/qemu/include/qapi/dealloc-visitor.h`
- **Purpose:** Declares visitor constructor for recursive safe deallocation of QAPI trees.
- **Important symbols/config:** `qapi_dealloc_visitor_new()`, `QapiDeallocVisitor` type.
- **Dependencies:** `qapi/visitor.h`; generated `qapi_free_*()` wrappers rely on this backend.
- **Integration role:** Canonical free-path for generated QAPI pointer types, including partially built objects.
- **Risks:** Using non-dealloc visitors for cleanup can break on partial construction; this header explicitly warns about that.
- **Study notes:** Review generated `qapi_free_FOO()` bodies to see dealloc visitor invocation pattern.

### `sources/virtualization-containers/qemu/include/qapi/error-internal.h`
- **Purpose:** Internal layout of `struct Error`.
- **Important symbols/config:** fields `msg`, `err_class`, source-location metadata (`func`, `src`, `src_len`, `line`), `hint` (`GString *`).
- **Dependencies:** `ErrorClass` (from public error API), GLib `GString`.
- **Integration role:** Backing storage for the public error helpers in `error.h`/implementation.
- **Risks:** Internal ABI/layout sensitivity; direct use outside error subsystem couples callers to internals.
- **Study notes:** Understand `src/src_len` convention (possibly non-NUL-terminated source info) when reading formatting/reporting code.

### `sources/virtualization-containers/qemu/include/qapi/error.h`
- **Purpose:** Full public error-handling contract for QEMU/QAPI code.
- **Important symbols/config:** `ErrorClass`, `error_setg*`, `error_propagate*`, `error_prepend`, `error_append_hint`, reporting helpers, `ERRP_GUARD()`, `error_abort`, `error_fatal`.
- **Dependencies:** `qapi/qapi-types-error.h`, GLib cleanup macros, varargs formatting.
- **Integration role:** Standardized error flow across parsing, QMP dispatch, and subsystem APIs (`Error **errp` convention).
- **Risks:** Misusing `errp` (dereferencing without guard, double-set, wrong propagation) causes leaks/double-free/incorrect control flow; hints are HMP-side only.
- **Study notes:** Internalize the documented “rules” and `ERRP_GUARD()` conversion guidance; they encode project-wide style and safety invariants.

### `sources/virtualization-containers/qemu/include/qapi/forward-visitor.h`
- **Purpose:** Provides a visitor adapter that renames one top-level field while forwarding to another visitor.
- **Important symbols/config:** `visitor_forward_field(target, from, to)`.
- **Dependencies:** `qapi/visitor.h`.
- **Integration role:** Lightweight compatibility bridge for field renames/aliasing without duplicating full visitor logic.
- **Risks:** Only remaps expected top-level field name; wrong assumptions about nesting can yield missing/ignored data.
- **Study notes:** Check callers for precise `from`/`to` usage and whether they rely on struct-internal names being unchanged.

### `sources/virtualization-containers/qemu/include/qapi/opts-visitor.h`
- **Purpose:** Declares visitor that maps `QemuOpts` key/value options into QAPI types.
- **Important symbols/config:** `OPTS_VISITOR_RANGE_MAX` (`65536`), `opts_visitor_new(const QemuOpts *opts)`.
- **Dependencies:** `qapi/visitor.h`, `QemuOpts`.
- **Integration role:** CLI/config option ingestion path into typed QAPI structures.
- **Risks:** Explicit feature gaps (no alternates, non-integer numbers, null, arbitrary QTypes; list argument constraints); integer parsing semantics differ from other option parsers.
- **Study notes:** Pay attention to range-flattening and signed parsing behavior when debugging startup option failures.

### `sources/virtualization-containers/qemu/include/qapi/qmp-event.h`
- **Purpose:** Minimal interface for creating QMP event dictionaries.
- **Important symbols/config:** `qmp_event_build_dict(const char *event_name)`.
- **Dependencies:** `QDict`/QObject infrastructure.
- **Integration role:** Starting point for assembling event payloads before monitor/QMP emission.
- **Risks:** Header is intentionally thin; correctness depends on downstream population and send path.
- **Study notes:** Inspect implementation/callers to see required default keys and timestamp/data conventions.

### `sources/virtualization-containers/qemu/include/qapi/qmp-registry.h`
- **Purpose:** Core registry and dispatch API for QMP commands.
- **Important symbols/config:** `QmpCommand`, `QmpCommandOptions` flags (`QCO_*`), registration/find/enable/disable APIs, `qmp_dispatch()`, `qmp_error_response()`, iteration callback.
- **Dependencies:** `monitor/monitor.h`, `qemu/queue.h` (`QTAILQ`), `QDict`/`QObject`, coroutine annotations.
- **Integration role:** Central command table lifecycle + request routing and availability gating.
- **Risks:** Feature/options misconfiguration affects availability, OOB behavior, preconfig access, coroutine context expectations.
- **Study notes:** Trace command registration sites and how `features` + compat policy combine with `qmp_command_available()`.

### `sources/virtualization-containers/qemu/include/qapi/qobject-input-visitor.h`
- **Purpose:** Defines input visitors that parse `QObject` (or string) into typed QAPI objects.
- **Important symbols/config:** `qobject_input_visitor_new()`, `_new_keyval()`, `_new_str(str, implied_key, errp)`.
- **Dependencies:** `qapi/visitor.h`, JSON/keyval parser path, `Error`.
- **Integration role:** Primary deserialization layer for QMP and keyval-driven configuration parsing.
- **Risks:** Representation-specific behavior differences (JSON vs keyval, scalar typing) can produce subtle parse mismatches.
- **Study notes:** Use when mapping user-facing parse errors to object paths; header documents expected path syntax in diagnostics.

### `sources/virtualization-containers/qemu/include/qapi/qobject-output-visitor.h`
- **Purpose:** Defines output visitor converting QAPI objects to `QObject`.
- **Important symbols/config:** `qobject_output_visitor_new(QObject **result)`.
- **Dependencies:** `qapi/visitor.h`, QObject types (`QDict`, `QList`, `QNum`, etc.).
- **Integration role:** Serialization layer for QMP responses/events and internal object-to-QObject transformations.
- **Risks:** “Errors not expected” assumption can hide misuse until assertions/abort paths; requires proper `visit_complete()`.
- **Study notes:** Compare with input visitor for symmetry gaps (check_* no-op in output, handling of `any`, alternates).

### `sources/virtualization-containers/qemu/include/qapi/string-input-visitor.h`
- **Purpose:** Declares parsing visitor for limited string-based input.
- **Important symbols/config:** `string_input_visitor_new(const char *str)`.
- **Dependencies:** `qapi/visitor.h`.
- **Integration role:** Utility parser for flat integer list-oriented text inputs.
- **Risks:** Very narrow type support (no structs/alternates/null/any; only flat lists of integers except `size`), easy to over-assume capability.
- **Study notes:** Verify call sites restrict schema accordingly before selecting this visitor.

### `sources/virtualization-containers/qemu/include/qapi/string-output-visitor.h`
- **Purpose:** Declares visitor producing textual rendering from QAPI objects.
- **Important symbols/config:** `string_output_visitor_new(bool human, char **result)`; `human` toggles readable formatting.
- **Dependencies:** `qapi/visitor.h`.
- **Integration role:** Human-readable formatting path for CLI/monitor style outputs.
- **Risks:** Unsupported alternates/null/any and omitted struct fields mean output can be lossy relative to full object model.
- **Study notes:** Ensure callers always call `visit_complete()` to collect `result`.

### `sources/virtualization-containers/qemu/include/qapi/type-helpers.h`
- **Purpose:** Small helper API for common QAPI-generated types.
- **Important symbols/config:** `human_readable_text_from_str(GString *str)`, `strv_from_str_list(const strList *list)`.
- **Dependencies:** `qapi/qapi-types-common.h`, GLib string/vector allocation conventions.
- **Integration role:** Bridges generated linked-list/text wrapper types to common C/GLib forms.
- **Risks:** Allocation ownership is on caller (`g_strfreev()` or `g_auto(GStrv)`); misuse can leak.
- **Study notes:** Useful when converting QAPI list outputs to APIs expecting `char **`.

### `sources/virtualization-containers/qemu/include/qapi/util.h`
- **Purpose:** Utility enums/helpers/macros shared by QAPI-generated and hand-written code.
- **Important symbols/config:** `QapiSpecialFeature`, `QEnumLookup`, enum/bool parse helpers, `parse_qapi_name()`, list macros `QAPI_LIST_PREPEND/APPEND/LENGTH`.
- **Dependencies:** `Error`, GLib allocators, compiler `typeof` extensions.
- **Integration role:** Common primitives for enum string mapping, validation, and generic list manipulation.
- **Risks:** Macro-based list ops require correct pointer types and ownership discipline; compiler-extension reliance affects portability assumptions.
- **Study notes:** `features` bitsets in `QEnumLookup` align with compat/deprecation policy behavior.

### `sources/virtualization-containers/qemu/include/qapi/visitor-impl.h`
- **Purpose:** Internal callback contract for implementing concrete visitor backends.
- **Important symbols/config:** `VisitorType` (`INPUT/OUTPUT/CLONE/DEALLOC`), full `struct Visitor` vtable-like callback set, optional policy hooks.
- **Dependencies:** `qapi/visitor.h`, `CompatPolicy`.
- **Integration role:** Backend implementations fill this struct; public visitor helpers dispatch through it.
- **Risks:** Missing required callbacks for supported types leads to undefined behavior/assert failures; type/class mismatch can break enum/policy semantics.
- **Study notes:** Read alongside `visitor.h` to map public helper guarantees to backend obligations.

### `sources/virtualization-containers/qemu/include/qapi/visitor.h`
- **Purpose:** Public core API and semantics for QAPI graph visiting (input/output/clone/dealloc).
- **Important symbols/config:** `GenericList`, `GenericAlternate`, lifecycle (`visit_complete`, `visit_free`), structured traversal APIs, policy helpers, scalar visit APIs, `visit_is_input/dealloc`.
- **Dependencies:** `qapi/qapi-builtin-types.h`, `qapi/qapi-types-compat.h`, `QEnumLookup`/`Error` ecosystem.
- **Integration role:** Contract between generated `visit_type_*` functions and all visitor implementations; central to QAPI serialization, parsing, cloning, and freeing.
- **Risks:** Strict pairing requirements (`start_*`/`end_*`), input-only failure model, and incomplete-object caveats are common bug sources.
- **Study notes:** The long commentary is effectively the specification; keep it as primary reference when reviewing generated visit code or writing custom virtual walks.

