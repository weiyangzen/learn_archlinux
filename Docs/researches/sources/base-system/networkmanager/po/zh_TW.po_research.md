# Research: sources/base-system/networkmanager/po/zh_TW.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/zh_TW.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/zh_TW.po/chunk-029f138db949-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/networkmanager/po/zh_TW.po/chunk-029f138db949-00002-of-00003_research.md` |
| 3 | 524288-553139 | `Docs/researches/chunks/sources/base-system/networkmanager/po/zh_TW.po/chunk-029f138db949-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-029f138db949-00001-of-00003`

## Chunk Notes: `sources/base-system/networkmanager/po/zh_TW.po` (part 1/3, bytes 0-262144)

### Purpose
This is a GNU gettext `.po` localization catalog for NetworkManager Traditional Chinese (`zh_TW`).  
It maps upstream English UI/CLI/error strings (`msgid`) to localized `msgstr` text used across daemon, libraries, `nmcli`, and `nmtui`.

### Important Symbols / Configuration
- Header metadata:
  - `Project-Id-Version: NetworkManager`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2019-06-28` (translation appears older than template)
  - `Language: zh_TW`
  - `Plural-Forms: nplurals=1; plural=0;`
- Translation mechanics visible in chunk:
  - `msgid` / `msgstr`
  - `msgctxt` (context-specific translations, e.g. connection id fallback)
  - `#, fuzzy` markers (needs review/possibly outdated translation)
  - Some entries with empty `msgstr` (untranslated)
- Source references (`#:`) point to many modules:
  - Core daemon/policy (`src/core/...`, polkit policy strings)
  - Client libs (`src/libnm-client-impl/...`, `src/libnm-core-impl/...`)
  - CLI/TUI (`src/nmcli/...`, `src/nmtui/...`)
  - Crypto and plugin subsystems

### Dependencies
- Depends on gettext PO toolchain semantics and runtime locale loading.
- Indirectly depends on string extraction from many C sources listed in references.
- Build/install integration is through NetworkManager i18n pipeline (PO → MO compilation and locale install).

### Integration Role
- Provides user-facing Traditional Chinese text for:
  - Authorization/policy prompts
  - Connection/device type labels
  - Validation and parsing errors
  - Security/authentication messages
  - `nmcli` interactive prompts and settings documentation text
- Because references span many subsystems, this file is a broad UX layer across almost all NetworkManager user-visible surfaces.

### Risks / Quality Concerns Seen in This Chunk
- **Staleness risk:** template date (2022) newer than PO revision (2019).
- **Coverage risk:** multiple `fuzzy` and blank `msgstr` entries imply untranslated or potentially incorrect strings.
- **Consistency risk:** mixed terminology and style (Traditional + some Simplified wording patterns), which can reduce clarity.
- **Operational clarity risk:** many strings are validation/security errors; mistranslation could mislead troubleshooting or policy decisions.
- **Large-doc block risk:** embedded long setting documentation strings are harder to keep synchronized with behavior changes.

### Study Notes
- Focus review on:
  1. `#, fuzzy` entries and empty `msgstr`.
  2. Security/auth/policy strings (`802.1x`, VPN, cert/crypto, secrets, polkit).
  3. Newer features likely added after 2019 (e.g., WireGuard/MPTCP/OVS-related wording in this chunk).
- Verify terminology consistency for key networking terms (`connection`, `interface`, `gateway`, `route`, `peer`, `key`, `secret`).
- Since this is chunk 1/3, final assessment should be revisited after checking later chunks for continued untranslated/fuzzy density.

### Chunk 2: `chunk-029f138db949-00002-of-00003`

### `sources/base-system/networkmanager/po/zh_TW.po` (chunk `262144-524288`)

