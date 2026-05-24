### `sources/base-system/networkmanager/po/gd.po` (chunk `00002-of-00002`)

**Purpose**
- Gaelic (`gd`) gettext catalog for NetworkManager user-facing text.
- This chunk is dominated by:
  - `nm-settings` property documentation strings (`settings-docs.h.in` references).
  - `nmcli` command usage/help text, status/error messages.
  - `nmtui` labels, dialogs, and form fields.
- It maps English `msgid` to localized `msgstr`; many entries here are still untranslated (`msgstr ""`), plus several `#, fuzzy` and obsolete `#~` entries.

**Important symbols/configuration surfaced in this chunk**
- PO mechanics: `msgid`, `msgstr`, `msgctxt`, `msgid_plural` + `msgstr[n]`, `#, c-format`, `#, fuzzy`, `#~`.
- NetworkManager setting constants exposed in user docs, e.g. `NM_SETTING_*`, `NM_VLAN_FLAG_*`, Wi-Fi/WireGuard/WPS/PMF/FILS enums, etc.
- CLI grammar text for `nmcli` objects and commands (`general`, `connection`, `device`, `agent`, `monitor`) and many option contracts (`--order`, `--plugin`, `--rescan`, `--wait`, etc.).
- Translator constraints appear inline (e.g., “do not translate command names/keywords before ::”).

**Dependencies**
- Generated from strings in `src/libnmc-setting/settings-docs.h.in`, `src/nmcli/*.c`, `src/nmtui/*.c`.
- Runtime dependency on gettext/libintl locale loading and compiled `.mo` output from this `.po`.
- Formatting safety depends on preserving `c-format` placeholders (`%s`, `%d`, `%u`, `%lld`, positional `%1$s`, etc.).

**Integration role**
- Provides localized UX for terminal/network tooling across:
  - documentation-like property descriptions,
  - command help/man-style usage,
  - interactive editor prompts,
  - errors/warnings/status lines.
- Acts as the bridge between source code message IDs and Gaelic output in CLI/TUI interfaces.

**Risks**
- Empty `msgstr` entries cause English fallback, producing mixed-language UX.
- `fuzzy` entries may be semantically stale after upstream source changes.
- High breakage risk if placeholders or command tokens are altered in translation.
- Script-sensitive output strings (explicitly warned in comments) can break automation if translated/edited incorrectly.
- Long security/networking descriptions are easy to mistranslate (e.g., routing, MAC randomization, PMF/FILS behavior), potentially misleading users.

**Study notes**
- Treat this as a data/UX contract file, not executable logic.
- Prioritize review of:
  - `c-format` and pluralized entries,
  - translator-note-protected command/help lines,
  - fuzzy + obsolete blocks for cleanup/regeneration.
- For semantic validation, cross-check key `msgid`s against referenced source files before updating translations.
