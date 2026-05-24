# Research: sources/desktop/glib/po/tr.po

Source group: `group-009991-0bb9ad2382b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/po/tr.po`

### Purpose
Turkish (`tr`) gettext catalog for GLib/GIO/GIRepository user-facing and CLI/runtime messages. It localizes errors, help text, option descriptions, and diagnostics across a large portion of the GLib stack.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: glib`
  - `POT-Creation-Date: 2026-02-27`
  - `PO-Revision-Date: 2026-03-05`
  - `Language: tr`
  - `Plural-Forms: nplurals=1; plural=0;` (Turkish uses one plural form in gettext rules here).
- Core PO constructs present:
  - `msgid` / `msgstr` pairs
  - `msgctxt` (context-specific translations, e.g., date/time/month names)
  - `msgid_plural` + indexed `msgstr[0]`
  - Source references (`#: gio/...`, `glib/...`, `girepository/...`)
  - Obsolete entries (`#~`) retained for history.

### Dependencies
- GNU gettext toolchain and PO format semantics.
- Upstream GLib source strings from modules such as:
  - `gio/*` (D-Bus, sockets, file ops, CLI tools)
  - `glib/*` (markup, regex, URI, process spawning, utilities)
  - `girepository/*` (compiler/decompiler/inspector messages).

### Integration role
- Build/install localization asset used by GLib runtime and tools when locale is Turkish.
- Directly affects UX of command help, warnings, and error handling outputs in `gio`, `gsettings`, `gresource`, schema/resource compilers, and core GLib APIs.

### Risks
- **Format placeholder correctness:** `%s`, `%d`, positional `%1$s` etc. must match source exactly to avoid runtime formatting issues.
- **Plural handling assumptions:** `nplurals=1` is intentional for Turkish; accidental plural-form edits would break pluralized outputs.
- **Terminology consistency:** mixed technical terms (e.g., “arayüz/araberim”, “eylem/komut”) can create UX inconsistency.
- **Fuzzy/legacy drift:** obsolete (`#~`) entries and very large catalog size increase maintenance burden and chance of stale translations.
- **Encoding/typography issues:** smart quotes and Turkish characters must remain UTF-8 clean.

### Study notes
- Verify translations with strict placeholder linting (`msgfmt --check-format`).
- Prioritize review of high-impact domains: D-Bus, filesystem, networking, and CLI usage/help paths.
- Track upstream string churn near `POT-Creation-Date`; this catalog is close to upstream as of early March 2026.


