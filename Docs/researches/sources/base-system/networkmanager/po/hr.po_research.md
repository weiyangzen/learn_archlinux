# Research: sources/base-system/networkmanager/po/hr.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/hr.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/hr.po/chunk-a98da33c1cf2-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/networkmanager/po/hr.po/chunk-a98da33c1cf2-00002-of-00003_research.md` |
| 3 | 524288-574912 | `Docs/researches/chunks/sources/base-system/networkmanager/po/hr.po/chunk-a98da33c1cf2-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a98da33c1cf2-00001-of-00003`

### `sources/base-system/networkmanager/po/hr.po` (chunk 1/3)

**Purpose**
- Croatian (`hr`) gettext catalog for NetworkManager UI/CLI/daemon text.
- Localizes policy descriptions, runtime errors, validation messages, device/connection type labels, and interactive prompts.

**Important symbols / configuration**
- PO header metadata is present and meaningful:
  - `Language: hr`, `Plural-Forms: nplurals=3; ...`
  - `POT-Creation-Date: 2022-08-15`, `PO-Revision-Date: 2022-03-31`
- Uses gettext constructs heavily:
  - `msgid` / `msgstr`
  - `msgctxt` (e.g., context-specific IDs like fallback connection naming)
  - flags like `#, c-format` (printf placeholders must match)
  - `#, fuzzy` markers (translation may be stale/needs review)
- Source references (`#:`) map each string to exact NM source files (core, libnm, nmcli, nmtui, crypto, VPN, settings docs).

**Dependencies**
- GNU gettext toolchain (`msgfmt`, `msgmerge`) and locale runtime loading.
- Tight coupling to NetworkManager string keys from many modules (policy, config parsing, validation, secrets, crypto, VPN plugins, device state reasons).

**Integration role**
- Runtime user-facing text layer across:
  - daemon/log/config errors,
  - nmcli/nmtui prompts and status labels,
  - policykit action descriptions,
  - setting validation errors and documentation help text.
- Acts as a cross-module “surface map” of what users/operators actually see.

**Risks**
- `fuzzy` entries indicate potential semantic drift (example: PAN/NAP wording shifts).
- Placeholder integrity risk (`%s`, `%u`, `%lld`, etc.); bad translation can break formatting or clarity.
- Some entries are untranslated/empty (`msgstr ""` appears in this chunk), causing fallback to English and mixed-language UX.
- Security/ops impact: mistranslated policy or validation text can mislead troubleshooting and permission decisions.

**Study notes**
- This chunk already exposes large functional coverage: Wi-Fi auth rules, IP/VLAN/VXLAN/VRF/WireGuard validation, OVS/team/bond logic, crypto/cert parsing, VPN plugin loading, and nmcli help docs.
- For later chunks, prioritize:
  1. untranslated + fuzzy entries,
  2. format-string parity checks,
  3. high-impact strings (auth, certs, policy, destructive/network-state messages).

### Chunk 2: `chunk-a98da33c1cf2-00002-of-00003`

## CHUNK Notes — `sources/base-system/networkmanager/po/hr.po` (bytes 262144–524288)

### Purpose
This chunk is part of the Croatian (`hr`) gettext catalog for NetworkManager. It localizes:
- `libnmc` setting/property documentation (mostly from `src/libnmc-setting/settings-docs.h.in`)
- CLI/TUI runtime messages for `nmcli`, `nm-online`, `nmtui`, and related modules.

### Important symbols / configuration patterns
- Core gettext units: `msgid` (English source), `msgstr` (Croatian translation).
- Source mapping via `#:` comments (file + line), useful for tracing each string back to C headers/sources.
- Translation-state markers:
  - `#, fuzzy` entries indicate uncertain/outdated translations.
  - Empty `msgstr ""` entries indicate untranslated strings.
- Formatting-sensitive entries:
  - `c-format` strings with `%s`, `%d`, `%u`, `%zd`, etc.
  - plural forms via `msgid_plural` + `msgstr[0..]`.
