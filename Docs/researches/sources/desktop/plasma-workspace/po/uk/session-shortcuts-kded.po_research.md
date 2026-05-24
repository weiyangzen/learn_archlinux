# Research: sources/desktop/plasma-workspace/po/uk/session-shortcuts-kded.po

Source group: `group-013078-7fe613b334dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/uk/session-shortcuts-kded.po`

- **Purpose**
  - Ukrainian localization catalog for the Plasma Workspace `session-shortcuts-kded` component (session/power shortcut actions).
  - Maps runtime UI/action strings from `main.cpp` to Ukrainian.

- **Important symbols / configuration**
  - PO header metadata:
    - `Project-Id-Version: plasma-workspace`
    - `POT-Creation-Date: 2025-11-17`
    - `PO-Revision-Date: 2024-07-20`
    - `Language: uk`
    - Ukrainian `Plural-Forms` rule (4 plural forms).
  - Key translated message IDs:
    - `"Session Management"`
    - `"Show Logout Screen"` (`msgctxt "@action"`)
    - `"Log Out"`, `"Shut Down"`, `"Reboot"`
    - No-confirmation variants for logout/shutdown/reboot.

- **Dependencies**
  - GNU gettext PO toolchain and KDE i18n loading.
  - Source references indicate coupling to `main.cpp` string literals and context tags (`kde-format`, `msgctxt`).

- **Integration role**
  - Supplies end-user text for session-management shortcuts in Ukrainian locale.
  - Context-tagged action text helps disambiguate UI usage in KDE translation system.

- **Risks**
  - If source strings/context in `main.cpp` change, translations can become fuzzy/missing.
  - No-confirmation actions are high-impact UX strings; mistranslation can cause unsafe user actions.
  - `POT` date (2025) is newer than `PO` revision (2024), suggesting possible untranslated delta outside this snippet.

- **Study notes**
  - Verify parity with current template (`msgmerge`/fuzzy checks).
  - Pay attention to apostrophe/typography consistency in power-action wording.
  - Audit action-context entries (`@action`) first when reviewing shortcut UI regressions.

---

## FILE: `sources/desktop/plasma-workspace/po/uk/soliduiserver.po`

- **Purpose**
  - Ukrainian localization for `soliduiserver` user prompts related to device access/authentication.

- **Important symbols / configuration**
  - PO header metadata:
    - `Project-Id-Version: soliduiserver5`
    - `POT-Creation-Date: 2025-11-17`
    - `PO-Revision-Date: 2014-04-27`
    - `Language: uk`
    - Ukrainian `Plural-Forms` rule.
  - Active translated string from `soliduiserver.cpp:63`:
    - `"'%1' needs a password to be accessed. Please enter a password."`
  - Obsolete entries (`#~`) include prior device-detection dialog/action labels.

- **Dependencies**
  - gettext/KDE localization pipeline.
  - Runtime substitution dependency on `%1` placeholder handling in `soliduiserver.cpp`.

- **Integration role**
  - Provides localized authentication prompt when accessing protected devices/resources via Solid UI server.
  - Obsolete entries show historical UI flows, useful for migration/history but not active at runtime.

- **Risks**
  - Very old `PO-Revision-Date` (2014) vs recent `POT` date (2025) indicates likely staleness risk.
  - Placeholder integrity risk: `%1` must be preserved exactly.
  - Obsolete strings can mislead reviewers if mistaken for active coverage.

- **Study notes**
  - Prioritize checking for missing/fuzzy entries against current POT.
  - Validate placeholder and quoting style in Ukrainian output.
  - Treat `#~` lines as archival only; focus QA on non-obsolete messages.

