# Research: sources/desktop/gnome-shell/po/kab.po

Source group: `group-010273-955694fd8c03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/po/ka.po`

- **Purpose**
  - Georgian (`ka`) gettext catalog for GNOME Shell UI, settings schema descriptions, login/session flows, notifications, screenshots, accessibility, networking, extensions app/tool, and related subprojects.
  - Localizes strings from JS UI code, C sources, XML keybinding definitions, GSettings schema docs, desktop files, and GtkBuilder UI files.

- **Important symbols/configuration**
  - Header metadata shows active maintenance (`PO-Revision-Date: 2026-01-25`) and plural rule: `nplurals=2; plural=(n != 1);`.
  - Uses gettext mechanics: `msgid`/`msgstr`, `msgid_plural` + indexed `msgstr[n]`, `msgctxt` for disambiguation, and format markers (`javascript-format`, `c-format`, `no-c-format`).
  - Contains translator comments and source references (`#:`) tying strings to exact modules.
  - Includes obsolete entries (`#~`) at the end, indicating removed/upstream-changed strings retained for translator history.

- **Dependencies**
  - Consumed by gettext/msgfmt during GNOME Shell build/package.
  - Coupled to upstream source string inventory (`.js`, `.c`, `.ui`, `.xml`, `.desktop.in`, subprojects `extensions-app`, `extensions-tool`, `gvc`).
  - Runtime dependency is GNOME Shell i18n lookup domain resolution.

- **Integration role**
  - High-coverage locale pack enabling Georgian UX across core shell and extension tooling.
  - Also localizes admin/security-sensitive dialogs (auth prompts, polkit, remote login constraints, update/restart warnings), so correctness affects user safety decisions.

- **Risks**
  - Some translations appear semantically risky in context (example: audio “Volume changed” mapped to storage-like wording), which can confuse users.
  - Header has a suspicious year range typo (`20232-2026`) that may indicate metadata quality drift.
  - Large catalog surface means upstream string churn can silently create fuzzy/outdated areas if not continuously reviewed.

- **Study notes**
  - Prioritize QA on security/power/session/network messages and pluralized countdown strings.
  - Verify terminology consistency for key GNOME concepts (“Overview”, “Dash”, “Quick Settings”, “Extensions”) across this file and sibling locale files.
  - Track obsolete (`#~`) entries during rebases to ensure replacements are fully covered.

---

## `sources/desktop/gnome-shell/po/kab.po`

- **Purpose**
  - Kabyle (`kab`) gettext catalog for the same GNOME Shell surface area (shell UI, system dialogs, keybindings, extensions app/tooling, status menus, accessibility, and device/network flows).
  - Serves as a translation-in-progress locale file.

- **Important symbols/configuration**
  - Header indicates translation workflow metadata from Damned Lies (`X-DL-*`) with state `Translating`.
  - Plural rule differs from Georgian: `nplurals=2; plural=n>1;` (critical for correct plural rendering).
  - Same gettext constructs are present (`msgctxt`, plural forms, format flags, source refs), but many `msgstr ""` entries remain untranslated.

- **Dependencies**
  - Same build/runtime i18n pipeline as other GNOME Shell PO files.
  - Tightly bound to upstream source locations and message formats; format placeholders must remain compatible with code expectations.

- **Integration role**
  - Provides partial Kabyle UX now, with fallback-to-English behavior where strings are missing.
  - Important for language enablement but not yet feature-complete based on the provided content.

- **Risks**
  - **Primary risk:** many untranslated entries (including settings/schema help text and operational dialogs), causing mixed-language UI.
  - Mixed localization in critical flows (auth/session/lock/network/screencast/error paths) can degrade usability and trust.
  - Some keyword/search synonym strings remain untranslated; this can reduce discoverability in shell search/actions.
  - As incomplete catalogs evolve, placeholder/format integrity must be checked to avoid runtime formatting issues.

- **Study notes**
  - Triage untranslated strings by user impact: authentication, power/session, connectivity, and error recovery first.
  - Run `msgfmt --check` and placeholder-focused QA after each translation batch.
  - Maintain glossary consistency for recurring shell concepts and imperative action verbs (connect/disconnect, lock/unlock, install/remove).

