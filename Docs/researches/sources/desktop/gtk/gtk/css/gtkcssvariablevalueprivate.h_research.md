# Research: sources/desktop/gtk/gtk/css/gtkcssvariablevalueprivate.h

Source group: `group-010569-1209e1c6ecdc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/gtk/css/gtkcss.h`
- **Purpose:** Public umbrella header for GTK CSS API surface.
- **Important symbols/config:** Defines `__GTK_CSS_H_INSIDE__` around internal header includes to satisfy include guards in public headers.
- **Dependencies:** `glib.h`, `gdkversionmacros.h`, and public CSS headers (`gtkcssenums.h`, `gtkcssenumtypes.h`, `gtkcsserror.h`, `gtkcsslocation.h`, `gtkcsssection.h`).
- **Integration role:** Entry point users include as `<gtk/css/gtkcss.h>`.
- **Risks/study notes:** Mostly structural; include-order correctness matters for API visibility macros and direct-include enforcement.

## FILE: `sources/desktop/gtk/gtk/css/gtkcssdataurl.c`
- **Purpose:** Parses RFC2397 `data:` URLs into decoded `GBytes`, optionally returning MIME type.
- **Important symbols/config:** `gtk_css_data_url_parse()`, base64 handling, URI-unescape path, optional charset conversion to UTF-8.
- **Dependencies:** GLib/GIO error APIs, i18n (`_()`), `g_base64_decode`, `g_uri_unescape_string`, `g_convert_with_fallback`.
- **Integration role:** Utility for CSS URL/resource handling where `data:` payloads must be decoded.
- **Risks:** Comment notes non-base64 path cannot represent NUL bytes (`strlen`-based size). Parameter parsing is permissive (only `base64` and `charset=` recognized). Charset conversion may replace invalid chars with `"*"`.
- **Study notes:** Error domain used is `G_IO_ERROR` with filename-style codes, not CSS-specific domain.

## FILE: `sources/desktop/gtk/gtk/css/gtkcssdataurlprivate.h`
- **Purpose:** Private declaration for data URL parser.
- **Important symbols/config:** `gtk_css_data_url_parse(const char *url, char **out_mimetype, GError **error)`.
- **Dependencies:** `gio/gio.h` for `GBytes`/`GError`.
- **Integration role:** Internal-only interface consumed by CSS parsing/resource code.
- **Risks/study notes:** Ownership contract is important: returned `GBytes` and optional `out_mimetype` are caller-managed.

## FILE: `sources/desktop/gtk/gtk/css/gtkcssenums.h`
- **Purpose:** Public enum definitions for CSS parser errors/warnings.
- **Important symbols/config:** `GtkCssParserError`, `GtkCssParserWarning`; direct-include guard requiring `<gtk/css/gtkcss.h>`.
- **Dependencies:** GLib + GDK version macros.
- **Integration role:** Shared semantic codes used with CSS error/warning quarks.
- **Risks/study notes:** Enum stability matters for ABI and diagnostics behavior.

## FILE: `sources/desktop/gtk/gtk/css/gtkcssenumtypes.c.template`
- **Purpose:** `glib-mkenums` C template generating `GType` registration functions for enums.
- **Important symbols/config:** `@enum_name@_get_type()`, `g_once_init_enter/leave`, static `GEnumValue`/`GFlagsValue` arrays.
- **Dependencies:** Generated against headers; includes `<gtkcss.h>`.
- **Integration role:** Bridges C enums to GType runtime/introspection.
- **Risks/study notes:** Thread-safe one-time init; correctness depends on template substitution and enum headers.

## FILE: `sources/desktop/gtk/gtk/css/gtkcssenumtypes.h.template`
- **Purpose:** `glib-mkenums` header template for enum GType declarations/macros.
- **Important symbols/config:** `GDK_AVAILABLE_IN_ALL` declarations, `@ENUMPREFIX@_TYPE_@ENUMSHORT@` macros, direct-include guard.
- **Dependencies:** `glib-object.h`, GDK version macros.
- **Integration role:** Public/generated API for enum type IDs.
- **Risks/study notes:** Availability annotations affect API exposure across GTK versions.

## FILE: `sources/desktop/gtk/gtk/css/gtkcsserror.c`
- **Purpose:** Defines quark providers for CSS parser error/warning domains.
- **Important symbols/config:** `gtk_css_parser_error_quark()`, `gtk_css_parser_warning_quark()`.
- **Dependencies:** GLib quark API.
- **Integration role:** Central domain identifiers used when constructing `GError`.
- **Risks/study notes:** Static-string quarks are process-global and stable once created.

## FILE: `sources/desktop/gtk/gtk/css/gtkcsserror.h`
- **Purpose:** Public declarations/macros for CSS parser error/warning domains.
- **Important symbols/config:** `GTK_CSS_PARSER_ERROR`, `GTK_CSS_PARSER_WARNING`, quark function declarations with availability macros.
- **Dependencies:** GLib + GDK version macros.
- **Integration role:** Lets callers test error domains and codes consistently.
- **Risks/study notes:** Macro indirection assumes quark functions are linked into the same ABI set.

