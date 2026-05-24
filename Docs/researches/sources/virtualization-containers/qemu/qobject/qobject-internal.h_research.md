# Research: sources/virtualization-containers/qemu/qobject/qobject-internal.h

Source group: `group-036572-f90b35be72ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/qobject/block-qdict.c`
- **Purpose:** Block-layer-focused `QDict` utilities for key defaulting, flattening/nesting transforms, array-like key splitting, key renaming/joining, and visitor prep for legacy “flat confused” key/value input.
- **Important symbols/config:** `qdict_flatten()`, `qdict_array_split()`, `qdict_crumple()`, `qdict_array_entries()`, `qdict_join()`, `qdict_rename_keys()`, `qobject_input_visitor_new_flat_confused()`, plus escape rule `..` in flattened keys.
- **Dependencies:** Core QObject types (`QDict`, `QList`, `QNum`, `QString`, `QBool`), `qobject-input-visitor`, `qemu_strtoi64`, `strstart`, `Error`.
- **Integration role:** Bridge between legacy block option syntax (flat dotted keys / stringly typed scalars) and structured QAPI visitor consumption.
- **Risks:** Recursive flatten/crumple complexity; subtle key-collision semantics; list/dict ambiguity and contiguous-index validation; some loops rely on huge bounds (`UINT_MAX`) with early breaks.
- **Study notes:** Understand round-trip intent between `qdict_flatten()` and `qdict_crumple()` and special block-only coercion in `qdict_crumple_for_keyval_qiv()` (`bool -> on/off`, numeric -> string).

## `sources/virtualization-containers/qemu/qobject/json-lexer.c`
- **Purpose:** Stateful JSON tokenizer with RFC-8259 baseline plus QEMU extensions (single quotes, extra escape, optional interpolation).
- **Important symbols/config:** DFA table `json_lexer[][256]`, states `IN_*`, token caps `MAX_TOKEN_SIZE`, LOOKAHEAD bit, `IN_START` vs `IN_START_INTERP`.
- **Dependencies:** `json-parser-int.h` token enums/callback contract, GLib `GString`.
- **Integration role:** Feeds tokens to streamer/parser incrementally via `json_message_process_token()`.
- **Risks:** Accepts broader lexical forms and defers strict validation to parser; recovery mode behavior can hide upstream framing issues; token truncation guard is security-critical.
- **Study notes:** Read `next_state()` + `json_lexer_feed_char()` loop to understand flush/lookahead mechanics and why structural chars are emitted correctly.

## `sources/virtualization-containers/qemu/qobject/json-parser-int.h`
- **Purpose:** Internal contract between lexer, streamer, and parser.
- **Important symbols/config:** `JSONTokenType` values (notably `JSON_ERROR==0`, token range starts at 100), forward `JSONToken`, function prototypes.
- **Dependencies:** Public `qobject/json-parser.h`.
- **Integration role:** Keeps enum/layout assumptions synchronized with lexer compile-time assertions.
- **Risks:** Enum value drift would silently break DFA/state assumptions.
- **Study notes:** The explicit numeric gaps are intentional and coupled to lexer table indexing constraints.

## `sources/virtualization-containers/qemu/qobject/json-parser.c`
- **Purpose:** Recursive-descent parser from token queue into QObject tree with optional `%` interpolation.
- **Important symbols/config:** `parse_value/object/array/pair/literal/string/interpolation`, `JSONParserContext`, `parse_error()`, `json_parser_parse()`.
- **Dependencies:** QObject constructors (`QDict/QList/QNum/QString/QBool/QNull`), unicode helpers (`mod_utf8_*`), numeric parsers (`qemu_strtoi64/strtou64`), `Error`.
- **Integration role:** Converts lexer/streamer token stream into typed QObject graph for QMP/config consumers.
- **Risks:** Locale-dependent float parsing via `strtod`; interpolation is unsafe for untrusted templates; `%p` ownership semantics become indeterminate on parse failure.
- **Study notes:** String parsing validates escapes and surrogate pairs; integer path prefers exact i64/u64 before double fallback.

