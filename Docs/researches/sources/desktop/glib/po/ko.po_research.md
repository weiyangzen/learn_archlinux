# Research: sources/desktop/glib/po/ko.po

Source group: `group-009955-f6807710bddb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/po/ko.po`

### Purpose
Korean gettext catalog for GLib/GIO user-facing strings (errors, CLI help, diagnostics).  
It localizes messages emitted across many GLib subsystems and command-line tools.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: glib`
  - `POT-Creation-Date: 2026-02-27`
  - `PO-Revision-Date: 2026-02-28`
  - `Language: ko`
  - `Plural-Forms: nplurals=1; plural=0;` (Korean uses one plural form)
- Uses standard PO constructs:
  - `msgid` / `msgstr`
  - `msgid_plural` with `msgstr[0]`
  - `msgctxt` for context-sensitive terms (dates/month/day/unit formatting)
  - `#, c-format` for printf-style placeholders
- Translator glossary comment at top sets terminology choices (notably `reflink`/`clone` handling).

### Dependencies
- Depends on gettext toolchain and runtime locale loading.
- Tied to upstream source locations (`gio/*.c`, `glib/*.c`, `girepository/*.c`) via `#:` references.
- Semantically coupled to:
  - GIO CLI tools (`gio`, `gsettings`, `gdbus`, `gresource`)
  - D-Bus, networking, filesystem, TLS, URI parsing, regex, spawn/process, and formatting subsystems.

### Integration role
- Acts as the Korean localization layer for GLib-based applications/tools.
- Helps preserve usability for Korean users in:
  - Error handling and troubleshooting output
  - Command usage/help text
  - Date/time/unit display localization
- Broad coverage means this single file affects many runtime surfaces.

### Risks
- **Placeholder safety risk**: `c-format` strings must keep `%s/%d/%u` order/count; any mismatch can break output or crash callers.
- **Terminology consistency risk**: mixed domain terms (D-Bus, MIME, TLS, socket, schema) can drift over time.
- **Quality drift in long catalogs**: this file is very large, making regressions easy during upstream string churn.
- **Visible suspicious translations** (from provided content) worth targeted review:
  - `gio/gbufferedinputstream.c:941` msgid mentions `GBufferedInputStream`, but translation mentions `GMemoryInputStream`.
  - `gio/gresource-tool.c:557` usage translation shows `gsettings` where context appears to be `gresource`.
  - `gio/gdbusconnection.c:5566` “No such method” translated as “키(key)가 없습니다”.
- **Typographic/spacing inconsistencies** around punctuation and quoting may reduce polish/readability.

### Study notes
- Best review strategy:
  1. Validate all `c-format` entries with gettext checks.
  2. Audit high-impact CLI/help strings first (`gio`, `gsettings`, `gdbus`, `gresource`).
  3. Run consistency pass for core terms (method/property/interface, mount/trash, schema/key/value).
  4. Re-check plural/context entries (`msgctxt`, `msgid_plural`) and date/unit formatting blocks.
- Because this is a cross-cutting locale file, small edits can have wide user-visible effects; prioritize regression-safe, focused fixes.