## FILE: `sources/desktop/gtk/gtk/css/gtkcsslocation.h`
- **Purpose:** Public source-location struct for CSS streams.
- **Important symbols/config:** `GtkCssLocation` fields: absolute bytes/chars/lines and per-line offsets.
- **Dependencies:** GLib; direct-include guard.
- **Integration role:** Shared coordinate system for tokenizer/parser/section diagnostics.
- **Risks/study notes:** Consumers must treat fields as UTF-8-aware counters, not simple byte indices only.

## FILE: `sources/desktop/gtk/gtk/css/gtkcsslocationprivate.h`
- **Purpose:** Inline helpers to initialize/advance `GtkCssLocation`.
- **Important symbols/config:** `gtk_css_location_init`, `gtk_css_location_advance`, `gtk_css_location_advance_newline`.
- **Dependencies:** `gtkcsslocation.h`.
- **Integration role:** Used hot-path in tokenizer/parsing for accurate error ranges.
- **Risks/study notes:** Uses `memset` in header inline (relies on prior includes providing declaration); newline logic treats CRLF as 2 bytes and 2 chars.

## FILE: `sources/desktop/gtk/gtk/css/gtkcssparser.c`
- **Purpose:** Core CSS token-stream parser utilities, block management, error emission, value/reference parsing.
- **Important symbols/config:**
  - Constructors: `gtk_css_parser_new_for_file/bytes/token_stream`.
  - Token API: `peek/get/consume`, `start_block/end_block`, skip/resync helpers.
  - Diagnostics: `gtk_css_parser_error*`, `gtk_css_parser_warn*`.
  - Value parsing helpers: identifier/string/url/number/percentage/function parsing.
  - Variable handling: `has_references`, `parse_value_into_token_stream`, tokenizer stack for `var()` expansion.
- **Dependencies:** Tokenizer, variable value model, location helpers, GFile/GBytes APIs, generated dynamic arrays via `gdkarrayimpl.c`.
- **Integration role:** Middle layer between tokenizer and higher-level CSS property/rule parsing; also captures unresolved variable references/fallback token streams.
- **Risks:**
  - Complex control flow with recursive block/value parsing and tokenizer stack; easy to introduce desync bugs.
  - `g_assert`-heavy invariants may abort in debug builds on malformed internal states.
  - Manual ref counting plus nested tokenizers/references requires strict ownership discipline.
  - Deprecated warnings are gated by debug flag (`GTK_CSS_PARSER_DEBUG_CSS`), so runtime diagnostics vary by flags.
- **Study notes:** Understand preserved vs non-preserved token contract first; most parser recovery logic depends on that boundary.

## FILE: `sources/desktop/gtk/gtk/css/gtkcssparserprivate.h`
- **Purpose:** Private parser API contract for internal GTK CSS modules.
- **Important symbols/config:** `GtkCssParser`, `GtkCssParseOption`, full parse helper surface, error callback typedef, debug-bit constant `GTK_CSS_PARSER_DEBUG_CSS`.
- **Dependencies:** `gtkcssenums.h`, tokenizer private API, variable value private API, GIO.
- **Integration role:** Shared internal interface used by CSS property/value/rule parsers.
- **Risks/study notes:** Large API surface; many functions imply preconditions about current token state.

## FILE: `sources/desktop/gtk/gtk/css/gtkcsssection.c`
- **Purpose:** Implements boxed `GtkCssSection` representing source ranges in CSS (file/bytes + locations).
- **Important symbols/config:** Constructors (`new`, `new_with_bytes`), ref/unref, getters, `print/to_string`, boxed type registration.
- **Dependencies:** GObject boxed type API, GFile/GBytes, parser types for contextual use.
- **Integration role:** Attaches provenance/range info to parsed constructs and diagnostics.
- **Risks:**
  - `ref_count` is plain int (non-atomic), so object is not thread-safe by itself.
  - `parent` exists but setting logic is external; incorrect ownership upstream could leak or dangle.
- **Study notes:** `print()` performs file info query for display name, which can fail and falls back to `<broken file>`.

## FILE: `sources/desktop/gtk/gtk/css/gtkcsssection.h`
- **Purpose:** Public API for CSS source sections.
- **Important symbols/config:** `GtkCssSection` opaque type, constructor/getter/ref APIs, `G_DEFINE_AUTOPTR_CLEANUP_FUNC`.
- **Dependencies:** GIO, version macros, `gtkcsslocation.h`, direct-include guard.
- **Integration role:** Public-facing diagnostics/provenance API consumed by apps/tools.
- **Risks/study notes:** `new_with_bytes`/`get_bytes` are version-gated (`4.16`).

