# Research: sources/desktop/gnome-shell/po/sr@latin.po

Source group: `group-010291-d9c295a9cf8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/po/sr@latin.po`

- **Purpose:** Serbian (Latin-script file name) localization catalog for GNOME Shell UI, settings schemas, dialogs, notifications, and extension tooling messages.
- **Important symbols/configuration:**
  - Standard gettext structure: `msgid`/`msgstr`, `msgctxt`, plural blocks (`msgid_plural` + `msgstr[0..3]`).
  - Header metadata ties it to GNOME Shell translation workflow (`Project-Id-Version`, bug URL, translator/team fields, generator).
  - `Plural-Forms` declares **4 plural forms** (Serbian grammar), which is critical for runtime plural selection.
  - Source references span core shell JS/C files plus `subprojects/extensions-app` and `subprojects/extensions-tool`.
- **Dependencies:** GNU gettext toolchain (`xgettext/msgmerge/msgfmt`), GNOME Shell string extraction from XML schemas, JS, C, `.ui`, desktop/metainfo files.
- **Integration role:** Locale payload consumed at runtime for Serbian users across login, system menus, quick settings, screenshot/screencast, networking, power/session flows, accessibility, and extension management.
- **Risks / quality flags:**
  - Likely translation mismatch: **“Open new window of pinned app 7”** translated as app **8**.
  - Header looks suspicious: `Plural-Forms` appears duplicated/malformed across wrapped lines; worth validating with `msgfmt --check`.
  - `Language: sr` in `sr@latin.po` may be intentional but should be verified against project locale naming expectations.
  - Some keyword lists contain heavy duplication; increases maintenance noise and may hide real synonym gaps.
- **Study notes:** Large, mature catalog with many `#~` obsolete entries, indicating long-term evolution and frequent upstream string churn; good candidate for automated QA checks (plural/header/consistency) before release.

---

## `sources/desktop/gnome-shell/po/sv.po`

- **Purpose:** Swedish localization catalog for GNOME Shell and related extension components.
- **Important symbols/configuration:**
  - Header shows recent sync (`POT-Creation-Date: 2026-01-14`, `PO-Revision-Date: 2026-01-15`) and active maintenance.
  - `Plural-Forms: nplurals=2; plural=(n != 1);` matches Swedish plural rules.
  - Contains newer strings around screen-time limits in `js/gdm/authPrompt.js` and `js/misc/timeLimitsManager.js`, showing alignment with recent features.
  - Uses `msgctxt` for disambiguation (search actions, quick settings labels, shortcut windows).
- **Dependencies:** Same gettext + GNOME extraction pipeline; references core shell sources and extensions subprojects.
- **Integration role:** Swedish UI coverage for system-critical flows (authentication, session control, notifications, network, accessibility, power, screenshot, extension lifecycle and CLI tooling help text).
- **Risks / quality flags:**
  - Possible terminology error: `%d extension will be updated...` translated as `%d **inlägg**...` (“post”) instead of “tillägg” (extension).
  - Minor terminology consistency risk across “system bar/panel” phrasing, though generally coherent.
- **Study notes:** High coverage and recently updated; appears healthier structurally than `sr@latin.po`, with primary follow-up being targeted lexical QA on extension-related strings.

