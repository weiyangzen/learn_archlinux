# Research: sources/desktop/gnome-shell/src/st/croco/cr-additional-sel.h

Source group: `group-010312-2bbce9d22306`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/src/st/croco/cr-additional-sel.c`
- **Purpose:** Implements `CRAdditionalSel`, a doubly-linked list node for non-type CSS selector suffixes (`.class`, `#id`, `:pseudo`, `[attr]`).
- **Important symbols:** `cr_additional_sel_new*`, `append/prepend`, `cr_additional_sel_to_string`, `cr_additional_sel_destroy`, `enum AddSelectorType`.
- **Dependencies:** GLib allocation/string APIs; croco types `CRString`, `CRPseudo`, `CRAttrSel` and their `*_to_string`/`*_destroy`.
- **Integration role:** Used by selector model/serializer so parsed selector AST can be emitted back to CSS text and freed.
- **Risks:** `to_string` for attribute selectors appends `'['` before conversion and may leave unmatched bracket if conversion fails; `destroy` recursively frees `next` chain (safe when called on head, risky ownership expectations if called on interior nodes).
- **Study notes:** Data structure is list-of-additional-parts; ownership is per `type` union arm and must match parser construction.

## `sources/desktop/gnome-shell/src/st/croco/cr-additional-sel.h`
- **Purpose:** Public type/API for additional selectors.
- **Important symbols/config:** `enum AddSelectorType`, `union CRAdditionalSelectorContent`, `struct _CRAdditionalSel` with `next/prev/location`.
- **Dependencies:** `cr-attr-sel.h`, `cr-pseudo.h`, `cr-utils.h`, GLib.
- **Integration role:** Shared contract between parser/object-model builder and serializer/destructor paths.
- **Risks:** Header self-includes `cr-additional-sel.h` (harmless due `#pragma once`, but noisy/odd); enum values are bit-like but code uses them as discrete tags.
- **Study notes:** `location` is captured but not manipulated here; likely filled by parser for diagnostics.

## `sources/desktop/gnome-shell/src/st/croco/cr-attr-sel.c`
- **Purpose:** Implements attribute selector node/list (`[name]`, `[name="v"]`, etc.).
- **Important symbols:** `cr_attr_sel_new`, `append/prepend_attr_sel`, `cr_attr_sel_to_string`, `cr_attr_sel_destroy`, `enum AttrMatchWay` handling.
- **Dependencies:** GLib + `CRString` and `cr_string_destroy`.
- **Integration role:** Nested inside `CRAdditionalSel` as `ATTRIBUTE_ADD_SELECTOR`, contributing selector serialization and cleanup.
- **Risks:** `prepend` does not return new head (only status), so caller must manually track list head; serialization joins list entries with spaces, which can be semantically different from multiple bracketed selectors.
- **Study notes:** `destroy` recurses through `next`, so lifecycle is head-owned list semantics.

## `sources/desktop/gnome-shell/src/st/croco/cr-attr-sel.h`
- **Purpose:** Public declaration for attribute selector structures and APIs.
- **Important symbols/config:** `enum AttrMatchWay` (`SET`, `EQUALS`, `INCLUDES`, `DASHMATCH`), `struct _CRAttrSel` with `name/value/match_way/next/prev/location`.
- **Dependencies:** `cr-string.h`, `cr-parsing-location.h`, GLib.
- **Integration role:** Input to selector parsing and output serialization in selector subsystem.
- **Risks:** API asymmetry vs other list APIs (append/prepend return status, not node pointer) increases caller error probability.
- **Study notes:** Model is list-capable even though most CSS selectors use one attribute condition per `[]`.

## `sources/desktop/gnome-shell/src/st/croco/cr-cascade.c`
- **Purpose:** Implements CSS cascade container across origin buckets (author/user/UA stylesheets).
- **Important symbols:** `CRCascadePriv::sheets[3]`, `cr_cascade_get_sheet`, `cr_cascade_set_sheet`, `ref/unref/destroy`.
- **Dependencies:** `CRStyleSheet` refcount API (`cr_stylesheet_ref/unref`), origin enum (`ORIGIN_*`, `NB_ORIGINS`).
- **Integration role:** Runtime composition layer that resolves stylesheet origin grouping before style resolution.
- **Risks:** `ref_count` starts at 0; using `unref` on a newly created cascade destroys immediately unless caller explicitly refs first; API can be misused if users assume GObject-style initial ref=1.
- **Study notes:** `set_sheet` mutates `a_sheet->origin`, so the same stylesheet object should not be shared across cascades with different origins.

