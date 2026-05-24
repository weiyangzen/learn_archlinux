# Research: sources/base-system/networkmanager/po/zh_CN.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/zh_CN.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/zh_CN.po/chunk-fd05b4776703-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/networkmanager/po/zh_CN.po/chunk-fd05b4776703-00002-of-00003_research.md` |
| 3 | 524288-569667 | `Docs/researches/chunks/sources/base-system/networkmanager/po/zh_CN.po/chunk-fd05b4776703-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-fd05b4776703-00001-of-00003`

## `sources/base-system/networkmanager/po/zh_CN.po` (Chunk `00001/00003`)

### Purpose
This is the Simplified Chinese gettext catalog for NetworkManager. It localizes user-facing strings from daemon/core, `libnm*`, `nmcli`, `nmtui`, policykit prompts, crypto/parsing errors, and settings documentation text.

### Important symbols / configuration
- PO header metadata defines translation behavior:
  - `Language: zh_CN`, `Content-Type: UTF-8`
  - `Plural-Forms: nplurals=1; plural=0`
  - `POT-Creation-Date: 2022-08-15`, `PO-Revision-Date: 2021-11-09`
- Standard gettext units used throughout:
  - `msgid` / `msgstr`
  - `msgctxt` (e.g., contextual fallback connection IDs)
  - `#, c-format` (format-string safety critical)
  - `#, fuzzy` (needs review; several present in this chunk)
  - Source mapping via `#:` to C files and generated docs.
- Content scope in this chunk is broad: device types, connection validation errors, VPN/plugin loading, key/cert parsing, routing/policy syntax, and long `settings-docs.h.in` property descriptions.

### Dependencies
- Depends on gettext tooling and PO workflow (`xgettext/msgmerge/msgfmt`).
- Bound to source string keys from many NetworkManager components (`src/core`, `src/libnm-core-impl`, `src/libnmc-*`, `src/nmcli`, `src/nmtui`).
- Tied to upstream POT churn: line refs and messages shift with code updates.

### Integration role
- Runtime/UI i18n layer for Chinese locale across CLI/TUI and library-reported errors.
- Acts as a contract between code-level diagnostics and localized operator-facing output.
- Also localizes settings help text, affecting usability of `nmcli` interactive/property guidance.

### Risks
- **Format-string mismatch risk** in `c-format` entries (`%s`, `%u`, positional params like `%2$s`): can break output or cause runtime warnings.
- **Semantic drift**: many `fuzzy` entries and some untranslated/empty `msgstr` in this chunk indicate partial staleness after upstream string changes.
- **Terminology inconsistency** across networking/security terms (e.g., bridge/bond/team, secrets, PKCS paths) can confuse operators.
- **Quality defects visible in chunk** (e.g., typo-like translation such as “NetworkManger”) suggest QA gaps.
- Chunk ends mid-entry, so completeness/consistency must be verified against remaining chunks.

### Study notes
- Prioritize review of:
  1. All `#, fuzzy` entries.
  2. All `c-format` entries for placeholder parity/order.
  3. Newly added features reflected here (WireGuard, MPTCP, OVS, DNS-over-TLS docs).
  4. Long `settings-docs.h.in` paragraphs for accuracy and readability.
- For audit, diff against current upstream POT and run `msgfmt --check` plus glossary consistency checks for core networking/security terms.

### Chunk 2: `chunk-fd05b4776703-00002-of-00003`

### `sources/base-system/networkmanager/po/zh_CN.po` (chunk `00002/00003`)

- **Purpose**: Simplified Chinese localization catalog for NetworkManager user-facing text, especially long property docs from `settings-docs.h.in` and CLI/UI strings from `nmcli`, `nm-online`, and `nmtui`.
- **Important symbols/config**: Standard gettext entries (`msgid`/`msgstr`) with source anchors (`#:`), plus translation state flags like `#, fuzzy`. This chunk heavily covers:
  - IP/DHCP/DNS settings (`ipv4.*`, `ipv6.*`, routing, DAD, IAID/DUID, DNS split/priority).
  - Tunnel/VPN/WireGuard/Wi-Fi security/property descriptions.
  - `nmcli` command help, prompts, state text, and error paths.
