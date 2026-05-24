# Research: sources/desktop/gnome-shell/src/st/croco/cr-parsing-location.c

Source group: `group-010313-79aadd66c2d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/src/st/croco/cr-parser.c`

- **Purpose:** Main CSS parser implementation for libcroco in GNOME Shell’s `st` stack. Parses both CSS2 grammar and CSS core grammar (for error-tolerant forward compatibility), and emits SAX-like callbacks through `CRDocHandler`.
- **Important symbols/config:**
  - `CRParserPriv` holds tokenizer, SAC handler, error stack, parser state, and flags (`use_core_grammar`, `resolve_import`, case sensitivity).
  - `enum CRParserState` tracks high-level parse phases (`TRY_PARSE_*`, `*_PARSED_STATE`).
  - Heavy macro layer (`CHECK_PARSING_STATUS*`, `READ_NEXT_CHAR`, `PEEK_NEXT_CHAR`, `RECORD_INITIAL_POS`, `SKIP_CHARS`) standardizes error flow and rewinding.
  - `RECURSIVE_CALLERS_LIMIT` bounds recursive core-grammar parsing (`any`, `block`) to avoid runaway recursion.
- **Key behavior:**
  - Implements grammar productions for stylesheet/ruleset/selector/declaration/term/import/media/page/font-face/charset.
  - Uses token stream rewind (`cr_tknzr_set_cur_pos`) on parse failure to support speculative parsing and fallback.
  - Maintains explicit parser error stack (`CRParserError`) with line/column/byte info; can dump and clear.
  - `cr_parser_parse()` switches between strict CSS2-style path and `*_core` path via `use_core_grammar`.
- **Dependencies:** `cr-tknzr`, `cr-input`, `cr-doc-handler`, `cr-term`, `cr-simple-sel`, `cr-attr-sel`, `cr-num`, GLib containers/memory (`GList`, `g_return_*`, `g_strdup`, etc.).
- **Integration role:** Central bridge from raw stylesheet bytes to structured selector/declaration objects and event callbacks consumed by higher style-engine layers.
- **Risks:**
  - Macro-heavy control flow (`goto error`) is hard to audit for ownership/refcount correctness.
  - Mixed strict/fallback parsing can hide malformed input behavior differences.
  - Manual token unget/rewind logic is fragile under future grammar edits.
  - Known TODO/FIXME areas (`parse_block_core` note, stylesheet splitting TODO, import resolve TODO).
- **Study notes:** Start from `cr_parser_parse()` → `cr_parser_parse_stylesheet()`; then trace `cr_parser_parse_ruleset()` and `cr_parser_parse_declaration()` for the core data path. Compare with `*_core` functions to understand recovery strategy.

---

## `sources/desktop/gnome-shell/src/st/croco/cr-parser.h`

- **Purpose:** Public API for `CRParser` (opaque parser object).
- **Important symbols/config:**
  - Opaque types: `CRParser`, `CRParserPriv`.
  - Constructor family: `cr_parser_new`, `_new_from_buf`, `_new_from_input`.
  - Parse entrypoints: `cr_parser_parse`, `cr_parser_parse_buf`.
  - Grammar mode toggle: `cr_parser_set/get_use_core_grammar`.
  - Public production parsers exposed for reuse: `parse_term`, `parse_expr`, `parse_declaration`, `parse_ruleset`, `parse_import`, etc.
- **Dependencies:** `cr-input.h`, `cr-tknzr.h`, `cr-doc-handler.h`, `cr-utils.h`, GLib.
- **Integration role:** Contract used by callers to parse full stylesheets or specific productions and attach SAC handlers.
- **Risks:** Broad public surface for internal grammar routines increases coupling; callers can depend on behavior that may be parser-internal in design.
- **Study notes:** Map each exported function to its implementation in `cr-parser.c` and identify which are intended for incremental parsing vs full-document parse.

---

## `sources/desktop/gnome-shell/src/st/croco/cr-parsing-location.c`

- **Purpose:** Utility implementation for source location tracking (line/column/byte offset).
- **Important symbols/config:**
  - Lifecycle helpers: `cr_parsing_location_new/init/destroy`.
  - Struct copy: `cr_parsing_location_copy`.
  - Serialization: `cr_parsing_location_to_string` with bitmask filtering.
  - Output helper: `cr_parsing_location_dump(FILE*)`.
