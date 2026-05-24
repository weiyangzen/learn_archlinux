# Research: sources/virtualization-containers/qemu/include/qobject/json-parser.h

Source group: `group-036450-d2cac4d475cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/qobject/json-parser.h`
- **Purpose**: Declares incremental JSON message parsing API for QEMU `QObject` trees, with callback-based emission.
- **Important symbols/config**:
  - `JSONLexer`: lexer state (`start_state`, `state`), current token (`GString *token`), position (`x`, `y`).
  - `JSONMessageParser`: callback `emit(opaque, QObject*, Error*)`, token queue (`GQueue tokens`), nesting counters (`brace_count`, `bracket_count`), token accounting (`token_size`), optional printf args (`va_list *ap`).
  - Lifecycle: `init` -> `feed` (stream chunks) -> `flush` -> `destroy`.
- **Dependencies**: GLib containers/strings (`GString`, `GQueue`), QEMU `QObject`, QAPI `Error`, stdarg (`va_list`).
- **Integration role**: Front door for QMP/JSON stream decoding; bridges byte streams to typed `QObject` payloads.
- **Risks**: Stateful parser misuse (missing `flush/destroy`), callback ownership/refs of emitted objects, malformed stream/nesting counter edge cases, token growth/memory pressure.
- **Study notes**: Check implementation for max token/message limits, error propagation contract, and whether `emit` is called on partial/EOF errors.

### `sources/virtualization-containers/qemu/include/qobject/json-writer.h`
- **Purpose**: Structured JSON serializer builder with optional pretty formatting.
- **Important symbols/config**:
  - Constructor/accessors: `json_writer_new(pretty)`, `json_writer_get()`, `json_writer_get_and_free()`, `json_writer_free()`.
  - Typed emitters: object/array boundaries and scalar writers (`bool/null/int64/uint64/double/str`), each optionally keyed by `name`.
  - `G_DEFINE_AUTOPTR_CLEANUP_FUNC(JSONWriter, json_writer_free)`.
- **Dependencies**: `JSONWriter` type (defined elsewhere), GLib `GString`, C numeric/boolean types.
- **Integration role**: Canonical emission path for QMP/QAPI JSON output and internal debug/diagnostic serialization.
- **Risks**: Unbalanced start/end calls, invalid context for `name` (array vs object), lifecycle confusion between `get()` and `get_and_free()`.
- **Study notes**: Verify escaping/UTF-8 handling, number formatting stability, and behavior when APIs are misordered.

### `sources/virtualization-containers/qemu/include/qobject/qbool.h`
- **Purpose**: Boolean `QObject` subtype wrapper.
- **Important symbols/config**:
  - `struct QBool { QObjectBase_ base; bool value; }`
  - APIs: `qbool_from_bool()`, `qbool_get_bool()`, `qbool_unref()`.
- **Dependencies**: Base object model via `qobject/qobject.h`.
- **Integration role**: Leaf scalar in `QDict/QList` and JSON conversion.
- **Risks**: Standard refcount ownership mistakes.
- **Study notes**: Confirm whether constructor returns strong ref (likely yes by project convention).

### `sources/virtualization-containers/qemu/include/qobject/qdict.h`
- **Purpose**: Hash-table-like dictionary `QObject` with string keys.
- **Important symbols/config**:
  - `QDICT_BUCKET_MAX 512` fixed bucket count.
  - `QDictEntry` (`key`, `QObject *value`, intrusive list link).
  - `QDict` with `size` and bucket table of `QLIST_HEAD`s.
  - Core API: create, put/get/delete, key existence, iteration (`qdict_first/next`), typed put/get helpers, shallow clone.
  - Ownership helper macro: `qdict_put(..., QOBJECT(obj))`.
- **Dependencies**: `qobject.h`, queue primitives (`qemu/queue.h`), other `QObject` subtypes (`QList`, nested `QDict`, scalar types).
- **Integration role**: Primary object-map container for QMP command/response bodies.
- **Risks**: Fixed bucket count can cause collisions/perf degradation on large maps; typed getters imply caller must ensure type/key presence; shallow clone shares nested object refs.
- **Study notes**: Inspect implementation for overwrite semantics, key duplication policy, and whether getters abort/assert or return defaults on type mismatch.

### `sources/virtualization-containers/qemu/include/qobject/qjson.h`
- **Purpose**: High-level conversion between JSON text and `QObject`.
- **Important symbols/config**:
  - Parse: `qobject_from_json(const char*, Error**)`.
  - Formatted nofail builders: `qobject_from_jsonf_nofail`, `qdict_from_jsonf_nofail` (+ `va_list` variants) with `G_GNUC_PRINTF` checks.
  - Serialize: `qobject_to_json()`, `qobject_to_json_pretty(..., bool pretty)`.
- **Dependencies**: Parser/writer infrastructure, `QObject` hierarchy, QAPI `Error`, GLib `GString`.
- **Integration role**: Convenience boundary for components needing one-shot parse/print rather than streaming APIs.
- **Risks**: `nofail` APIs may abort/fatal on invalid format/input; formatted JSON construction can hide runtime format bugs despite compile-time checks.
- **Study notes**: Verify exact failure behavior and encoding/escaping guarantees in serializer.

