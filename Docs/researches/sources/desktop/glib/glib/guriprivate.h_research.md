# Research: sources/desktop/glib/glib/guriprivate.h

Source group: `group-009850-6203e7e3b0b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/glib/guri.c`

- **Purpose**
  - Implements GLib’s URI core: parsing, normalization, building, stringification, relative resolution, escaping/unescaping, and query-parameter iteration.
  - Owns the concrete `GUri` object model and lifecycle (`g_uri_ref()`/`g_uri_unref()` with atomic RC).

- **Important symbols/configuration**
  - `struct _GUri`: stores scheme/userinfo split fields, host/port/path/query/fragment, and `GUriFlags`.
  - Decode/normalize pipeline: `uri_decoder()`, `uri_decode()`, `uri_normalize()`.
  - Parse helpers: `parse_host()`, `parse_port()`, `parse_userinfo()`, `parse_ip_literal()` (IPv6 + RFC 6874 zone IDs).
  - Main parser: `g_uri_split_internal()` used by `g_uri_split*()`, `g_uri_is_valid()`, `g_uri_parse*()`.
  - RFC dot-segment resolver: `remove_dot_segments()`.
  - Build/join path: `g_uri_join_internal()`, `g_uri_join*()`, `g_uri_build*()`, `g_uri_to_string*()`.
  - Params parsing: `GUriParamsIter` runtime layout (`RealIter`), `g_uri_params_iter_*()`, `g_uri_parse_params()`.
  - Normalization knobs: `G_URI_FLAGS_ENCODED*`, `G_URI_FLAGS_PARSE_RELAXED`, `G_URI_FLAGS_SCHEME_NORMALIZE`, `G_URI_FLAGS_NON_DNS`.

- **Dependencies**
  - GLib primitives: `GString`, `GHashTable`, `GBytes`, `GError`, atomic rc-box, string/charset helpers.
  - Hostname/IP handling: `g_hostname_is_ip_address()`, `g_hostname_is_non_ascii()`, `g_hostname_to_ascii()`.
  - UTF-8 validation/decoding assumptions via `g_utf8_validate()` and `g_utf8_get_char_validated()` paths.

- **Integration role**
  - Central implementation behind `guri.h` public API.
  - Bridges low-level escaping (`_uri_encoder` in `guriprivate.h`) and public URI/query APIs used across GLib/GIO consumers.

- **Risks / edge cases**
  - Flag misuse can change semantics: double-decoding risk if callers don’t use `G_URI_FLAGS_ENCODED*` correctly.
  - `G_URI_FLAGS_PARSE_RELAXED` intentionally accepts malformed input; safer for ingestion, weaker for strict validation.
  - Scheme normalization only covers selected schemes/ports; not full canonical equivalence.
  - Explicitly not WHATWG URL and not safe for anti-homograph display/security decisions.
  - Query parsing requires `=` per pair; malformed separators/empty segments raise errors.

- **Study notes**
  - Read this file as three layers: `split_internal` parser, RFC-relative-resolution path, then join/stringify symmetry.
  - Track where flags are masked/forced (notably host decoding and query/fragment encoded variants).

---

## FILE: `sources/desktop/glib/glib/guri.h`

- **Purpose**
  - Public API contract for `GUri`: type declarations, flags/enums, parse/build/accessor functions, parameter parsing APIs, and URI error domain.

- **Important symbols/configuration**
  - `GUriFlags`: strictness, encoded-component behavior, userinfo splitting, non-DNS host handling, scheme normalization.
  - `GUriHideFlags`: selective redaction for `g_uri_to_string_partial()`.
  - `GUriParamsFlags`: case-insensitive keys, `+` as space (`WWW_FORM`), relaxed parsing.
  - `GUriError` + `G_URI_ERROR` quark: structured parse/build failure reporting.
  - Reserved-char macros: canonical sets for path/userinfo escaping logic.
  - `GUriParamsIter` public opaque-ish struct (fixed dummy layout for ABI stability).

- **Dependencies**
  - GLib core types/macros (`gtypes.h`, `GError`, `GHashTable`, `GBytes`).
  - Versioned availability macros (`GLIB_AVAILABLE_IN_*`) define API surface across GLib releases.

