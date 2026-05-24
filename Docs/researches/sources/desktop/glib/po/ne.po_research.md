# Research: sources/desktop/glib/po/ne.po

Source group: `group-009967-e085f3209d0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/po/ne.po`

- **Purpose:** Nepali (`Language: ne`) gettext catalog for GLib/GIO/GI Repository user-facing strings (CLI help, runtime errors, protocol/file/network diagnostics, date/time locale strings). It maps upstream `msgid` to localized `msgstr`.
- **Important symbols/config:** PO header metadata is current (`POT-Creation-Date: 2026-02-27`, `PO-Revision-Date: 2026-03-11`), with `Plural-Forms: nplurals=2; plural=(n!=1);`. Uses standard PO constructs: `msgid/msgstr`, `msgid_plural` + `msgstr[n]`, `msgctxt`, flags like `#, c-format` and `#, fuzzy`, source refs `#:` and obsolete entries `#~`.
- **Dependencies:** Depends on gettext tooling/runtime behavior (format-checking, plural handling, context matching), and on GLib/GIO source string keys staying in sync with POT updates. `c-format` entries depend on placeholder compatibility (`%s`, `%d`, `%u`, `%lu`, positional formats, escaped quotes).
- **Integration role:** Loaded at runtime when Nepali locale is active; affects diagnostics and CLI UX for a very wide surface (e.g., `gdbus`, `gio`, `gsettings`, networking/socket/TLS, file operations, regex/parser errors). Bad translations here propagate across many binaries/libraries.
- **Risks observed in content:** Many untranslated entries (`msgstr ""`), multiple fuzzy/legacy carryovers, and some apparent language/quality inconsistencies (mixed Hindi/Nepali lines, awkward/incorrect mappings, reused wrong strings). High risk area is `c-format` and plural strings where mistranslation or token mismatch can break output or produce misleading errors.
- **Study notes:** Prioritize QA passes with `msgfmt --check --check-format`, then resolve empty/fuzzy strings, validate plural semantics, and audit high-impact command help/error paths first (`gdbus-tool`, `gio-tool*`, `glib-compile-*`, file/network/socket errors). Obsolete `#~` entries are useful history but should not be treated as active translations.

