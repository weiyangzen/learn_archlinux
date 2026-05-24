## `sources/gaming/wine/po/zh_TW.po` (Chunk `ee3755eb4d1f-00003-of-00003`)

- **Purpose:** Traditional Chinese (`zh_TW`) localization data for Wine program resources, covering UI/menu/help/error text for `winedbg`, `winefile`, `winemine`, `winhlp32`, `wmic`, `wordpad`, `write`, and `xcopy`.
- **Important symbols/configuration:** Uses PO primitives (`msgid`, `msgstr`, `msgctxt`), source mapping (`#: programs/...rc:line`), and translation state flags (`#, fuzzy`). This chunk heavily uses accelerator/mnemonic patterns (`&`, `(&X)`), escape sequences (`\n`, `\t`), and runtime format placeholders (`%s`, `%1`, `%1!d!`).
- **Dependencies:** Bound to Wine `.rc` resource strings referenced in comments; consumed by gettext/localization loading. Correct behavior depends on exact placeholder and escape preservation expected by calling C/resource code.
- **Integration role:** Provides end-user localized text for menus, dialogs, status/error messages, and full CLI help output (notably a long `xcopy` usage block), plus accelerator-context entries (e.g., alignment keys, fullscreen key, file/dir choice keys).
- **Risks observed in this chunk:**
  - `wmic` has fuzzy/stale translations (semantic mismatch in at least two entries).
  - One untranslated entry remains empty: `Example usage: wmic ALIAS get PROPERTY[,PROPERTY2,...]\n`.
  - Mnemonic collisions are possible in dense menus (Wordpad/Winefile) if `(&X)` assignments overlap.
  - Placeholder drift risk in translated diagnostic strings if `%` tokens are edited incorrectly.
- **Study notes:** Treat this as the tail chunk focused on app-facing strings and command help text; prioritize review of `#, fuzzy` and empty `msgstr` entries, then validate placeholder parity and accelerator uniqueness against the referenced `.rc` menus.