## `sources/virtualization-containers/qemu/qobject/json-streamer.c`
- **Purpose:** Streaming/framing layer that accumulates lexer tokens, tracks nesting, triggers parse/emit events, and enforces resource limits.
- **Important symbols/config:** Limits `MAX_TOKEN_SIZE`, `MAX_TOKEN_COUNT`, `MAX_NESTING`; counters `brace_count`, `bracket_count`; callback `emit`.
- **Dependencies:** Lexer/parser internals, `Error`, GLib `GQueue`.
- **Integration role:** Core boundary between byte-stream input and complete QObject messages in QMP-like workflows.
- **Risks:** Boundary detection relies on brace/bracket counters; malformed streams can force recovery/error churn; limits must remain aligned with operational expectations.
- **Study notes:** Parse is triggered when nesting returns to zero (or EOI), then parser state is reset and callback always receives either `json` or `err`.

## `sources/virtualization-containers/qemu/qobject/json-writer.c`
- **Purpose:** Stateful JSON serializer (compact or pretty) for QObject emission.
- **Important symbols/config:** `JSONWriter` fields (`pretty`, `need_comma`, `container_is_array`), APIs `start/end object/array`, scalar emitters, UTF-8 escaping in `quoted_str()`.
- **Dependencies:** `qobject/json-writer.h`, unicode helpers, GLib strings/byte arrays.
- **Integration role:** Backend used by higher-level QObject-to-JSON conversion.
- **Risks:** Locale-dependent double formatting and potential `Inf/NaN` output noted as non-RFC JSON.
- **Study notes:** Container stack encodes object-vs-array context; name handling only applies when current container is object.

## `sources/virtualization-containers/qemu/qobject/meson.build`
- **Purpose:** Registers qobject subsystem sources in `util_ss`.
- **Important symbols/config:** Includes core object types plus JSON lexer/parser/streamer/writer and `block-qdict.c`.
- **Dependencies:** Meson build graph.
- **Integration role:** Ensures these units are compiled/linked into QEMU utility layer.
- **Risks:** Missing/ordering edits here can cause link-time omissions.
- **Study notes:** Useful index of subsystem scope.

## `sources/virtualization-containers/qemu/qobject/qbool.c`
- **Purpose:** Boolean QObject implementation.
- **Important symbols/config:** `qbool_from_bool`, `qbool_get_bool`, `qbool_is_equal`, `qbool_destroy_obj`.
- **Dependencies:** QObject core init/refcount internals.
- **Integration role:** Primitive scalar used throughout parser, dict/list helpers, and serialization.
- **Risks:** Minimal; standard ownership/refcount discipline.
- **Study notes:** Constructor returns strong ref; equality compares raw bool value.

## `sources/virtualization-containers/qemu/qobject/qdict.c`
- **Purpose:** Hash-table-backed dictionary QObject with typed convenience accessors and iteration helpers.
- **Important symbols/config:** `tdb_hash`, buckets `QDICT_BUCKET_MAX`, CRUD (`qdict_put_obj/get/del`), typed getters/putters, iteration (`qdict_first/next`), `qdict_clone_shallow`.
- **Dependencies:** QObject primitives (`QNum/QBool/QString/QNull`) and queue macros.
- **Integration role:** Central map container for QAPI/QMP objects and many option/config paths.
- **Risks:** Typed getters assume correct type and often assert; key hash/iteration order is not stable API; replacement updates refcounts.
- **Study notes:** `qdict_put_obj` transfers ownership; `qdict_clone_shallow` refs contained values, not deep copy.

## `sources/virtualization-containers/qemu/qobject/qjson.c`
- **Purpose:** High-level QObject↔JSON glue: parse JSON text to QObject and serialize QObject to JSON text.
- **Important symbols/config:** `qobject_from_json[v]`, `qobject_from_jsonf_nofail`, `qdict_from_jsonf_nofail`, recursive `to_json()`, `qobject_to_json[_pretty]()`.
- **Dependencies:** JSON message parser stack, writer, all QObject concrete types, `Error`.
- **Integration role:** Public convenience layer used across codebase/tests for JSON handling and interpolated construction.
- **Risks:** `*_nofail` variants abort on parse errors; interpolated parsing explicitly unsafe for untrusted format strings.
- **Study notes:** `consume_json()` enforces single top-level value and converts multi-value input into error.

