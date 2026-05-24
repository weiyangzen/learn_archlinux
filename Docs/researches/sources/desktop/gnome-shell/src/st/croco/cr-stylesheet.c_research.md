# Research: sources/desktop/gnome-shell/src/st/croco/cr-stylesheet.c

Source group: `group-010314-31ee9a093bec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/src/st/croco/cr-statement.c`
- **Purpose:** Core CSS statement layer for libcroco: parses single statements/rules from text, builds typed `CRStatement` trees/lists, serializes them back to CSS, and destroys them.
- **Important symbols/config:** `DECLARATION_INDENT_NB`; parser entrypoints like `cr_statement_*_parse_from_buf`; constructors like `cr_statement_new_*`; serializers like `cr_statement_*_to_string`; list ops (`append/prepend/unlink/get`); ownership cleanup in `cr_statement_clear/destroy`.
- **Dependencies:** `cr-parser` + `CRDocHandler` callback pipeline, `CRDeclaration`, `CRSelector`, `CRString`, `CRTerm`, `CRStyleSheet`, GLib (`GString`, `GList`, alloc helpers).
- **Integration role:** Bridge between tokenizer/parser events and stylesheet model. `CRParser` emits SAC-style callbacks, this file materializes statement objects used by `CRStyleSheet` and later cascading/serialization logic.
- **Risks:** Multiple likely correctness bugs: duplicated charset parse attempt in `cr_statement_parse_from_buf`; several parse functions check `status` after `cr_parser_try_to_skip_spaces_and_comments` without assigning return; cleanup blocks often null `sac_handler` before unref (probable leak); `cr_statement_ruleset_set_decl_list` appears wrong (clears selector pointer and never sets declaration list); some ownership/ref patterns are inconsistent across statement kinds.
- **Study notes:** This is the highest-value file for AST lifecycle understanding. Follow one full path: `parse_from_buf` -> specific parser callback chain -> statement constructor -> `to_string` -> `destroy`.

## `sources/desktop/gnome-shell/src/st/croco/cr-statement.h`
- **Purpose:** Public data model/API for CSS statements and statement subtypes (`ruleset`, `@import`, `@media`, `@page`, `@charset`, `@font-face`).
- **Important symbols/config:** `enum CRStatementType`; `struct _CRStatement` union `kind`; bidirectional list fields `next/prev`; metadata (`specificity`, `location`, `parent_sheet`, `app_data`, `croco_data`); full constructor/getter/setter/parse/serialize API.
- **Dependencies:** `cr-utils.h`, `cr-term.h`, `cr-selector.h`, `cr-declaration.h`, GLib types.
- **Integration role:** Central contract shared by parser, stylesheet, and cascade/evaluation code.
- **Risks:** Ownership comments are mixed/old vs implementation details; manual list + ownership APIs make misuse easy without strict call discipline.
- **Study notes:** Keep this header open while reading `cr-statement.c`; nearly every function maps directly to a field or subtype here.

## `sources/desktop/gnome-shell/src/st/croco/cr-string.c`
- **Purpose:** Thin wrapper around `GString` with parse-location metadata (`CRString`).
- **Important symbols/config:** `cr_string_new`, `cr_string_new_from_*`, `cr_string_dup`, `cr_string_dup2`, raw peek helpers, `cr_string_destroy`.
- **Dependencies:** GLib `GString`, `cr-utils`, `cr-parsing-location`.
- **Integration role:** Common string container for tokens, terms, selectors, and statement attributes, preserving source location.
- **Risks:** No refcount; APIs assume clear single-owner semantics. Callers must avoid double-destroy after ownership transfer.
- **Study notes:** `cr_string_dup2` is the “plain C string copy” escape hatch used heavily by serializers.

## `sources/desktop/gnome-shell/src/st/croco/cr-string.h`
- **Purpose:** Declares `CRString` structure and helpers.
- **Important symbols/config:** `struct _CRString { GString *stryng; CRParsingLocation location; }`.
- **Dependencies:** GLib, `cr-utils.h`, `cr-parsing-location.h`.
- **Integration role:** Base string type threaded through tokenizer/parser/AST.
- **Risks:** Typo-heavy comments indicate age; but ABI is simple and stable.
- **Study notes:** Treat `CRString` as “owned mutable string + source span”.

## `sources/desktop/gnome-shell/src/st/croco/cr-stylesheet.c`
- **Purpose:** Stylesheet container lifecycle + serialization/refcount utilities.
- **Important symbols/config:** `cr_stylesheet_new`, `cr_stylesheet_to_string`, `dump`, `nr_rules`, `statement_get_from_list`, `ref/unref/destroy`.
- **Dependencies:** `cr-statement` API, GLib alloc/string utilities.
- **Integration role:** Top-level holder of statement list; consumed by higher-level style engines.
- **Risks:** `ref_count` starts at zero by default; callers must follow ref/unref contract exactly. `to_string` returns `NULL` when empty instead of empty string.
- **Study notes:** Small wrapper; most real work delegated to statement APIs.

