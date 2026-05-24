# Research: sources/desktop/gnome-control-center/po/az.po

Source group: `group-010158-cd3d7ad26717`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gnome-control-center/po/az.po`

**Purpose**
- Azerbaijani (`az`) gettext catalog for GNOME Control Center strings (UI labels, dialogs, errors, schema descriptions, accessibility prompts, etc.).
- Provides localization coverage across many subcomponents (`capplets/*`, `gnome-settings-daemon/*`, `vfs-methods/*`, `schemas/*`, `typing-break/*`).

**Important symbols / configuration**
- Standard PO metadata header: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language`, `Content-Type`, `Plural-Forms`.
- Plural rule: `nplurals=2; plural=(n != 1);` with `msgid_plural` + `msgstr[0]/msgstr[1]`.
- Many entries flagged `#, fuzzy` (needs translator review).
- Many entries use format/markup-sensitive content:
  - `c-format` strings (`%s`, `%d`, positional formats).
  - Pango/markup fragments (`<b>...</b>`, `<span ...>`).
  - mnemonic accelerators (`_File`, `_Open`) where underscore placement matters.
- Header anomaly: stray line fragment (`"net>\n"`) suggests metadata corruption/merge artifact.
- End-of-file orphan appears: `msgid "Show help options"` with empty translation and no source reference.

**Dependencies**
- Gettext tooling/runtime (`msgid/msgstr` consumption).
- GNOME 2-era stack inferred from references: GConf, Bonobo, XKB/XRandR, Glade, Metacity, gnome-settings-daemon.
- Build/i18n pipeline depends on this catalog being syntactically valid and placeholder-safe.

**Integration role**
- Loaded by GNOME Control Center domain at runtime to render Azerbaijani UI text.
- Acts as cross-module localization layer, not executable logic, but directly affects UX clarity, correctness, and accessibility text quality.

**Risks**
- Staleness: `PO-Revision-Date` (2004) older than `POT-Creation-Date` (2005) indicates likely outdated merge state.
- Functional i18n risks from empty/fuzzy strings and potential placeholder drift in `c-format` messages.
- Mnemonic conflicts (`_`) can break or duplicate keyboard accelerators.
- Markup/escaping mistakes could cause rendering issues in GTK labels/dialogs.
- Typographic/terminology inconsistency across modules may reduce usability.

**Study notes**
- Validate with `msgfmt --check --check-format az.po` and resolve all format warnings first.
- Prioritize fixing `fuzzy` + empty `msgstr` in high-impact paths (auth/password dialogs, accessibility prompts, error messages).
- Audit mnemonic uniqueness within each dialog group.
- Clean metadata/header corruption and verify UTF-8 integrity before downstream packaging.

