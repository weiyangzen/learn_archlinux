## `sources/desktop/gnome-control-center/po/gl.po` (chunk `c6ca68a12c46-00002-of-00002`)

**Purpose**
- Galician (`gl`) localization catalog for GNOME Control Center UI.
- This chunk covers strings for multiple panels: `users`, `universal-access`, `wacom`, `wellbeing`, `wwan`, shell metadata/CLI, and some `gvc` audio strings.
- Includes active entries plus many obsolete (`#~`) historical translations.

**Important symbols / configuration**
- `msgid` / `msgstr`: source string to localized string mapping.
- `msgctxt`: disambiguation for identical source text in different contexts (for example password mode, shortcut dialogs, network mode).
- `msgid_plural` + `msgstr[0|1]`: plural forms for count-sensitive text.
- `#, c-format`: format-string contract; placeholders like `%s`, `%u`, `%d`, `%ld` must stay compatible.
- Source references (`#:`) map each string back to `.blp`, `.c`, `.desktop.in`, `.gschema.xml`, etc.
- Translator comments enforce search-keyword formatting (semicolon-separated list ending with `;`).

**Dependencies**
- GNU gettext toolchain (`xgettext/msgfmt`) and runtime locale loading.
- GNOME Control Center code/UI files referenced by `#:` comments.
- GLib/GNOME i18n behavior for plural rules, contexts, and accelerator markers.

**Integration role**
- Drives visible text in Settings panels and app metadata.
- Affects accessibility labels, auth/security prompts, SIM/WWAN workflows, and desktop search discoverability.
- Obsolete entries provide translation history but should not be used at runtime.

**Risks observed in this chunk**
- Potential placeholder/grammar defects if edited carelessly (`c-format`, plural indexing).
- Keyboard accelerator conflicts due to `_` markers in translated labels.
- Search-term quality risk if semicolon rules are broken.
- Possible translation QA issues visible in chunk (typos/inconsistencies), which can degrade UX and trust.

**Study notes**
- High-sensitivity areas to review first: authentication/password errors, SIM unlock/PUK flows, and accessibility options.
- Validate with `msgfmt --check` and accelerator collision checks after any edits.
- Keep context-aware consistency for repeated terms across panels (for example “Screen Time”, “Network Mode”, “Unlock”).
