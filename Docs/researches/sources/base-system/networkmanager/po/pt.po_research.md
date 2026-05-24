# Research: sources/base-system/networkmanager/po/pt.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/pt.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/pt.po/chunk-4bae5484846b-00001-of-00002_research.md` |
| 2 | 262144-393176 | `Docs/researches/chunks/sources/base-system/networkmanager/po/pt.po/chunk-4bae5484846b-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4bae5484846b-00001-of-00002`

## Chunk Notes — `sources/base-system/networkmanager/po/pt.po` (bytes 0–262144)

- **Purpose:** Portuguese (`pt`) gettext catalog for NetworkManager, mapping English `msgid` strings to localized `msgstr` text across daemon, libnm, nmcli/nmtui, policykit prompts, validation errors, and settings help text.
- **Key structure/symbols:** Standard PO header fields (`Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language`, `Plural-Forms`), source refs (`#:`), flags (`#, fuzzy`), format markers (`#, c-format`), context keys (`msgctxt`), and long translator comments.
- **Configuration semantics present in this chunk:** `Plural-Forms: nplurals=2; plural=(n != 1)` controls Portuguese plural handling; many entries are tied to policy authorization messages, connection type names, and property validation errors from `nm-setting-*` and `nm-keyfile`.
- **Dependencies:** GNU gettext toolchain and NetworkManager build/runtime i18n pipeline; tightly coupled to upstream source strings from modules like `src/core/*`, `src/libnm-core-impl/*`, `src/libnmc-setting/*`, `src/nmcli/*`, and generated settings docs.
- **Integration role:** User-facing localization layer for operational feedback (errors, prompts, auth dialogs, nmcli interactive help). If untranslated, UI falls back to English; if mistranslated, user guidance can become misleading.
- **Observed quality/risk signals:** Large number of empty `msgstr` values and many `fuzzy` entries; several fuzzy translations appear semantically wrong (VPN-related text reused for unrelated errors/options). Header dates suggest catalog lag (`POT` 2022 vs `PO-Revision` 2020).
- **Formatting/safety risks:** `c-format` entries must preserve placeholders (`%s`, `%d`, `%u`, etc.); bad translations here can break message formatting or diagnostics clarity.
- **Study notes for next pass:** Prioritize review of fuzzy entries with format specifiers, policykit permission strings, security/auth prompts, and high-frequency validation errors; this chunk ends mid-entry, so final quality assessment needs chunk 2.

### Chunk 2: `chunk-4bae5484846b-00002-of-00002`

## `sources/base-system/networkmanager/po/pt.po` (chunk `00002-of-00002`)

- **Purpose**
  - Portuguese gettext catalog for NetworkManager user-facing text.
  - This chunk is dominated by `msgid` entries from `settings-docs.h.in` (property documentation) plus `nm-online`, `nmcli`, and `nmtui` CLI/TUI help, prompts, statuses, and errors.

- **Important symbols / configuration**
  - Standard gettext constructs: `msgid`, `msgstr`, `msgid_plural`, `msgctxt`.
  - Source mapping comments (`#: src/...`) tie each string to specific C sources.
  - Format-sensitive markers appear: `#, c-format` and `#, fuzzy`.
  - Many entries in this chunk have empty `msgstr` (not translated yet); some fuzzy mappings are present.

- **Dependencies**
  - Gettext i18n pipeline (`po` catalog compilation and runtime lookup).
  - Upstream string emitters in:
    - `src/libnmc-setting/settings-docs.h.in`
    - `src/nm-online/*.c`
    - `src/nmcli/*.c`
    - `src/nmtui/*.c`
  - Runtime consumers are NetworkManager CLI tools and TUI screens.

- **Integration role**
  - Provides localized UX for:
    - Connection property docs (MAC randomization, WireGuard, Wi‑Fi security/options, hostname policy, etc.).
    - `nmcli` command usage/help text, validation errors, activation/deactivation feedback.
    - `nmtui` labels, menus, dialogs, and connection editor fields.

- **Risks**
  - Large untranslated surface (`msgstr ""`) likely causes fallback to English and inconsistent UX.
  - `fuzzy` entries can be semantically wrong (example in chunk: “Connecting” mapped to VPN-related text).
  - `c-format` strings require exact placeholder preservation (`%s`, `%d`, `%u`, positional formats); translation mistakes can break output or cause runtime format issues.
  - Long technical help strings are high-churn; drift from source can make localized docs inaccurate.

- **Study notes**
  - Prioritize review of:
    - `#, c-format` + plural/context entries first (highest breakage risk).
    - Security/networking semantics (WPA/WEP/OWE/PMF/FILS, MAC policies, WireGuard routing/fwmark) for terminology consistency.
    - `nmcli` usage blocks, since they are frequently copied into scripts/docs and must stay precise.
  - This chunk appears to be the “operations/help/UI text” heavy half of the file rather than low-level daemon logs.
