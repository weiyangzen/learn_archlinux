# Research: sources/base-system/glibc/po/gl.po

Source group: `group-002523-1e74204d8cf3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/po/gl.po`

**Purpose**
- Galician (`gl`) gettext catalog for glibc and glibc-shipped userland tools.
- Maps English `msgid` strings to Galician `msgstr` for CLI help text, runtime diagnostics, and system/library error messages.

**Important symbols / configuration**
- Header metadata defines catalog identity and behavior:
  - `Project-Id-Version: libc 2.3.2`
  - `POT-Creation-Date: 2026-01-19`
  - `PO-Revision-Date: 2003-03-03`
  - `Language: gl`, `charset=UTF-8`
- `#, c-format` flags mark format-string entries requiring strict placeholder compatibility.
- Source references (`#: path:line`) tie each message to concrete producers across modules (`argp`, `elf`, `locale`, `nscd`, `nss`, `sunrpc`, `timezone`, etc.).

**Dependencies**
- GNU gettext workflow (`xgettext`/`msgmerge`/`msgfmt`) for extraction, merge, validation, and compilation.
- Upstream message producers in many glibc components; this file must stay aligned with current `msgid`s.
- Locale runtime selection (`LANG=gl*`) to activate translated strings.

**Integration role**
- Central i18n asset for Galician output across a large surface of glibc tools and libc-exposed error text.
- Acts as a cross-module UX layer: one PO file influences diagnostics from loader, locale compiler, NSS/NIS, RPC, resolver, timezone compiler, etc.

**Risks**
- Strong staleness signal: template date is 2026 while translation revision is 2003; likely drift and partial obsolescence.
- `c-format` mismatch risk (specifier/order/escaping) can cause broken or unsafe runtime formatting.
- Terminology inconsistency across subsystems is likely given age and breadth.
- Translator comments and historical phrasing may not match current technical semantics.

**Study notes**
- Prioritize validation with `msgfmt --check --check-format gl.po`.
- Audit for untranslated/fuzzy/obsolete entries after `msgmerge` against current POT.
- Spot-check high-impact domains first: dynamic linker (`elf/*`), locale compiler (`locale/programs/*`), NSS/NSCD, and `sysdeps/gnu/errlist.h`.
- Pay attention to entries with placeholders, `%m`, positional formats, and escaped literals; these are most error-prone during refresh.