- **Integration role**
  - Stable interface consumed by external applications/libraries; implementation lives in `guri.c`.
  - Documents behavior expectations that directly drive parser/encoder branch choices.

- **Risks / edge cases**
  - Behavior varies significantly by flags; wrong defaults can silently alter decoded content.
  - `G_URI_HIDE_PASSWORD`/`AUTH_PARAMS` only effective if URI was parsed with corresponding split flags.
  - Availability macros can cause portability issues if targeting older GLib.

- **Study notes**
  - Treat this header as the behavioral map; cross-check each enum bit against `g_uri_split_internal()` and `g_uri_join_internal()` for exact runtime effects.

---

## FILE: `sources/desktop/glib/glib/guriprivate.h`

- **Purpose**
  - Internal/private declaration for `_uri_encoder()` used by URI internals.

- **Important symbols/configuration**
  - `_uri_encoder(GString *out, const guchar *start, gsize length, const gchar *reserved_chars_allowed, gboolean allow_utf8)`.

- **Dependencies**
  - GLib `GString`, `guchar`, `gsize` types (`gtypes.h`).

- **Integration role**
  - Private cross-unit contract used by URI escaping paths; not public API.
  - Keeps URI encoder reusable without exposing it in stable headers.

- **Risks / edge cases**
  - Private header: ABI/API not guaranteed for external consumers.
  - `allow_utf8` and reserved-char set must match caller context to avoid over/under-escaping.

- **Study notes**
  - Read with `guri.c`’s `_uri_encoder()` implementation and public wrappers `g_uri_escape_bytes()`/`g_uri_escape_string()`.

---

## FILE: `sources/desktop/glib/glib/gutf8.c`

- **Purpose**
  - Core UTF-8 utility/conversion implementation for GLib: navigation, validation, substringing, reversal, and conversion between UTF-8/UTF-16/UCS-4.

- **Important symbols/configuration**
  - Macros/tables: `UTF8_COMPUTE`, `UTF8_GET`, `UNICODE_VALID`, `utf8_skip_data`, `g_utf8_skip`.
  - Validation engine: `utf8_verify_ascii()`, `utf8_verify()`, public `g_utf8_validate*()`.
  - Character extraction: `g_utf8_get_char()`, `g_utf8_get_char_validated()`, internal `g_utf8_get_char_extended()`.
  - Navigation/offset APIs: `g_utf8_find_prev_char()`, `g_utf8_find_next_char()`, `g_utf8_offset_to_pointer()`, `g_utf8_pointer_to_offset()`.
  - Conversion APIs: `g_utf8_to_ucs4*`, `g_ucs4_to_utf8`, `g_utf16_to_utf8`, `g_utf16_to_ucs4`, `g_utf8_to_utf16`, `g_ucs4_to_utf16`.
  - Recovery path for bad input: `g_utf8_make_valid()` and private UTF-8→UTF-16 “make valid” helpers.

- **Dependencies**
  - GLib conversion/error infra (`gconvert.h`, `G_CONVERT_ERROR`), string/memory helpers, platform conditionals.
  - Widely depended on by higher-level parsing code (including URI decoding validity checks).

- **Integration role**
  - Foundational text correctness layer across GLib; URI code relies on it to reject invalid UTF-8 when not operating in encoded/raw mode.

- **Risks / edge cases**
  - Some “fast” APIs assume valid input (`g_utf8_to_ucs4_fast`, `g_utf8_get_char`) and can misbehave on malformed data.
  - Partial-input semantics depend on `items_read`/length contract; callers must handle `(gunichar)-1` vs `(gunichar)-2` correctly.
  - `g_utf8_validate_len()` always fails on embedded NUL in checked span by design.
  - Legacy 5/6-byte decode paths exist in low-level code; Unicode-validity enforcement happens in validated variants.

- **Study notes**
  - Distinguish strictly validated APIs from performance-oriented assumptions.
  - For bug hunts, start at `g_utf8_get_char_extended()` + `utf8_verify()`; most conversion error behavior flows from these.