### `sources/virtualization-containers/qemu/include/qobject/qlist.h`
- **Purpose**: Ordered list `QObject` container.
- **Important symbols/config**:
  - `QListEntry` stores `QObject *value`; `QList` has `QTAILQ` head.
  - Append APIs (`append_obj` + typed appenders), pop/peek, emptiness/size, shallow copy.
  - Iteration macros/helpers: `QLIST_FOREACH_ENTRY`, `qlist_first`, `qlist_next`, `qlist_entry_obj`.
- **Dependencies**: `qobject.h`, `qemu/queue.h`.
- **Integration role**: JSON array representation in QMP/QAPI payloads.
- **Risks**: Ownership transfer on append/pop must be followed strictly; mutation during iteration can invalidate traversal assumptions.
- **Study notes**: Confirm whether `qlist_copy()` is deep or ref-sharing for contained objects (name suggests likely ref-based copy).

### `sources/virtualization-containers/qemu/include/qobject/qlit.h`
- **Purpose**: Literal/static initializer representation for `QObject`-like values, useful in tests/static declarations.
- **Important symbols/config**:
  - `QLitObject` tagged union keyed by `QType`.
  - `QLitDictEntry` for map literals.
  - Macros: `QLIT_QNULL/QBOOL/QNUM/QSTR/QDICT/QLIST`.
  - APIs: `qlit_equal_qobject()`, `qobject_from_qlit()`.
- **Dependencies**: `qobject.h` and `QType` enum.
- **Integration role**: Bridges compile-time-ish literals to runtime objects; supports equality checks against runtime `QObject`.
- **Risks**: Literal list/dict termination/layout conventions are not shown here; misuse can create invalid traversals if implementation expects sentinels.
- **Study notes**: Read implementation/docs to learn expected array termination rules and ownership of generated objects.

### `sources/virtualization-containers/qemu/include/qobject/qnull.h`
- **Purpose**: Null `QObject` subtype, likely singleton-backed.
- **Important symbols/config**:
  - `extern QNull qnull_;`
  - `qnull()` inline returns `qobject_ref(&qnull_)`.
  - `qnull_unref()` cleanup API.
- **Dependencies**: Base object model.
- **Integration role**: JSON `null` representation across containers and parser/serializer paths.
- **Risks**: Singleton refcount correctness is critical; callers may confuse C `NULL` pointer with `QNull` object (explicitly distinct in object model).
- **Study notes**: Cross-check with `qobject_is_equal()` behavior (NULL pointer vs QNull inequality is documented in `qobject.h`).

### `sources/virtualization-containers/qemu/include/qobject/qnum.h`
- **Purpose**: Numeric `QObject` subtype modeling QEMU JSON number semantics.
- **Important symbols/config**:
  - `QNumKind`: `QNUM_I64`, `QNUM_U64`, `QNUM_DOUBLE`.
  - Detailed comment defines parser subtype selection and conversion rules.
  - Constructors for int/uint/double, strict/try getters, string conversion.
- **Dependencies**: Base object model and std integer/float types.
- **Integration role**: Central numeric representation used by parser, dictionaries/lists, and JSON output.
- **Risks**: Precision/range conversion pitfalls (especially large ints converted to double), caller misuse of non-`try` getters on incompatible kind/range.
- **Study notes**: Validate conversion edge cases (`UINT64_MAX`, negative-to-uint, NaN/Inf handling in JSON writer/parser).

### `sources/virtualization-containers/qemu/include/qobject/qobject.h`
- **Purpose**: Core polymorphic/refcounted base for all `QObject` subtypes.
- **Important symbols/config**:
  - `QObjectBase_` (`QType type`, `size_t refcnt`) and minimal `QObject`.
  - Casting/type-check infra: `QOBJECT()`, `qobject_to(type,obj)`, `qobject_check_type()`, `QTYPE_CAST_TO_*` map with build-time guard.
  - Refcount ops: `qobject_ref`, `qobject_unref` (atomic inc/dec), destroy hook `qobject_destroy`.
  - Equality API: `qobject_is_equal`.
  - Strong vs weak reference semantics documented in header comments.
- **Dependencies**: `qemu/atomic.h`, `qapi/qapi-builtin-types.h` (`QType` enum), assertion and utility macros (`container_of`, `glue`, etc. from broader codebase).
- **Integration role**: Foundation of the entire qobject/json/qmp value system.
- **Risks**: Lifetime bugs around ownership transfer, wrong type casts if bypassing `qobject_to`, potential threading assumptions around atomic refcount vs non-thread-safe object internals.
- **Study notes**: This is the key contract file; read alongside subtype implementations to understand destructor dispatch and equality semantics per type.

### `sources/virtualization-containers/qemu/include/qobject/qstring.h`
- **Purpose**: String `QObject` subtype.
- **Important symbols/config**:
  - `struct QString { QObjectBase_ base; const char *string; }`
  - Constructors: empty, from C string, substring, from `GString`.
  - Accessor: `qstring_get_str()`, plus `qstring_unref()`.
- **Dependencies**: Base object model; GLib `GString` in constructor signature.
- **Integration role**: JSON string scalar type across parser/serializer and container values.
- **Risks**: Ownership/lifetime of internal char buffer is opaque from header; callers must treat returned `const char *` as tied to object lifetime.
- **Study notes**: Confirm whether substring indices are inclusive/exclusive and how UTF-8 boundaries are handled.

