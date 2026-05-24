# Research: sources/desktop/glib/po/ps.po

Source group: `group-009973-44dd4b25834f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/glib/po/ps.po`

**Purpose**
- Pashto (`ps`) gettext catalog for GLib/GIO user-facing strings (errors, CLI help, date/time labels, filesystem/network/runtime diagnostics).
- Maps English `msgid` strings from GLib sources to Pashto `msgstr` translations used at runtime when locale is Pashto.

**Important symbols/configuration**
- PO metadata header includes project/version and locale markers: `Project-Id-Version`, `Language: ps`, charset UTF-8.
- Source references (`#:`) tie each entry to C files like `glib/gfileutils.c`, `gio/gdbusconnection.c`, `gio/gsocket.c`.
- Contextualized entries use `msgctxt` (for example `GDateTime`, month/weekday variants) to disambiguate same English words in different contexts.
- Pluralized entries use `msgid_plural` + `msgstr[0..]` (byte/bytes messages), but several are empty.
- Flags like `#, fuzzy` indicate uncertain/outdated translations needing review.

**Dependencies**
- Depends on GNU gettext PO tooling (`msgfmt`, merge/update workflows) and GLib i18n loading.
- Semantic correctness depends on placeholder preservation in `c-format` strings (`%s`, `%d`, `%u`, etc.).

**Integration role**
- Part of GLib localization assets under `po/`; compiled into MO/binary catalogs during build/release packaging.
- Affects CLI tools (`gsettings-tool`, `gdbus-tool`, schema compiler messages) and runtime error surfaces across GLib/GIO APIs.

**Risks / quality concerns**
- Large untranslated surface (`msgstr ""`) means many messages will fall back to English.
- Multiple `fuzzy` entries can ship imprecise wording.
- No visible `Plural-Forms` header in snippet; plural handling for Pashto may be incorrect/incomplete.
- `c-format` translations must keep format specifiers intact; any mismatch can cause runtime formatting errors.
- Very old revision metadata (`POT-Creation-Date: 2011`, `PO-Revision-Date: 2009`) suggests staleness versus newer GLib strings.

**Study notes**
- Prioritize review of high-impact domains: file I/O, network/socket, D-Bus, and CLI diagnostics.
- Validate `msgctxt` date/time/month/day entries for locale-appropriate formatting consistency.
- Run gettext checks (`msgfmt --check --check-format`) and fuzzy/untranslated reporting before accepting updates.
- If modernizing, sync with current POT, then triage: format-critical entries first, then user-facing help text and plural forms.

