## CHUNK: `sources/base-system/networkmanager/po/ja.po` (`chunk-ddc71d60da04-00003-of-00003`)

### Purpose
Japanese (`ja`) gettext catalog entries for NetworkManager user-facing text, mainly for `nmcli` and `nmtui`.  
This chunk is the tail segment and contains command help, prompts, status strings, warnings/errors, and many Wi‑Fi/device/general networking messages.

### Important symbols / configuration
- `msgid` / `msgstr`: source English and Japanese translation pairs.
- Source refs (`#: src/nmcli/...`, `src/nmtui/...`): map each string to C call sites.
- Flags:
  - `#, c-format`: requires strict placeholder compatibility (`%s`, `%d`, `%u`, `%lld`).
  - `#, fuzzy`: translation likely needs review/update.
- Plural/context handling:
  - `msgid_plural`, `msgstr[n]`.
  - `msgctxt` for disambiguation (e.g., Wi‑Fi/security labels).
- Translator constraints embedded in comments:
  - “do not translate command names/keywords before `::`”
  - some output is intentionally stable for script parsing (`LANG=C` note).

### Dependencies
- GNU gettext toolchain and PO parsing rules.
- NetworkManager CLI/TUI modules referenced in this chunk:
  - `src/nmcli/{connections,devices,general,nmcli,settings,utils}.c`
  - `src/nmtui/...`
- Runtime locale selection in NetworkManager/nmcli determines whether these strings are shown.

### Integration role
Acts as localization glue between C source string literals and Japanese UX in:
- interactive connection editor menus (`goto/set/remove/verify/save/...`)
- device/wifi/lldp/checkpoint command usage text
- global `nmcli` option/help output
- `nmtui` labels/forms/errors for connection and device management.

### Risks observed in this chunk
- Multiple `fuzzy` entries indicate possible stale or semantically drifted translations.
- `c-format` placeholder integrity is critical; any mismatch can break runtime formatting.
- Command-keyword translations must preserve non-translatable tokens (`save`, `help`, `print`, etc.) or UX/scripts may break.
- One entry has empty Japanese translation (`msgstr ""`) for `nmcli device checkpoint` usage text.
- A few strings appear potentially inconsistent/typo-prone (example: extra `n` in `"使い方: n nmcli device reapply..."`), worth validation.

### Study notes
- Run PO validation focused on this file/chunk:
  - `msgfmt --check --check-format po/ja.po`
- Review all `fuzzy` and empty `msgstr` entries before release.
- Spot-check translator comments where command grammar/script stability is explicitly sensitive.
- Compare with upstream POT/template to confirm newer symbols (checkpoint/migrate/wireguard-related text) are fully and correctly localized.
