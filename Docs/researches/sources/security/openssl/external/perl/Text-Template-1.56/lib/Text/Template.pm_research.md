# Research: sources/security/openssl/external/perl/Text-Template-1.56/lib/Text/Template.pm

Source group: `group-027013-2f8755a430d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/external/perl/Text-Template-1.56/lib/Text/Template.pm`

**Purpose**
- Core implementation of `Text::Template` v1.56: parses template text, evaluates embedded Perl fragments, and emits rendered output.
- Supports loading templates from `FILE`, `STRING`, `ARRAY`, or `FILEHANDLE`, then normalizes to internal parsed representation (`PREPARSED`).

**Important Symbols / Configuration**
- Public API:
  - Constructor: `new(TYPE => ..., SOURCE => ..., PREPEND => ..., BROKEN => ..., DELIMITERS => ..., ENCODING => ..., UNTAINT => ...)`
  - Rendering: `fill_in(...)`
  - Helpers: `fill_in_string`, `fill_in_file`, deprecated `fill_this_in`, `TTerror`
  - Class/global behavior: `always_prepend`
- Global error channel: `$Text::Template::ERROR` (`$ERROR` internally), plus `TTerror()`.
- Parsing/compilation:
  - `compile` tokenizes source into `TEXT`/`PROG` hunks with line tracking.
  - Default delimiters `{ ... }`; optional `DELIMITERS => [$open,$close]`.
- Evaluation path:
  - `fill_in` decides eval package (`PACKAGE`, `HASH`, `SAFE`, caller fallback).
  - Supports `BROKEN` callback and `BROKEN_ARG` for fragment failures.
  - Supports `OUTPUT` filehandle streaming instead of returning full string.
- Variable injection:
  - `_install_hash` installs hash-provided symbols into a package (scalar vs ref behavior differs).
  - `STRICT => 1` (with `HASH`) auto-prepends `use strict;` and `use vars ...`.
- Taint/encoding:
  - `_is_clean`, `_unconditionally_untaint`, `UNTAINT` option.
  - `ENCODING` decode path for `TYPE => FILE` via `Encode::decode(..., FB_CROAK)`.

**Dependencies**
- Core pragmas: `strict`, `warnings`, `base 'Exporter'`.
- Runtime requires:
  - `Carp` for argument/type croaks
  - `Encode` for optional file decoding
  - Optional interoperability with `Safe` compartment objects (caller-provided).

**Integration Role**
- Vendored third-party templating engine used by surrounding Perl tooling/scripts in this tree.
- Provides both OO and convenience function interfaces, likely consumed by build/config generation steps where Perl templates are embedded.

**Risks / Security Notes**
- High-risk behavior by design: template fragments are executed via `eval`; untrusted template input can execute arbitrary Perl/system effects unless `SAFE` is used.
- `UNTAINT` can deliberately bypass taint protections for file/filehandle inputs.
- Namespace side effects:
  - `HASH`/`PACKAGE` installs symbols into packages; can clobber existing globals.
  - Special `$OUT` behavior and documented `fi_*` internals can interact with template code in surprising ways.
- Error handling is mixed:
  - Some paths set `$ERROR`; constructor/type misuse may `croak`; internal “can’t happen” states `die`.

**Study Notes**
- Good focal points for deeper audit:
  - `compile` delimiter/escape handling and unmatched-brace error paths.
  - `fill_in` package-selection logic and `SAFE` branch semantics.
  - `_install_hash` symbol-table mutation and cleanup via `_scrubpkg`.
  - `append_text_to_output` as extension hook (subclass postprocessing point).
- POD is extensive and effectively documents behavior contracts, caveats, and backward-compatibility details; treat it as normative for expected semantics.