- **Dependencies**: Depends on upstream English strings in C headers/sources (`src/libnmc-setting/settings-docs.h.in`, `src/nmcli/*.c`, `src/nm-online/*.c`, `src/libnmt-newt/*.c`) and gettext tooling/runtime loading of `.po`/`.mo`.
- **Integration role**: Provides runtime localized output for command help, interactive editor prompts, and diagnostics. Also localizes property descriptions used by CLI editors/documentation-like output.
- **Risks observed in this chunk**:
  - Multiple `fuzzy` entries and several empty `msgstr ""` (untranslated), indicating incomplete updates.
  - Some translations appear stale vs updated `msgid` semantics (e.g., default/fallback values changed upstream).
  - Terminology/typo quality issues that can mislead users in operational contexts (examples visible: `TURE`, wording drift, awkward or incorrect technical phrasing).
  - Large help-text blocks are high-churn; command additions like `connection migrate`, `device checkpoint`, `general reload` show partial translation consistency risk.
- **Study notes**:
  - This chunk is the **middle segment** and concentrates on settings/property documentation plus `nmcli` UX text.
  - Highest-value review targets: all `fuzzy`/empty entries, numeric/default-value accuracy, and command-option wording parity with `msgid`.
  - For future research passes, diff this file against adjacent chunks and upstream POT to separate genuine untranslated items from intentionally unchanged strings.

### Chunk 3: `chunk-fd05b4776703-00003-of-00003`

## `sources/base-system/networkmanager/po/zh_CN.po` (chunk `00003/00003`, bytes `524288-569667`)

**Purpose**  
This chunk is a gettext PO localization segment for Simplified Chinese (`zh_CN`) covering NetworkManager CLI/TUI user-facing text, mainly `nmcli` (`general.c`, `nmcli.c`, `settings.c`, `utils.c`) and `nmtui` pages/dialogs.

**Important symbols/configuration**  
- `msgid` / `msgstr`: English source string to Chinese translation mappings.  
- Source refs like `#: src/nmcli/general.c:...` tie each string to exact call sites.  
- `#, c-format`: format-string entries requiring strict placeholder parity (`%s`, `%d`, `%lld`).  
- `msgctxt`: context-disambiguated translations (for overview/Wi-Fi/security/units).  
- `msgid_plural` + `msgstr[0]`: plural handling entries.  
- `#, fuzzy`: translation marked uncertain/outdated (needs review).  
- `#~`: obsolete/deprecated entries retained for translator history, not active at runtime.

**Dependencies**  
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) for extraction/merge/compile to `.mo`.  
- Runtime i18n loading in NetworkManager `nmcli`/`nmtui` modules listed in source references.  
- Upstream string stability in `src/nmcli/*` and `src/nmtui/*` directly affects PO churn.

**Integration role**  
- Provides localized UX for command usage/help/errors, status lines, connection editor labels, protocol/security options (Wi-Fi/WireGuard/PPP/Bond/Bridge/VLAN/IP tunnel), and interactive prompts.  
- Acts as the text boundary between core networking logic and Chinese-speaking operators/admins.

**Risks observed in this chunk**  
- Several `fuzzy` and empty/partial translations (notably newer WireGuard fields like `Fwmark`, `Allowed IPs`, `Endpoint`, `Persistent keepalive`) can cause mixed-language UI.  
- Terminology inconsistency risk (`连接配置集`, `配置集`, `连接`, `主连接`; `Networkmanager` casing variants).  
- Quality issues in some phrasing/typos (example patterns suggest awkward grammar in a few parser errors).  
- High fragility for `c-format` strings: any placeholder mismatch can break output or crash formatting paths.  
- Translator comment indicates unresolved policy decision (`Should we translate this?`) around internal command labels.

**Study notes**  
- Prioritize QA on `fuzzy` entries and untranslated WireGuard/network-security terms.  
- Validate `%` placeholders and newline behavior against upstream `msgid`.  
- Standardize glossary for key domain terms (`profile`, `primary`, `radio`, `route`, `slave/port`).  
- Review whether command-object tokens should stay literal English or localized consistently.  
- Obsolete `#~` block is useful for migration history but should not be treated as active coverage.