## `sources/desktop/gnome-shell/src/st/croco/cr-stylesheet.h`
- **Purpose:** Declares stylesheet object shape and public API.
- **Important symbols/config:** `enum CRStyleOrigin` (`UA`, `USER`, `AUTHOR`); `CRStyleSheet` fields (`statements`, `origin`, `parent_import_rule`, `ref_count`).
- **Dependencies:** `cr-utils.h`, `cr-statement.h`.
- **Integration role:** Ownership boundary for whole parsed CSS.
- **Risks:** Manual refcounting and mutable public struct fields increase accidental misuse risk.
- **Study notes:** `parent_import_rule` ties imported sheets back to `@import` statement nodes.

## `sources/desktop/gnome-shell/src/st/croco/cr-term.c`
- **Purpose:** Represents and parses CSS expression terms (`NUMBER`, `IDENT`, `URI`, `FUNCTION`, etc.), supports list operations and serialization.
- **Important symbols/config:** `cr_term_parse_expression_from_buf`; setters `cr_term_set_*`; linked-list ops; `cr_term_to_string`/`cr_term_one_to_string`; ref/unref/destroy.
- **Dependencies:** `cr-parser`, `cr-num`, `cr-rgb`, `cr-string`, GLib.
- **Integration role:** Value layer beneath declarations/properties.
- **Risks:** `cr_term_one_to_string` function-term path appears malformed when no params (likely missing `)` and possible leak); recursive destroy can be deep-stack on huge term lists.
- **Study notes:** `the_operator` and `unary_op` carry expression glue, not just term atom type.

## `sources/desktop/gnome-shell/src/st/croco/cr-term.h`
- **Purpose:** Declares `CRTerm` model and APIs.
- **Important symbols/config:** `enum CRTermType`, `UnaryOperator`, `Operator`; `CRTerm` union fields for `num/str/rgb` + `func_param`, linked-list pointers, `ref_count`, parse location.
- **Dependencies:** `cr-rgb.h`, `cr-num.h`, `cr-string.h`, `cr-utils.h`.
- **Integration role:** Shared type between tokenizer/parser and declaration value handling.
- **Risks:** Public struct with mutable union fields requires strict type discipline.
- **Study notes:** The type system is CSS2-oriented; modern CSS tokens may exceed this model.

## `sources/desktop/gnome-shell/src/st/croco/cr-tknzr.c`
- **Purpose:** Full CSS tokenizer implementation (lexing bytes/chars into `CRToken`), including escape handling, comments, strings, identifiers, numbers/units, at-keywords, URI, RGB, whitespace, delimiters.
- **Important symbols/config:** Private state `CRTknzrPriv` (`input`, `token_cache`, `prev_pos`, `ref_count`); parse helpers `cr_tknzr_parse_*`; central `cr_tknzr_get_next_token`; utility macros for backtracking/error handling.
- **Dependencies:** `cr-input`, `cr-token`, `cr-string`, `cr-num`, `cr-rgb`, `cr-utils`, GLib.
- **Integration role:** Front-end lexical stage feeding parser and ultimately statements/stylesheet.
- **Risks:** Error handling inconsistencies (notably `cr_tknzr_parse_rgb` returns `CR_OK` from error path); some token location propagation is inconsistent; many ASCII-specific checks (case/charset sensitivity) can diverge from modern CSS behavior.
- **Study notes:** Read this as deterministic lexer with manual backtracking. `token_cache` drives one-token pushback semantics used by parser combinators.

## `sources/desktop/gnome-shell/src/st/croco/cr-tknzr.h`
- **Purpose:** Public tokenizer API.
- **Important symbols/config:** Constructors from `CRInput`/buffer; low-level cursor read/peek/seek; token pushback (`unget`) and typed parse (`parse_token`).
- **Dependencies:** `cr-input.h`, `cr-token.h`, `cr-utils.h`.
- **Integration role:** Contract between parser and lexical stream provider.
- **Risks:** Exposes many cursor primitives; parser misuse can desync stream state.
- **Study notes:** `parse_token` is a convenience matcher on top of `get_next_token + unget`.

## `sources/desktop/gnome-shell/src/st/croco/cr-token.c`
- **Purpose:** Token object lifecycle and type-specific setters.
- **Important symbols/config:** `cr_token_clear` dispatch by `CRTokenType`; `cr_token_set_*` family for all token variants; `cr_token_destroy`.
- **Dependencies:** `cr-token.h`, `cr-string`, `cr-num`, `cr-rgb`, GLib.
- **Integration role:** Value carrier from tokenizer to parser with owned payload and source location.
- **Risks:** Manual ownership transfer everywhere; any missed nulling in callers can leak/double-free. `UNICODERANGE` intentionally not implemented.
- **Study notes:** Setters always call `cr_token_clear`, so reusing one token object is safe if callers honor ownership rules.

## `sources/desktop/gnome-shell/src/st/croco/cr-token.h`
- **Purpose:** Declares token enums, payload union, and setter API.
- **Important symbols/config:** `enum CRTokenType`; `enum CRTokenExtraType` for typed dimensions (`px`, `deg`, `ms`, etc.); `CRToken` fields (`type`, `extra_type`, `u`, `dimen`, `location`).
- **Dependencies:** `cr-input`, `cr-num`, `cr-rgb`, `cr-string`, `cr-parsing-location`.
- **Integration role:** Shared lexical contract for tokenizer/parser boundary.
- **Risks:** Flat enum/token design is CSS2-era; extending for newer syntax likely requires careful compatibility work.
- **Study notes:** `extra_type` is essential to distinguish typed numeric tokens beyond raw number payload.

