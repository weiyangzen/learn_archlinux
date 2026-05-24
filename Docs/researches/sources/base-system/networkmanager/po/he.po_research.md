# Research: sources/base-system/networkmanager/po/he.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/he.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/he.po/chunk-068a1c4d8533-00001-of-00002_research.md` |
| 2 | 262144-377505 | `Docs/researches/chunks/sources/base-system/networkmanager/po/he.po/chunk-068a1c4d8533-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-068a1c4d8533-00001-of-00002`

## CHUNK Notes: `sources/base-system/networkmanager/po/he.po` (chunk `chunk-068a1c4d8533-00001-of-00002`)

### Purpose
- GNU gettext PO catalog for Hebrew (`Language: he`) localization of NetworkManager.
- Maps English `msgid` strings (from core daemon, libnm, nmcli/nmtui, policy descriptions, crypto/validation errors, settings docs) to Hebrew `msgstr`.
- In this chunk, most `msgstr` entries are empty, so Hebrew output likely falls back to English for those strings.

### Important symbols / configuration
- Header metadata:
  - `Project-Id-Version: NetworkManager`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2016-04-16` (very old vs POT date)
  - `Plural-Forms: nplurals=2; plural=(n != 1)`
- PO mechanics used heavily:
  - `#:` source references (where string is used)
  - `msgctxt` for context-sensitive keys (for example fallback connection IDs)
  - `#, c-format` for printf-style placeholders (`%s`, `%u`, `%d`, etc.)
  - `#, fuzzy` appears on at least some entries (translation may be stale/inexact)

### Dependencies
- Depends on gettext/i18n toolchain and NetworkManager’s extraction workflow (`xgettext`-style references across many C sources).
- Runtime consumers are all components emitting these strings: daemon, client libraries, `nmcli`, `nmtui`, policy/auth prompts.

### Integration role
- Central localization surface for user-visible diagnostics, policy prompts, device/connection type names, and settings documentation/help text.
- Because it includes strings from many subsystems (Wi-Fi, VPN, WireGuard, OVS, IP config, crypto, DHCP, etc.), this single file strongly affects consistency of Hebrew UX across CLI/TUI and service messages.

### Risks
- Large untranslated coverage (`msgstr ""`) means mixed-language UX and reduced usability for Hebrew users.
- Old `PO-Revision-Date` vs newer POT suggests drift; newer features/terms may be missing or semantically outdated.
- `c-format` strings are high-risk for translation errors (placeholder order/count/type must remain valid).
- Security/validation/crypto errors are present; poor translation quality here can mislead troubleshooting and incident response.
- This is chunk 1/2; last entry is truncated, so complete state requires chunk 2.

### Study notes
- Prioritize review of:
  - `c-format` entries,
  - `msgctxt`-scoped strings,
  - `fuzzy` entries,
  - high-impact auth/security/network-failure diagnostics.
- Compare with a more up-to-date locale file (if available) to backfill missing translations and terminology consistency.
- Run PO validation (`msgfmt --check`) after edits to catch format/plural issues early.

### Chunk 2: `chunk-068a1c4d8533-00002-of-00002`

### `sources/base-system/networkmanager/po/he.po` (CHUNK `00002-of-00002`)

- **Purpose**
  - GNU gettext PO catalog for Hebrew (`he`) localization of NetworkManager.
  - This chunk is dominated by `msgid` entries for:
    - `libnmc-setting` property documentation strings (Wi‑Fi/WireGuard/IP settings text),
    - `nm-online`, `nmcli`, and `nmtui` CLI/TUI help, prompts, status, and error messages.

- **Important symbols/configuration**
  - Standard PO constructs: `msgid`, `msgstr`, source refs `#:` to C files/line numbers.
  - Metadata flags used here:
    - `#, c-format` for printf-style placeholders (`%s`, `%d`, `%u`, etc.).
    - `#, fuzzy` marks uncertain/outdated translations needing review.
    - `msgid_plural` with indexed `msgstr[n]` for plural handling.
    - `msgctxt` context disambiguation (e.g., Wi‑Fi/security contexts).
  - Many entries in this chunk have empty `msgstr`, indicating untranslated or not yet finalized strings in this snapshot.

- **Dependencies**
  - Gettext/libintl toolchain (`xgettext/msgmerge/msgfmt`) and locale loading at runtime.
  - NetworkManager components referenced by source locations:
    - `src/libnmc-setting/*`
    - `src/nm-online/*`
    - `src/nmcli/*`
    - `src/nmtui/*`

- **Integration role**
  - Connects compiled NetworkManager binaries to localized UX text in Hebrew across:
    - connection/profile editing flows,
    - device and Wi‑Fi operations,
    - policy/agent flows,
    - diagnostics and command usage output.
  - Especially important for operator-facing safety/validation messages and interactive prompts.

- **Risks**
  - `c-format` mismatch risk (placeholder count/order/type) can break runtime formatting or produce misleading output.
  - `fuzzy`/empty translations reduce usability and may expose mixed-language UI.
  - Plural-form correctness depends on PO header (not visible in this chunk); misconfiguration causes grammatically wrong output.
  - Security/network terms (WEP/WPA3/PMF/FILS/WireGuard fields) are high-impact for mistranslation.

- **Study notes**
  - Prioritize review of:
    - Wi‑Fi security/property docs (`settings-docs.h.in` references),
    - `nmcli connection/device/general` usage and error paths,
    - interactive editor/menu commands in `nmcli/connections.c`,
    - TUI labels/buttons (`nmtui/*`) for consistency.
  - Validate placeholders and plurals with `msgfmt -c` and manual spot-checks of translated command examples/prompts.
