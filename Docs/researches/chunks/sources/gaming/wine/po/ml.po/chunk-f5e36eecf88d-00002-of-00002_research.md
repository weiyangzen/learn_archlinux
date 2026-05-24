## CHUNK Notes: `sources/gaming/wine/po/ml.po` (chunk `00002/00002`)

- **Purpose**
  - Malayalam (`ml`) gettext catalog segment for Wine UI/resource strings.
  - This chunk is dominated by `msgid`/`msgstr` pairs for dialogs, menus, help text, and error messages across many Wine DLLs/programs.

- **Important symbols/configuration in this chunk**
  - `msgctxt` is used for disambiguation (for example `"maximum 31 characters"`, `"window"`, key contexts like `"Yes key"`).
  - `#, fuzzy` marks uncertain/stale translations; multiple entries still have incorrect carryover text.
  - Many `msgstr ""` entries are untranslated (English fallback behavior likely).
  - Format-sensitive tokens appear heavily: `%1`, `%1!u!`, `%08x`, `%s`, `%d`, escaped newlines `\n`, tabs `\t`, and accelerator markers `&`.
  - Includes accelerator/context entries (`msgctxt "accelerator …"`), which are keybinding-critical.
  - Contains long operational help blocks (`cmd`, `reg`, `xcopy`, `start`, etc.), not just short labels.

- **Dependencies**
  - String origins are from resource/message files referenced in comments, e.g. `dlls/*/*.rc`, `*.mc`, `programs/*/*.rc`.
  - Depends on gettext/PO processing and Wine resource loading/compilation pipeline to surface localized UI text.
  - Tightly coupled to command-line tools and GUI components (`cmd`, `regedit`, `taskmgr`, `winecfg`, `notepad`, `wordpad`, etc.).

- **Integration role**
  - Central localization layer for end-user text in Wine’s Windows-compat UI and CLI tools.
  - Affects safety-critical prompts (certificate warnings, ActiveX install warnings, process termination warnings), admin flows (registry operations), and diagnostics/error surfaces.

- **Risks observed in this chunk**
  - **Fuzzy mistranslations are present** (example pattern: unrelated Malayalam string bound to `&Abort`), creating semantic/UI regressions.
  - **Specifier mismatch risk** in translated strings with printf-style placeholders; any mismatch can break output or crash formatting paths.
  - **Accelerator collisions/loss** if `&` markers are omitted or duplicated in translated menu strings.
  - **Security UX risk** if warnings (cert/ActiveX/process kill) are mistranslated or left ambiguous.
  - **Length/constraint risk** where context specifies strict limits (e.g., timezone label max length).

- **Study notes / next review focus**
  - Prioritize auditing all `#, fuzzy` entries in this locale.
  - Validate placeholder parity (`msgid` vs `msgstr`) automatically before merge.
  - Check accelerator uniqueness per menu scope.
  - Review high-impact domains first: `urlmon`, `wininet`, `taskmgr`, `reg/regedit`, `wineboot`, `winedbg`.
  - Track untranslated `msgstr ""` counts by component to plan incremental completion.
