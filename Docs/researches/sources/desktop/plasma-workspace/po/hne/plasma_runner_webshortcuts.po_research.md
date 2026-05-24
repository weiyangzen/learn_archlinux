# Research: sources/desktop/plasma-workspace/po/hne/plasma_runner_webshortcuts.po

Source group: `group-012824-d7c9ab259535`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/hne/plasma_runner_sessions.po`

- **Purpose**: Localization catalog for Plasma’s KRunner *session control* runner (logout, shutdown, restart, lock, save session, switch user) for `hne`.
- **Important symbols/config**:
  - PO header fields: `Project-Id-Version: krunner_sessions`, `Language: hne`, `Plural-Forms: nplurals=2; plural=(n!=1);`.
  - Context-heavy entries (`msgctxt`) for keyword matching, e.g. keyword lists split by semicolons.
  - Many entries are marked `#, fuzzy`; several newer descriptions/UI labels have empty `msgstr`.
  - Contains many obsolete (`#~`) historical strings showing earlier command vocabulary.
- **Dependencies**:
  - Source references to `sessionrunner.cpp` indicate tight coupling to runner command set.
  - Uses KDE i18n tooling conventions (`kde-format`, Lokalize metadata).
- **Integration role**:
  - Feeds translated trigger keywords and labels used by KRunner session actions in Plasma Workspace.
  - Keyword translations affect discoverability and command matching behavior in localized desktops.
- **Risks**:
  - `fuzzy`/empty translations can cause fallback to English or imprecise UI text.
  - Translating keyword lists may reduce command hit-rate if users expect English aliases.
  - Very old revision date vs recent POT date suggests drift and potential semantic mismatch.
- **Study notes**:
  - Prioritize reviewing all `fuzzy` and blank `msgstr` entries first.
  - Validate whether keyword entries should keep bilingual aliases (localized + English) for usability.

## `sources/desktop/plasma-workspace/po/hne/plasma_runner_shell.po`

- **Purpose**: Localization for KRunner shell command runner prompts/actions (terminal execution and command matching text).
- **Important symbols/config**:
  - Header: `Project-Id-Version: krunner_shellrunner`, `Language: hne`.
  - Active strings are minimal (`Run in Terminal Window`, query description, `Run %1`); query description currently untranslated.
  - Large block of obsolete (`#~`) legacy UI strings for advanced run dialog options (user, password, priority, realtime scheduling).
- **Dependencies**:
  - Source reference `shellrunner.cpp`; strings mirror runtime runner UI text.
  - KDE PO metadata (`kde-format`, plural form).
- **Integration role**:
  - Supplies localized command-runner feedback text in KRunner.
  - Obsolete entries document past feature/UI surface but are not active in current catalogs.
- **Risks**:
  - Untranslated current explanatory text weakens UX consistency.
  - `fuzzy` flag on terminal-window label may carry outdated wording.
  - Stale translator metadata (2009) increases chance of terminology drift.
- **Study notes**:
  - Distinguish active vs obsolete entries when assessing coverage.
  - Reconcile active runner terms with current Plasma shell runner behavior before cleanup.

## `sources/desktop/plasma-workspace/po/hne/plasma_runner_webshortcuts.po`

- **Purpose**: Localization for KRunner web shortcuts runner, including generic web search actions and private/incognito search variants.
- **Important symbols/config**:
  - Header: `Project-Id-Version: krunner_webshortcutsrunner`, `Language: hne`, POT date `2026-03-18`.
  - Active translated pattern: `Search %1 for %2`.
  - Newer strings (`Opens ... query :q:`, DuckDuckGo bang syntax, private/incognito window) are untranslated.
  - One obsolete entry for older label `Web Shortcut`.
- **Dependencies**:
  - References to `webshortcutrunner.cpp` indicate runtime mapping to search provider actions.
  - Depends on KDE web shortcut and runner infrastructure semantics (`:q:` placeholder).
- **Integration role**:
  - Provides localized labels/descriptions for web query dispatch from KRunner.
  - Affects user clarity for advanced syntax features (e.g., DuckDuckGo bangs).
- **Risks**:
  - Missing translations on key feature strings can hide discoverability of newer capabilities.
  - POT is recent while PO revision is old, indicating likely high untranslated backlog.
- **Study notes**:
  - Treat this file as lagging behind upstream feature growth.
  - Prioritize translation of syntax-help strings to improve feature adoption.

## `sources/desktop/plasma-workspace/po/hne/soliduiserver.po`

- **Purpose**: Localization for Solid UI server device-access prompt text.
- **Important symbols/config**:
  - Header: `Project-Id-Version: soliduiserver`, `Language: hne`.
  - Only one active string in snippet: password-required access prompt for device/resource `%1`.
  - Multiple obsolete autorun/autoopen/device-detected strings retained as history.
- **Dependencies**:
  - Source reference `soliduiserver.cpp` ties text to hardware/device interaction UI.
  - Uses standard KDE PO format and plural rules.
- **Integration role**:
  - Localizes security/access prompt shown when protected media/resource requires authentication.
- **Risks**:
  - Limited active coverage in this snippet; if upstream added more strings, this catalog may be incomplete.
  - Old metadata suggests potential terminology inconsistency with current Plasma wording.
- **Study notes**:
  - Verify whether only this prompt remains active in current codepath or if other prompts moved files.
  - Obsolete autorun strings are useful for historical behavior tracking but not runtime coverage.

