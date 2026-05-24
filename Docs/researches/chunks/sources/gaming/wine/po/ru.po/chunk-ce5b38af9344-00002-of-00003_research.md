## `sources/gaming/wine/po/ru.po` (Chunk `ce5b38af9344-00002-of-00003`)

- **Purpose**
  - Russian localization catalog for Wine UI/resource strings and error messages.
  - This chunk is heavily weighted toward Windows component resources (`*.rc`) and message catalogs (`*.mc`) across many subsystems: media (`mferror`, `winmm`), installer (`msi`), shell/UI (`shell32`, `user32`, `notepad`, `conhost`), networking/security (`wininet`, `urlmon`, `wldap32`), timezone labels (`tzres`), scripting (`vbscript`, `wscript`), CLI tools (`cmd`, `net`, `ipconfig`, etc.).

- **Important symbols / configuration patterns**
  - `msgid` / `msgstr`: source English string to Russian translation mapping.
  - `msgctxt`: disambiguation context (e.g., `object state`, `maximum 31 characters`, unit contexts).
  - `#, fuzzy`: translation marked uncertain/outdated; needs review.
  - Empty `msgstr ""`: untranslated entries still present.
  - Placeholder and formatting tokens that must remain intact:
    - C-style/specifier tokens: `%s`, `%d`, `%1`, `%1!u!`, `%08x`
    - control/newline/tab markers: `\n`, `\t`
    - accelerator markers: `&File`, `&Open` style mnemonics
    - brace templates used by MSI/log strings (e.g., `{{...}}` fragments).

- **Dependencies**
  - Bound to string IDs declared in upstream Wine resource/message files referenced in comments (`#: dlls/...`, `programs/...`).
  - Runtime consumers are Wine DLL/program modules that load these localized resources.
  - Depends on strict placeholder compatibility with caller formatting logic in those modules.

- **Integration role**
  - Provides localized UX text for dialogs, menus, prompts, errors, and help output across core Wine subsystems.
  - Large timezone block (`tzres`) indicates this file is also used for system settings/UI catalogs, not just app dialogs.
  - CLI help/error blocks (`cmd`, `attrib`, `hostname`, etc.) show coverage of command-line tools in addition to GUI components.

- **Risks observed in this chunk**
  - **Semantic drift from `fuzzy` entries** (many likely machine/legacy matches).
  - **Untranslated strings** (`msgstr ""`) create mixed-language UI.
  - **Placeholder corruption risk** in long help/error strings; any specifier mismatch can break formatting at runtime.
  - **Mnemonic collisions** (`&`) may reduce keyboard usability in dialogs/menus.
  - **Length-sensitive contexts** (`maximum 31 characters`) can overflow/truncate if translation exceeds limits.
  - Occasional apparent wording quality issues/typos in Russian text (e.g., grammar/spelling inconsistencies).

- **Study notes**
  - Prioritize QA on: `fuzzy` + empty `msgstr` + high-risk formatted strings (`%...`, `!u!`, multiline help).
  - Validate accelerator uniqueness per dialog/menu group.
  - Audit `msgctxt "maximum 31 characters"` strings for length compliance.
  - For future research chunks, track whether placeholder styles are consistently preserved across the entire `ru.po` file.