## `sources/virtualization-containers/qemu/qobject/qlist.c`
- **Purpose:** Ordered list QObject implementation.
- **Important symbols/config:** `qlist_new`, `qlist_append_obj`, typed appenders, `qlist_pop/peek`, `qlist_size`, equality/destroy.
- **Dependencies:** QObject primitives and QEMU queue macros.
- **Integration role:** Core JSON/QAPI array representation and container utility.
- **Risks:** Linear `qlist_size`; ownership transfer on append; callers must manage returned refs from pop/peek semantics.
- **Study notes:** `qlist_copy` is shallow (refs elements).

## `sources/virtualization-containers/qemu/qobject/qlit.c`
- **Purpose:** Literal-object helper for tests/static object declarations and comparisons.
- **Important symbols/config:** `qlit_equal_qobject`, `qobject_from_qlit`, internal dict/list comparators.
- **Dependencies:** All scalar/container QObject constructors/accessors.
- **Integration role:** Enables compact in-code literal specs and assertions against runtime QObjects.
- **Risks:** Literal dict duplicates are treated as programmer error and not checked.
- **Study notes:** `QTYPE_QNUM` literal comparison uses integer path (`qnum_get_int`), so semantics are integer-centric.

## `sources/virtualization-containers/qemu/qobject/qnull.c`
- **Purpose:** Singleton null QObject implementation.
- **Important symbols/config:** global `qnull_`, `qnull_is_equal()` always true.
- **Dependencies:** QObject base/refcount.
- **Integration role:** Canonical JSON `null` representation.
- **Risks:** Singleton is effectively indestructible (`QTYPE_QNULL` destroy path null).
- **Study notes:** `qnull()` users share same object; refcount API still used uniformly.

## `sources/virtualization-containers/qemu/qobject/qnum.c`
- **Purpose:** Numeric QObject supporting signed, unsigned, and double variants.
- **Important symbols/config:** constructors `qnum_from_int/uint/double`, conversions `qnum_get_try_*`, `qnum_to_string`, `qnum_is_equal`.
- **Dependencies:** QObject internals, C format macros.
- **Integration role:** Numeric backbone for parser/writer and typed config/data paths.
- **Risks:** Precision loss for double conversion from large integers; double/integer equality intentionally false; callers relying on implicit coercion can fail.
- **Study notes:** Equality explicitly treats non-negative i64 and equivalent u64 as equal.

## `sources/virtualization-containers/qemu/qobject/qobject-internal.h`
- **Purpose:** Internal QObject runtime hooks and shared init helper.
- **Important symbols/config:** `qobject_init()` and per-type destroy/equality function declarations.
- **Dependencies:** Public `qobject.h`.
- **Integration role:** Connective tissue between generic QObject runtime (`qobject.c`) and concrete type modules.
- **Risks:** Internal API only; mismatch between declarations and implementations would break dispatch.
- **Study notes:** `qobject_init` enforces valid type range and sets initial refcount to 1.

## `sources/virtualization-containers/qemu/qobject/qobject.c`
- **Purpose:** Core QObject dynamic dispatch for destruction and equality.
- **Important symbols/config:** compile-time offset assertions, `qdestroy[]`, `qis_equal[]`, `qobject_destroy()`, `qobject_is_equal()`.
- **Dependencies:** all concrete type modules + internal header.
- **Integration role:** Central polymorphic behavior used by refcount/unref flows and deep comparisons.
- **Risks:** Dispatch tables must stay in sync with `QType`; `QNull` special-cased as non-destructible singleton.
- **Study notes:** Equality intentionally does not short-circuit on pointer identity (supports NaN semantics).

## `sources/virtualization-containers/qemu/qobject/qstring.c`
- **Purpose:** String QObject implementation and constructors from C/GLib strings.
- **Important symbols/config:** `qstring_from_str/substr/gstring`, `qstring_get_str`, `qstring_is_equal`, destroy/unref.
- **Dependencies:** QObject internals, GLib string utilities.
- **Integration role:** Canonical text scalar used in parsing, dict keys/values, serialization.
- **Risks:** `qstring_get_str()` returns internal pointer with lifetime tied to object refcount.
- **Study notes:** `qstring_from_gstring` transfers ownership of underlying buffer from `GString` into `QString`.