## `sources/desktop/gnome-shell/src/st/croco/cr-cascade.h`
- **Purpose:** Public API for cascade object.
- **Important symbols/config:** Opaque `CRCascadePriv`; `cr_cascade_new/get_sheet/set_sheet/ref/unref/destroy`.
- **Dependencies:** `cr-stylesheet.h` for `CRStyleSheet` and `CRStyleOrigin`.
- **Integration role:** Entry point for higher-level style engines to supply per-origin style sheets.
- **Risks:** Exposes manual ref lifecycle without strong guardrails.
- **Study notes:** Struct is minimal (`priv` pointer only), indicating strict encapsulation of implementation details.

## `sources/desktop/gnome-shell/src/st/croco/cr-declaration.c`
- **Purpose:** Implements CSS declaration nodes/lists (`property: value [!important]`) including parsing from buffers and serialization.
- **Important symbols:** `cr_declaration_new`, parse helpers (`parse_from_buf`, `parse_list_from_buf`), list ops (`append/prepend/unlink`), string/dump helpers, `ref/unref/destroy`.
- **Dependencies:** `cr-parser`, `cr-statement`, `cr-term`, `cr-string`, tokenizer APIs.
- **Integration role:** Core representation attached to rulesets/font-face/page statements; used by OM parser callbacks and output/dump paths.
- **Risks:** `destroy` algorithm assumes head-owned list; calling on interior nodes can corrupt/free unexpected nodes (and can double-free); ownership semantics are subtle (`new` takes ownership of `property/value` but also refs `value`).
- **Study notes:** `unlink` updates parent statement’s `decl_list` head when needed, which is critical for safe in-place mutation.

## `sources/desktop/gnome-shell/src/st/croco/cr-declaration.h`
- **Purpose:** Public declaration list model and API.
- **Important symbols/config:** `struct _CRDeclaration` fields (`property`, `value`, `parent_statement`, links, `important`, `ref_count`, `location`), parse/list/string/ref APIs.
- **Dependencies:** `cr-term.h`, `cr-parsing-location.h`, `cr-utils.h`.
- **Integration role:** Shared data contract across parser, OM builder, stylesheet statements, and serialization.
- **Risks:** Exposes struct fields publicly, so external code can violate list/ref invariants.
- **Study notes:** Includes reserved pointers (`rfu0..rfu3`) for ABI evolution.

## `sources/desktop/gnome-shell/src/st/croco/cr-doc-handler.c`
- **Purpose:** Implements SAC-style document event handler object used by parser callbacks.
- **Important symbols:** context/result getters/setters, `cr_doc_handler_set_default_sac_handler`, `associate_a_parser`, `ref/unref/destroy`.
- **Dependencies:** `cr-parser.h` types, GLib allocation/utilities.
- **Integration role:** Callback bridge between low-level parser and higher-level consumers like OM parser.
- **Risks:** `priv` is allocated but not zero-initialized in constructor; `context/result/parser` may contain garbage until explicitly set; default handler reset omits some callbacks (`charset`, `import_style_result`), so reusing handlers can leave stale function pointers.
- **Study notes:** Designed for extensibility (`app_data` + private context/result channels).

## `sources/desktop/gnome-shell/src/st/croco/cr-doc-handler.h`
- **Purpose:** Defines full SAC callback interface for CSS parsing events.
- **Important symbols/config:** Large callback table (`start_document`, `import_style`, `start_selector`, `property`, `start_media`, `error`, etc.), `resolve_import`, `ref_count`.
- **Dependencies:** `cr-input.h`, `cr-stylesheet.h`, GLib.
- **Integration role:** Central parser extension point; OM parser and potentially other consumers install event handlers here.
- **Risks:** Many callbacks are nullable function pointers; parser/caller must null-check consistently.
- **Study notes:** API models CSS grammar phases and at-rules explicitly, making it suitable for both AST and streaming consumers.

## `sources/desktop/gnome-shell/src/st/croco/cr-input.c`
- **Purpose:** Implements UTF-8 byte/char input stream abstraction over memory buffer, with cursor and parsing location tracking.
- **Important symbols:** `read_byte/read_char`, `peek_char/peek_byte`, `consume_*`, seek/index getters/setters, line/column/eof state functions, `CRInputPos`.
- **Dependencies:** `cr-utils` UTF-8 reader and whitespace helpers, GLib memory/status macros.
- **Integration role:** Foundation layer for tokenizer/parser; all CSS text ingestion flows through this object.
- **Risks:** Several edge-case footguns: `ref_count` starts at 0; `seek_index` disallows absolute offset 0; `peek_byte` with `CR_SEEK_CUR` can underflow when no byte has been read; docs for `consume_chars` mention negative counts but API uses unsigned `gulong`.
- **Study notes:** Maintains both byte index and logical line/column, enabling parser diagnostics via `CRParsingLocation`.