- Many strings describe typed property values/enums (e.g., `NM_SETTING_*`, `NM_DHCP_*`, `NM_TERNARY_*`, `NM_IP_TUNNEL_*`), so terminology precision matters.

### Dependencies
- Depends on NetworkManager source message templates (from code and docs headers).
- Uses GNU gettext toolchain behavior (`xgettext/msgmerge/msgfmt`) and runtime locale loading.
- Operationally tied to modules referenced in comments (`nmcli`, `nm-online`, `libnmc-setting`, `nmtui`).

### Integration role
- User-facing localization layer for:
  - property help text shown via CLI/docs-like output,
  - command usage/help screens,
  - runtime status/error/warning messages.
- Critical for non-English usability of connection setup, troubleshooting, and advanced networking features.

### Risks observed in this chunk
- Multiple untranslated `msgstr ""` entries in newer/advanced properties (coverage gaps).
- Several `fuzzy` entries and visibly stale wording suggest drift from updated upstream `msgid`.
- High placeholder density (`%...`) raises risk of runtime formatting issues if altered incorrectly.
- Security/networking semantics (routing, DHCP, MAC spoofing, WireGuard, WPA/WEP, policy routing) can be misinterpreted if translation quality is weak.
- Some translated strings contain typos/awkward phrasing, potentially reducing operator clarity.

### Study notes
- Prioritize QA on `c-format` and pluralized entries first (highest breakage impact).
- Review all `fuzzy` and empty `msgstr` entries against current upstream semantics.
- Validate terminology consistency for networking concepts (gateway/default-route, DNS priority, DHCP identifiers, tunnel/macsec/wireguard terms).
- For maintenance, this chunk is a strong indicator that translation sync with newer NetworkManager settings is incomplete.

### Chunk 3: `chunk-a98da33c1cf2-00003-of-00003`

## `sources/base-system/networkmanager/po/hr.po` (chunk `00003/00003`)

### Purpose
Croatian (`hr`) gettext catalog for NetworkManager user-facing strings, mainly `nmcli` and `nmtui` UI/CLI text. This chunk is the later portion of the catalog, covering command help, errors, connection editing flows, protocol labels, and many network-type-specific UI terms.

### Important symbols / configuration
- `msgid` / `msgstr`: source English string to Croatian translation.
- Source refs like `#: src/nmcli/nmcli.c:243` map each string back to C sources.
- `msgctxt` is used to disambiguate same words in different contexts (e.g., Wi-Fi, seconds, overview).
- Pluralization appears via `msgid_plural` + `msgstr[0..2]` (Croatian has 3 plural forms).
- Obsolete strings are prefixed with `#~`; kept for history, not active at runtime.
- At least one untranslated entry is visible: `msgid "Fwmark"` has empty `msgstr ""`.

### Dependencies
- Gettext toolchain/runtime (`msgfmt`, locale loading) and NetworkManager i18n hooks.
- Depends on string keys emitted by `nmcli`/`nmtui` source; correctness is tightly coupled to upstream `msgid` stability.

### Integration role
- Loaded when system/user locale is Croatian.
- Affects operator-facing output for:
  - CLI usage/help and validation errors (`nmcli`).
  - Interactive TUI labels, actions, dialogs, and network security/settings terminology (`nmtui`).
- No business logic; purely presentation/localization layer.

### Risks
- Translation quality issues can mislead users in operational contexts (network/security settings).
- Partial untranslated terms (`Fwmark`) reduce UI consistency.
- Terminology drift vs upstream features (WireGuard/WPA3/etc.) can create confusion.
- Obsolete `#~` blocks are large; maintainers may mistakenly edit inactive entries.

### Study notes
- Prioritize review of high-impact strings: authentication, routing, activation/deactivation, deletion confirmation.
- Run `msgfmt --check` and translation QA (`msgattrib`/`msgcmp`) to catch format/plural/context issues.
- Compare key terms with current upstream glossary for consistency (especially VPN/Wi-Fi security and WireGuard terms).
