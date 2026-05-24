# Research: sources/desktop/glib/po/en@shaw.po

Source group: `group-009929-514b88799677`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/glib/po/dz.po`

**Purpose**
- Dzongkha (`Language: dz`) gettext catalog for GLib/GIO user-facing strings (errors, CLI help, date/time labels, filesystem/network/runtime messages).

**Important symbols/config**
- Standard PO header fields: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Plural-Forms: nplurals=2; plural=(n!=1);`.
- Uses `msgctxt` for disambiguation (notably `GDateTime` and month/weekday contexts).
- Many entries are marked `#, c-format` and must preserve placeholders (`%s`, `%d`, `%u`, etc.).
- Contains `#, fuzzy` markers and many empty `msgstr ""` entries (untranslated/stale).
- Includes obsolete translations (`#~ msgid ...`), indicating historical string churn.

**Dependencies / integration role**
- Consumed by GNU gettext/libintl in GLib runtime and CLI tools.
- Tied directly to source references across `glib/*` and `gio/*` modules (bookmark, regex, gdbus, gfile, gsocket, gsettings, etc.).
- Integrates with build/QA i18n checks (`msgfmt` validation) and locale packaging.

**Risks**
- Coverage gaps: several untranslated strings (especially newer GIO/DBus/tooling text) will fall back to English.
- `fuzzy` translations may be semantically outdated.
- Format-string safety risk if placeholders drift from `msgid` in translated `c-format` entries.
- Old revision date vs POT date suggests lag and possible mismatch with current GLib strings.

**Study notes**
- Prioritize QA with `msgfmt --check --check-format` and a fuzzy/untranslated report.
- Audit date/time localization completeness (some month abbreviations/names are missing).
- Validate consistency of critical operational errors (filesystem/network/security paths) since these are high-visibility.

---

### FILE: `sources/desktop/glib/po/en@shaw.po`

**Purpose**
- Shavian English locale catalog (`Language: en@shaw`) translating GLib/GIO strings into Shavian script.

**Important symbols/config**
- Header: `Plural-Forms: nplurals=2; plural=n!=1;`, UTF-8 encoding.
- Heavy use of `#, c-format`; placeholder fidelity is required.
- Contains `msgctxt` date/time keys and broad coverage of GLib/GIO diagnostics.
- Includes some `#, fuzzy` entries and many empty `msgstr` for later-added strings (not fully localized).
- Obsolete `#~` entries present, indicating previous command/help text evolution.

**Dependencies / integration role**
- Same gettext pipeline as other GLib locales; selected via locale/language settings.
- Maps directly to GLib/GIO source-message IDs, affecting CLI and runtime error readability.
- Useful as a script-variant locale for testing i18n rendering and non-Latin UI paths.

**Risks**
- Partial translation coverage causes mixed Shavian + fallback English UI.
- Fuzzy entries may carry outdated semantics after upstream message changes.
- Format placeholder mismatch risk in translated `c-format` strings.
- Script rendering/font availability can impact practical usability of this locale.

**Study notes**
- Run strict PO checks (`msgfmt --check-format`) and diff against current POT for missing/fuzzy updates.
- Verify runtime rendering path (terminal/UI font support for Shavian codepoints).
- Focus review on high-frequency operational errors and command help text for consistency.

