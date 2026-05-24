# Research: sources/base-system/networkmanager/po/zh_HK.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/zh_HK.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/zh_HK.po/chunk-bbd889e2c95f-00001-of-00002_research.md` |
| 2 | 262144-393378 | `Docs/researches/chunks/sources/base-system/networkmanager/po/zh_HK.po/chunk-bbd889e2c95f-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-bbd889e2c95f-00001-of-00002`

## `sources/base-system/networkmanager/po/zh_HK.po` (chunk 1/2)

**Purpose**
- Traditional Chinese (Hong Kong) gettext catalog for NetworkManager user-facing strings.
- Localizes policy prompts, device/connection labels, validation errors, crypto/cert errors, nmcli/nmtui prompts, and settings documentation text.

**Important symbols/configuration**
- Standard PO header metadata:
  - `Language: zh_HK`, `Plural-Forms: nplurals=1; plural=0;`
  - `POT-Creation-Date: 2022-08-15`, but `PO-Revision-Date: 2017-04-21` (staleness signal).
- Uses gettext features:
  - `#, fuzzy` marks uncertain/outdated translations.
  - `msgctxt` for context-specific keys (for example connection-id fallback formatting).
  - `#, c-format` for `%s/%d/%u`-style placeholders.
- Source references (`#:`) show broad coverage across:
  - Core daemon (`src/core/*`)
  - Client/core libs (`src/libnm-*`)
  - CLI/TUI (`src/nmcli/*`, `src/nmtui/*`)
  - Policy file (`data/org.freedesktop.NetworkManager.policy.in.in`)
  - Generated settings docs (`src/libnmc-setting/settings-docs.h.in`)

**Dependencies**
- Gettext/msgfmt toolchain and NetworkManager i18n build integration.
- Runtime dependency on exact msgid stability from upstream C sources and generated docs.
- Translational correctness depends on placeholder/format compatibility with original strings.

**Integration role**
- Supplies locale text shown in:
  - Authorization/polkit actions.
  - Connection activation/failure diagnostics.
  - Network setting validation and parser errors.
  - nmcli/nmtui interactive labels, prompts, and help text.
- Acts as the zh_HK UX layer across daemon, libraries, and CLI/TUI surfaces.

**Risks observed in this chunk**
- Large number of empty `msgstr ""` entries: significant untranslated surface area.
- Many `fuzzy` entries and legacy wording reused in wrong contexts (for example multiple new connection types mapped to older VPN-like text).
- Date mismatch (2017 revision vs 2022 template) suggests drift from current code paths/features (WireGuard, OVS, SR-IOV, MPTCP, etc.).
- Potential runtime formatting risk if translated `c-format` placeholders diverge from source.
- Inconsistent terminology across “network/networking/connection” and mixed locale style may reduce clarity.

**Study notes**
- Treat this file as partially localized and likely outdated; prioritize security/policy and error-path strings first.
- Validate with `msgfmt --check --statistics` to catch format and completeness issues.
- Diff against newer upstream `zh_HK.po` and neighboring locales (`zh_TW`, `zh_CN`) for terminology and missing entries.
- Because this is chunk 1/2, final conclusions on completeness should wait until the remaining tail of the file is reviewed.

### Chunk 2: `chunk-bbd889e2c95f-00002-of-00002`

## `sources/base-system/networkmanager/po/zh_HK.po` (chunk `00002/00002`)

**Purpose**
- Traditional Chinese (Hong Kong) gettext catalog for NetworkManager user-facing text.
- This chunk covers late-file entries for `libnmc-setting` property documentation plus extensive `nmcli`, `nmtui`, and `nm-online` CLI/TUI/help/error strings.

**Important symbols/configuration in this chunk**
- `msgid`/`msgstr` pairs: many `msgstr` are still empty (untranslated).
- `#, fuzzy`: many carried-over translations are marked uncertain and need review.
- `msgid_plural` with `msgstr[0]`: plural handling exists but appears incomplete in places.
- `msgctxt`: context-specific translations (for ambiguous labels like Wi-Fi/security/index values).
- Source references (`#:`) map each string to C sources like:
  - `src/libnmc-setting/settings-docs.h.in`
  - `src/nmcli/*.c`
  - `src/nmtui/*.c`
  - `src/nm-online/nm-online.c`

**Key content covered (partial-file view)**
- Detailed property docs for wired/wireless/WireGuard/security settings (MAC randomization, duplex/speed, WoL flags, PMF/FILS, WEP/WPA/SAE/OWE, routing behavior).
- `nmcli` command usage/help for `connection`, `device`, `general`, `networking`, `radio`, `agent`.
- Runtime status/error text for activation, migration/import/export, checkpointing, Wi-Fi scanning/hotspot, and editor workflows.

**Dependencies**
- GNU gettext toolchain (`msgfmt`, merge/update flows).
- Runtime consumers across NetworkManager binaries/libraries (`nmcli`, `nmtui`, `nm-online`, libnmc setting docs).
- String IDs are coupled to upstream C source and option names; semantic drift in source invalidates translations.

**Integration role**
- Drives localized UX across terminal workflows, including operational and troubleshooting paths.
- Also localizes embedded setting descriptions shown by tools that expose `nm-settings` properties.

**Risks**
- High untranslated volume means mixed-language output in zh_HK environments.
- `fuzzy` entries can be semantically wrong (especially security/routing/help text), increasing operator error risk.
- Terminology consistency risk across similar concepts (`connection`, `profile`, `device`, `active`, `default`).
- Some strings are script-sensitive CLI output; accidental meaning changes can confuse users relying on stable phrasing.

**Study notes**
- Prioritize translating/reviewing:
  - Error and warning paths (`Error: ...`, activation/import/export failures).
  - Security-sensitive prompts/options (WPA/WEP/PMF/FILS/WoL/WireGuard keys/routes).
  - `nmcli` usage/help blocks to keep command discovery usable in zh_HK.
- Resolve `fuzzy` first where existing translation appears unrelated to source meaning.
- Keep technical tokens, option names, and constants untouched (`--order`, `ifname`, `NM_SETTING_*`, etc.).