- **Purpose**: Traditional Chinese (`zh_TW`) gettext catalog for NetworkManager user-facing text. This chunk is mostly translations for `libnmc` setting docs, `nmcli` CLI help/errors, and `nmtui` labels.
- **Important symbols/configuration**: Uses standard PO entries (`msgid`/`msgstr`), source references (`#:`), and quality markers like `#, fuzzy`. Many setting descriptions expose config enums/flags such as `NM_SETTING_*`, `NM_IP_TUNNEL_*`, DHCP/IPv4/IPv6/Wi-Fi/WireGuard options, and nmcli command grammar/help blocks.
- **Dependencies**: Tied to upstream source strings from files like `src/libnmc-setting/settings-docs.h.in`, `src/nmcli/*.c`, and `src/nmtui/*.c`. Built through gettext tooling (`msgfmt`) and loaded at runtime when locale is `zh_TW`.
- **Integration role**: This file localizes operational UX for command-line/network configuration workflows. It directly affects how admins read option semantics, error diagnostics, and interactive prompts in `nmcli`/`nmtui`.
- **Risks observed in this chunk**:
  - Many untranslated entries (`msgstr ""`), especially in newer settings docs.
  - Multiple `fuzzy` entries indicate potentially outdated translations after source changes.
  - Some translated strings appear partially garbled or mixed with untranslated English fragments, which can mislead users on security/routing semantics.
  - Terminology inconsistency across advanced networking features (policy routing, Split DNS, Wi-Fi security modes) may cause operator error.
- **Study notes**:
  - Prioritize review of `fuzzy` and empty `msgstr` entries for high-impact networking/security options.
  - Validate with `msgfmt --check` and targeted runtime spot-checks in `nmcli connection/device/general` help paths.
  - Cross-check long technical strings (DHCP IDs, DNS priority rules, WireGuard defaults, Wi-Fi key management) against current `msgid` to avoid stale behavior descriptions.

### Chunk 3: `chunk-029f138db949-00003-of-00003`

## `sources/base-system/networkmanager/po/zh_TW.po` (chunk `00003/00003`)

**Purpose**
- Traditional Chinese (`zh_TW`) gettext catalog segment for NetworkManager, mainly `nmtui` UI strings (PPP, Wi-Fi, WireGuard, connect/edit flows) plus many obsolete historical strings at file tail.

**Important symbols/configuration in this chunk**
- `msgid` / `msgstr`: source English text and localized Chinese text.
- `#:` source references (e.g., `src/nmtui/nmt-page-wifi.c:...`) tie each string to exact code callsites.
- `msgctxt`: disambiguation context (`"Wi-Fi"`, `"Wi-Fi security"`, `"WEP key index"`, `"seconds"`).
- `#, fuzzy`: translation marked uncertain/outdated; should be reviewed before release-quality localization.
- `#, c-format`: format placeholders must remain semantically correct (e.g., `%s`, `%d`).
- `#~`: obsolete entries retained for history; not active in runtime catalogs.

**Dependencies**
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and NetworkManager i18n build steps.
- Runtime consumers are NetworkManager components referenced by `#:` (notably `nmtui` pages/editors).

**Integration role**
- Supplies localized labels/errors for TUI workflows: connection activation/deactivation, hostname set, Wi-Fi security choices, WireGuard peer fields, PPP options.
- Ensures translated UX consistency across multiple `nmtui` modules referenced in this chunk.

**Risks observed**
- Several untranslated/partial strings remain (e.g., empty `msgstr` for `"Enhanced Open (OWE)"`, `"Fwmark"`, `"Allowed IPs"`, `"Endpoint"`, `"Persistent keepalive"`).
- Multiple `fuzzy` entries appear incorrect semantically (e.g., `"WPA3 Personal"` mapped to WPA/WPA2 text; WireGuard labels mapped to unrelated prior strings).
- Terminology quality issues: `"Metric"` translated as `"公制"` (measurement system) likely wrong in routing context.
- Large obsolete block (`#~`) indicates translation drift across versions; useful history but can hide needed refresh work.

**Study notes**
- Prioritize auditing all `fuzzy` and empty `msgstr` entries in active (non-`#~`) section.
- Validate `c-format` messages for placeholder integrity after edits.
- Cross-check networking terminology consistency (route, peer, key, endpoint, metric) across `nmtui` pages.