## `sources/desktop/gnome-shell/src/st/croco/cr-input.h`
- **Purpose:** Public API for memory-backed UTF-8 input stream.
- **Important symbols/config:** Opaque `CRInput`, `CRInputPos` snapshot struct, comprehensive cursor/peek/consume/seek APIs.
- **Dependencies:** `cr-utils.h`, `cr-parsing-location.h`, GLib.
- **Integration role:** Consumed directly by parser/tokenizer constructors and parsing helpers.
- **Risks:** Rich mutable API allows external callers to put stream into inconsistent states if misused (e.g., arbitrary index/eof setters).
- **Study notes:** Explicitly supports random access (`seek`, byte address retrieval), not only forward streaming.

## `sources/desktop/gnome-shell/src/st/croco/cr-num.c`
- **Purpose:** Implements numeric CSS value wrapper and serialization with unit suffixes.
- **Important symbols:** `cr_num_new`, `cr_num_new_with_val`, `cr_num_to_string`, `enum CRNumType` mapping.
- **Dependencies:** GLib string/number formatting (`g_ascii_dtostr`, `g_strdup_printf`).
- **Integration role:** Used by term/value subsystem to represent lengths, percentages, angles, time, frequency, and keywords like `auto`/`inherit`.
- **Risks:** Serialization always formats numeric prefix before suffix; for `NUM_AUTO`/`NUM_INHERIT` this can produce incorrect strings like `0auto`/`0inherit` if value default is 0; integer detection uses exact floating-point comparison.
- **Study notes:** Unit mapping includes legacy capitalization (`Hz`, `KHz`), which may differ from normalized CSS output expectations.

## `sources/desktop/gnome-shell/src/st/croco/cr-num.h`
- **Purpose:** Public numeric type declaration and enum of CSS numeric categories.
- **Important symbols/config:** `enum CRNumType` ordering note (“do not modify order”), `struct _CRNum { type, val, location }`, creation/string/destroy APIs.
- **Dependencies:** `cr-utils.h`, `cr-parsing-location.h`, GLib.
- **Integration role:** Shared value primitive for parsed expressions/terms.
- **Risks:** Enum order sensitivity suggests serialization/parser tables elsewhere may rely on numeric positions.
- **Study notes:** `location` supports precise source mapping for numeric tokens.

## `sources/desktop/gnome-shell/src/st/croco/cr-om-parser.c`
- **Purpose:** Builds CSS object model (`CRStyleSheet` + statements/declarations) by wiring SAC callbacks onto `CRParser`.
- **Important symbols:** `CROMParserPriv::parser`, callback implementations (`start_document`, `start_selector`, `property`, `end_*`, `import_style`, error handlers), `ParsingContext`.
- **Dependencies:** `cr-parser`, `cr-doc-handler`, `cr-stylesheet`, `cr-statement`, `cr-declaration`, string/list utils.
- **Integration role:** High-level parse pipeline: raw CSS input -> parser events -> concrete stylesheet AST.
- **Risks:** Context cleanup paths are uneven (`destroy_context` ignores `cur_media_stmt`; `unrecoverable_error` frees context without full teardown); `end_media` can overwrite `stylesheet->statements` with `NULL` after append failure.
- **Study notes:** Core flow is event-driven; statement assembly depends on maintaining `cur_stmt` and optional `cur_media_stmt` state machine.

## `sources/desktop/gnome-shell/src/st/croco/cr-om-parser.h`
- **Purpose:** Public API for object-model parser wrapper.
- **Important symbols/config:** `cr_om_parser_new`, `cr_om_parser_parse_buf`, convenience `cr_om_parser_simply_parse_buf`, `cr_om_parser_destroy`.
- **Dependencies:** `cr-parser.h`, `cr-cascade.h`.
- **Integration role:** Consumer-facing entry point for obtaining `CRStyleSheet*` from CSS buffers/input streams.
- **Risks:** Lifecycle semantics of returned stylesheet depend on doc-handler result ownership; callers must align with stylesheet destroy/ref conventions.
- **Study notes:** Thin API surface; most behavior is in callback setup and parser internals from `cr-om-parser.c`.