- **Dependencies:** `cr-parsing-location.h`, GLib strings/memory, `string.h`.
- **Integration role:** Used throughout parser/tokenizer and AST-like objects (`CRSelector`, `CRPseudo`, `CRRgb`) to preserve source positions for diagnostics and callbacks.
- **Risks:** Uses `%d` formatting for `guint` fields (works on common ABIs but still format-type sensitivity); otherwise straightforward.
- **Study notes:** Check where `CRParsingLocation` gets populated (mostly token locations and parser location snapshots) to understand diagnostic fidelity.

---

## `sources/desktop/gnome-shell/src/st/croco/cr-parsing-location.h`

- **Purpose:** Declares `CRParsingLocation` data model and helper APIs.
- **Important symbols/config:**
  - `struct _CRParsingLocation { line, column, byte_offset }`.
  - `enum CRParsingLocationSerialisationMask` (`DUMP_LINE`, `DUMP_COLUMN`, `DUMP_BYTE_OFFSET`).
- **Dependencies:** `cr-utils.h` (for `CRStatus`), GLib macros via includes.
- **Integration role:** Shared low-level metadata type attached to parser outputs and selector/value objects.
- **Risks:** Minimal; plain POD struct with manual lifecycle helpers.
- **Study notes:** Useful to standardize all user-facing parse errors with consistent location serialization.

---

## `sources/desktop/gnome-shell/src/st/croco/cr-pseudo.c`

- **Purpose:** Implements pseudo-selector object (`:hover`, `:nth-child(...)`-style representation at this layer).
- **Important symbols/config:**
  - `cr_pseudo_new`, `cr_pseudo_destroy`.
  - `cr_pseudo_to_string` handles `IDENT_PSEUDO` and `FUNCTION_PSEUDO`.
  - `cr_pseudo_dump` writes serialized form to `FILE*`.
- **Dependencies:** `cr-pseudo.h`, GLib string utilities, `CRString` ownership conventions.
- **Integration role:** Built during selector parsing in `cr_parser_parse_simple_selector`, then embedded in `CRAdditionalSel`.
- **Risks:** String assembly assumes internal `CRString` validity (`name->stryng` chain); malformed ownership elsewhere can surface here.
- **Study notes:** Pair with parser pseudo branch (token `:` then IDENT/FUNCTION path) to see full creation-to-serialization flow.

---

## `sources/desktop/gnome-shell/src/st/croco/cr-pseudo.h`

- **Purpose:** Declares pseudo-selector types and API.
- **Important symbols/config:**
  - `enum CRPseudoType { IDENT_PSEUDO, FUNCTION_PSEUDO }`.
  - `CRPseudo` fields: `type`, `name`, `extra`, `location`.
- **Dependencies:** `cr-attr-sel.h` (for shared string/type ecosystem), `cr-parsing-location.h`, GLib.
- **Integration role:** Structural element in selector specialization logic.
- **Risks:** No encapsulation of fields; direct struct access by consumers can create invariants drift.
- **Study notes:** Confirm expected `extra` semantics for function pseudos (currently single ident argument in parser path).

---

## `sources/desktop/gnome-shell/src/st/croco/cr-rgb.c`

- **Purpose:** Color parsing/normalization utilities for CSS terms into `CRRgb`.
- **Important symbols/config:**
  - Large static sorted-ish color table `gv_standard_colors` (named colors).
  - Constructors/setters: `cr_rgb_new`, `_new_with_vals`, `_set`, `_set_from_rgb/name/hex_str/term`.
  - Conversion helpers: `cr_rgb_compute_from_percentage`, `cr_rgb_to_string`, `cr_rgb_parse_from_buf`.
  - `cr_rgb_set_from_term` supports `TERM_RGB`, `TERM_IDENT`, `TERM_HASH`.
- **Dependencies:** `cr-rgb.h`, `cr-term.h`, `cr-parser.h`, GLib, C stdlib (`bsearch`), string APIs.
- **Integration role:** Converts parsed CSS value terms into concrete RGB values for style computation.
- **Risks:**
  - `bsearch` requires table sorted by comparator order; if list order drifts, named lookup silently fails for some colors.
  - Hex parsing accepts `a-z`/`A-Z` beyond `f` as valid nibble math, producing non-standard values instead of rejecting.
  - `cr_rgb_parse_from_buf` returns `result` even if final `status` failed after allocation path; callers should validate indirectly.
- **Study notes:** Verify color-table ordering and tighten hex validation (`[0-9a-fA-F]`) before relying on strict CSS conformance.

---

## `sources/desktop/gnome-shell/src/st/croco/cr-rgb.h`

