# Research: sources/base-system/networkmanager/po/gd.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/gd.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/gd.po/chunk-002dcd94c8e6-00001-of-00002_research.md` |
| 2 | 262144-423689 | `Docs/researches/chunks/sources/base-system/networkmanager/po/gd.po/chunk-002dcd94c8e6-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-002dcd94c8e6-00001-of-00002`

### CHUNK `chunk-002dcd94c8e6-00001-of-00002` (`gd.po`)
**Source file:** [sources/base-system/networkmanager/po/gd.po](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/po/gd.po)

- **Purpose**
  - Scottish Gaelic (`gd`) gettext catalog for NetworkManager user-facing text.
  - Localizes daemon, library, `nmcli`, `nmtui`, policy, validation, and error/help messages.

- **Important symbols / configuration**
  - PO header metadata: `Project-Id-Version`, `POT-Creation-Date: 2022-08-15`, `PO-Revision-Date: 2016-01-29`, translator/team fields.
  - Plural rule is explicitly defined: `nplurals=4` with Gaelic-specific formula.
  - Uses gettext markers: `msgid`, `msgstr`, `msgctxt`, `#, c-format`, and `#, fuzzy`.
  - `#: path:line` references map each string to upstream C/source templates for traceability.

- **Dependencies**
  - GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and NetworkManager POT generation.
  - Runtime localization path via libc/gettext locale resolution (`LANG`/`LC_MESSAGES`).
  - Tight coupling to many modules (`src/core`, `libnm-*`, `nmcli`, `nmtui`, policy files).

- **Integration role**
  - Central locale asset consumed across CLI/UI/auth flows.
  - Includes high-impact domains: connection validation failures, auth prompts, VPN/WireGuard secrets, device type names, and policy authorization messages.

- **Risks**
  - Large number of empty `msgstr ""` entries implies fallback to English and partial localization.
  - Many `fuzzy` entries suggest stale or uncertain translations.
  - Header dates show likely drift (catalog revision much older than template date), increasing mismatch risk.
  - `c-format` strings require strict placeholder compatibility; bad translations can cause runtime formatting issues.

- **Study notes**
  - This chunk is a **partial view** (first half) and already shows broad coverage of errors/config docs.
  - Prioritize auditing: policy/auth text, secrets prompts, and `c-format` validation errors.
  - Run translation QA (`msgfmt --check-format --statistics`) and re-merge against latest POT.
  - Compare with a fully maintained locale to fill untranslated/fuzzy entries consistently for technical terms.

### Chunk 2: `chunk-002dcd94c8e6-00002-of-00002`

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