## FILE: `sources/desktop/gtk/gtk/css/gtkcssserializer.c`
- **Purpose:** Escapes raw text into valid CSS string literal form.
- **Important symbols/config:** `gtk_css_print_string(GString*, const char*, gboolean multiline)`.
- **Dependencies:** GLib `GString`, C `strcspn`.
- **Integration role:** Shared serializer helper for emitting parseable CSS output.
- **Risks/study notes:** Escapes newline/CR/FF using CSS escapes; `multiline` toggles newline formatting (`\\A\\\n` vs `\\A `).

## FILE: `sources/desktop/gtk/gtk/css/gtkcssserializerprivate.h`
- **Purpose:** Private declaration for serializer helper.
- **Important symbols/config:** `gtk_css_print_string`.
- **Dependencies:** GLib.
- **Integration role:** Internal include for modules that emit CSS text.
- **Risks/study notes:** Small API; correctness mostly in `.c` implementation.

## FILE: `sources/desktop/gtk/gtk/css/gtkcsstokenizer.c`
- **Purpose:** CSS tokenizer implementation: converts byte stream to `GtkCssToken` sequence with location tracking.
- **Important symbols/config:**
  - Token lifecycle/inspection: `gtk_css_token_clear`, `is_finite`, `is_preserved`, stringification helpers.
  - Tokenizer object: new/ref/unref/getters, save/restore checkpoints.
  - Lexing routines for whitespace, escapes, identifiers, strings, URLs, comments, numbers/dimensions, punctuation/match ops.
- **Dependencies:** GLib UTF-8/unicode helpers, math (`pow`), parser error enums/domain, location helper.
- **Integration role:** Foundational lexer consumed by `gtkcssparser.c`; defines grammar boundary behavior for the whole CSS stack.
- **Risks:**
  - Manual UTF-8 and escape processing is subtle; malformed input paths must preserve location consistency.
  - Dimension suffix is truncated to 7 chars + NUL (`dimension[8]`), so long units are clipped by design.
  - Parse errors may still return tokens (best-effort recovery), requiring parser-level robustness.
- **Study notes:** Distinction between preserved/non-preserved tokens drives parser block handling and recovery semantics.

## FILE: `sources/desktop/gtk/gtk/css/gtkcsstokenizerprivate.h`
- **Purpose:** Private tokenizer/token type definitions and API declarations.
- **Important symbols/config:** `GtkCssTokenType` enum, token unions (`string/delim/number/dimension`), tokenizer API.
- **Dependencies:** GLib and public `gtkcsslocation.h`.
- **Integration role:** Internal contract shared by parser and variable-value machinery.
- **Risks/study notes:** Macro `gtk_css_token_is` is heavily used; token union layout assumptions are central to correctness.

## FILE: `sources/desktop/gtk/gtk/css/gtkcssvariablevalue.c`
- **Purpose:** Represents custom-property value slices and reference metadata, with lifecycle/utility operations.
- **Important symbols/config:** constructors (`new`, `new_initial`), ref/unref, print/to_string, equality, transition pick, section attachment, tainting.
- **Dependencies:** `GBytes`, `GtkCssSection`, reference structs from private header.
- **Integration role:** Parser stores raw token-stream spans plus `var()` reference graph for deferred resolution.
- **Risks:**
  - Refcount is non-atomic.
  - Equality is pointer+range based (`bytes` identity + offsets), not deep textual compare.
  - `transition()` is discrete threshold (`progress < 0.5`), not interpolative.
- **Study notes:** `is_invalid` flags CSS `initial` sentinel behavior in parsed variable values.

## FILE: `sources/desktop/gtk/gtk/css/gtkcssvariablevalueprivate.h`
- **Purpose:** Private structs/APIs for variable values and embedded references.
- **Important symbols/config:** `GtkCssVariableValueReference {name,length,fallback}`, `GtkCssVariableValue` fields (`bytes`, offsets, refs, section, taint flags).
- **Dependencies:** umbrella `gtkcss.h`, tokenizer private header.
- **Integration role:** Shared internal data model for parser + style resolution code.
- **Risks/study notes:** Recursive fallback references require careful unref traversal to avoid leaks/cycles issues.

## FILE: `sources/desktop/gtk/gtk/css/meson.build`
- **Purpose:** Build manifest for GTK CSS sublibrary (public/private sources, generated enum types, install rules).
- **Important symbols/config:**
  - Public vs private source/header lists.
  - `gnome.mkenums('gtkcssenumtypes', ...)` generation from public headers/templates.
  - `static_library('gtk_css', ...)` with `-DGTK_COMPILATION` and log-domain flags.
  - `libgtk_css_dep` declared for internal dependents.
- **Dependencies:** `libm`, `glib`, `gobject`, `gio` platform dep, generated visibility/version headers.
- **Integration role:** Produces internal static lib and installs public CSS headers under `gtk-4.0/gtk/css`.
- **Risks/study notes:** Public header list directly drives generated enum type outputs; mismatches here affect ABI/introspection artifacts.