- **Purpose:** Public API for RGB color object and conversions.
- **Important symbols/config:**
  - `CRRgb` fields: optional `name`, `red/green/blue`, `is_percentage`, `location`.
  - APIs for term-based, name-based, hex-based, and direct assignment.
- **Dependencies:** `cr-utils.h`, `cr-parsing-location.h`, forward declaration of `struct _CRTerm`.
- **Integration role:** Common color value representation consumed by parser-term logic and downstream style evaluation.
- **Risks:** Exposed mutable struct invites external mutation bypassing validation.
- **Study notes:** Prefer API setters over direct field writes when integrating new call sites.

---

## `sources/desktop/gnome-shell/src/st/croco/cr-selector.c`

- **Purpose:** Implements selector list container (`CRSelector`) and serialization/refcounting.
- **Important symbols/config:**
  - List operations: `cr_selector_new/append/prepend/append_simple_sel`.
  - Serialization: `cr_selector_to_string`, `cr_selector_dump`.
  - Lifetime: `cr_selector_ref/unref/destroy`.
- **Dependencies:** `cr-selector.h`, `cr-parser.h`, `cr-simple-sel` APIs, GLib.
- **Integration role:** Represents comma-separated selector groups produced by parser; passed through SAC callbacks.
- **Risks:**
  - Manual doubly-linked list memory handling is nontrivial; correctness depends on strict ownership discipline.
  - `cr_selector_prepend` assumes non-NULL `a_this` when assigning `a_this->prev`.
- **Study notes:** Track refcount transitions in `cr_parser_parse_ruleset` callbacks to avoid double-free or leaks in consumers.

---

## `sources/desktop/gnome-shell/src/st/croco/cr-selector.h`

- **Purpose:** Declares selector list model and APIs.
- **Important symbols/config:**
  - `CRSelector` includes `simple_sel`, `next/prev`, `location`, `ref_count`.
  - Functions for list management, dump/serialize, manual refcounting.
- **Dependencies:** `cr-simple-sel.h`, `cr-parsing-location.h`, `cr-utils.h`.
- **Integration role:** Public selector abstraction for parser output and style-rule handling.
- **Risks:** Public struct encourages direct pointer/link manipulation; misuse can corrupt list/refcount invariants.
- **Study notes:** Treat as owning container for `CRSimpleSel`; confirm ownership transfers at append points.

---

## `sources/desktop/gnome-shell/src/st/croco/cr-simple-sel.c`

- **Purpose:** Implements simple selector chain (`type`, universal, class/id/attr/pseudo additions, combinators) and specificity computation.
- **Important symbols/config:**
  - Constructors/list ops: `cr_simple_sel_new`, `append/prepend`.
  - Serialization: `cr_simple_sel_to_string`, `cr_simple_sel_one_to_string`, `dump`.
  - Specificity: `cr_simple_sel_compute_specificity` computes packed value `a*1,000,000 + b*1,000 + c`.
  - Recursive destructor `cr_simple_sel_destroy`.
- **Dependencies:** `cr-simple-sel.h`, `cr-additional-sel` APIs, GLib.
- **Integration role:** Core selector unit produced by parser and wrapped by `CRSelector`.
- **Risks:**
  - Specificity logic has pseudo-element handling assumptions via `PSEUDO_CLASS_ADD_SELECTOR` path; correctness depends on upstream pseudo classification.
  - Recursive destroy on long chains could grow stack (likely minor in practical CSS sizes).
- **Study notes:** Compare computed specificity against CSS2/CSS2.1 examples to validate edge cases (pseudo-elements/classes, universal selectors).

---

## `sources/desktop/gnome-shell/src/st/croco/cr-simple-sel.h`

- **Purpose:** Declares simple selector structure, combinators, and APIs.
- **Important symbols/config:**
  - `enum Combinator`: `COMB_WS`, `COMB_PLUS`, `COMB_GT`.
  - `enum SimpleSelectorType`: `UNIVERSAL_SELECTOR`, `TYPE_SELECTOR`.
  - `CRSimpleSel` fields include `name`, `add_sel` list, `specificity`, links, `location`.
- **Dependencies:** `cr-additional-sel.h`, `cr-parsing-location.h`, GLib/std I/O.
- **Integration role:** Fundamental selector node type used across parser, selector container, and serialization.
- **Risks:** Field `is_case_sentive` (typo in name) indicates legacy API debt; direct external writes can bypass intended invariants.
- **Study notes:** Read alongside `cr_parser_parse_simple_selector` to understand how tokens map into `type_mask`, `combinator`, and `add_sel`.

