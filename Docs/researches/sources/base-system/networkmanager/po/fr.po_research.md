# Research: sources/base-system/networkmanager/po/fr.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/fr.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/fr.po/chunk-c79e01567094-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/networkmanager/po/fr.po/chunk-c79e01567094-00002-of-00003_research.md` |
| 3 | 524288-626297 | `Docs/researches/chunks/sources/base-system/networkmanager/po/fr.po/chunk-c79e01567094-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-c79e01567094-00001-of-00003`

### `sources/base-system/networkmanager/po/fr.po` (Chunk 1/3: bytes 0-262144)

**Purpose**
- French gettext catalog (`.po`) for NetworkManager.
- Maps English source strings (`msgid`) to French (`msgstr`) for daemon logs, validation errors, policy prompts, `nmcli`/`nmtui` UI text, device/connection type labels, and long settings documentation.

**Important symbols / configuration**
- PO header metadata:
  - `Project-Id-Version: NetworkManager`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2019-08-15`
  - `Language: fr`
  - `Plural-Forms: nplurals=2; plural=n>1;`
  - `X-Generator: Zanata 4.6.2`
- Core gettext constructs present: `msgid`, `msgstr`, `msgctxt`, `#, c-format`, `#, fuzzy`.
- Source references span many modules (examples): `src/core/*`, `src/libnm-core-impl/*`, `src/libnmc-setting/*`, `src/libnmc-base/*`, `src/nmcli/*`, `src/nmtui/*`, `data/org.freedesktop.NetworkManager.policy.in.in`.
- Includes generated-doc strings from `src/libnmc-setting/settings-docs.h.in` (very long help text blocks).

**Dependencies**
- Depends on gettext/i18n toolchain and exact source `msgid` stability.
- Tied to NetworkManager components and plugins (Wi-Fi, VPN, WireGuard, OVS, DHCP, crypto backends, policykit prompts).
- Runtime consumers include daemon, CLI (`nmcli`), TUI (`nmtui`), and library error/reporting paths.

**Integration role**
- Provides French localization for:
  - Authorization/policy actions.
  - Connection/device naming defaults.
  - Validation and parse errors for settings/keyfiles/routes/security.
  - User prompts for credentials/secrets.
  - Extended property documentation shown by tooling.
- This chunk is a partial view and ends mid-entry, so full-file semantics need remaining chunks.

**Risks / quality concerns observed**
- Translation staleness risk: PO revision (2019) older than POT creation (2022).
- Multiple `fuzzy` entries and some untranslated/empty `msgstr` segments.
- Terminology/typo inconsistencies visible (e.g., “Bletooth”, mixed wording quality, occasional awkward or incorrect phrasing).
- High formatting fragility: many `c-format` placeholders (`%s`, `%u`, `%d`, etc.) must stay exact.
- Security/validation strings are numerous; mistranslation could mislead troubleshooting.
- Chunk truncation at end means some strings may be incomplete in this view.

**Study notes**
- On later passes, prioritize:
  - `#, fuzzy` entries.
  - Empty `msgstr`.
  - Placeholder correctness checks (`msgfmt --check-format` / `msgfmt --check`).
  - Consistency for core terms (bridge/bond/team/VPN/WireGuard/OVS).
- Compare against remaining chunks before drawing completeness conclusions.

### Chunk 2: `chunk-c79e01567094-00002-of-00003`

### `sources/base-system/networkmanager/po/fr.po` (chunk `00002/00003`)

- **Purpose:** French gettext catalog entries for NetworkManager, mainly long property documentation strings from `src/libnmc-setting/settings-docs.h.in` plus CLI/UI/runtime messages from `nm-online`, `nmcli`, and `nmtui`.
- **Important symbols/configuration in this chunk:** Extensive NM setting keys and enums are described in translatable help text, including `NMSetting8021x`, `ipv4.*`, `ipv6.*`, bridge/VLAN/tunnel/WireGuard/Wi-Fi security fields, and flag constants like `NM_DHCP_HOSTNAME_FLAG_*`, `NM_SETTING_*`, `NM_TERNARY_*`, `NM_IP_TUNNEL_FLAG_*`. Many entries are marked `#, fuzzy`; some `msgstr` are empty.
- **Dependencies:** Depends on gettext PO workflow and source string extraction from multiple C/header templates (`src/libnmc-setting/settings-docs.h.in`, `src/nmcli/*.c`, `src/nm-online/*.c`, `src/libnmt-newt/*.c`). Runtime dependency is NetworkManager components loading translated strings via locale.
- **Integration role:** This file is the French localization layer for operator-facing docs/help/errors. It directly affects `nmcli` UX, setting descriptions in editors, and admin interpretation of security/networking options.
- **Risks observed in this chunk:**  
  - Multiple `fuzzy` entries and untranslated `msgstr ""` suggest outdated or incomplete localization.  
  - Technical mistranslations/terminology drift (e.g., username/password swaps, inconsistent property names, protocol wording) can cause misconfiguration.  
  - Security-relevant text (cert validation, private key handling, DHCP identity, WireGuard routing behavior) is verbose and precision-sensitive; translation ambiguity is high risk.  
  - Minor formatting inconsistencies (`file://` vs `file:///`, typos like “writting”, odd punctuation) may reduce trust and clarity.
- **Study notes:**  
  - Treat this chunk as a partial view; it starts/ends mid-entry, so completeness cannot be assumed.  
  - Prioritize review of `fuzzy` + empty translations tied to security/network control paths first.  
  - Cross-check French text against `settings-docs.h.in` for exact enum/value semantics before using it as operational guidance.

### Chunk 3: `chunk-c79e01567094-00003-of-00003`

### `sources/base-system/networkmanager/po/fr.po` (CHUNK `chunk-c79e01567094-00003-of-00003`)

**Purpose**
- French localization catalog for NetworkManager CLI/TUI surfaces, mainly `nmcli` and `nmtui`.
- This chunk covers interactive connection editing, device operations (Wi-Fi/LLDP/checkpoint), general/networking/radio commands, parser/runtime errors, and many UI labels.

**Important symbols / configuration markers**
- `msgid`/`msgstr`: source English string to French translation.
- `#, c-format`: format-string entries requiring placeholder preservation (`%s`, `%d`, `%u`, `%lld`).
- `#, fuzzy`: translation marked uncertain/outdated and needing review.
- `msgctxt`: context-specific translations (for overview and Wi-Fi labels).
- `msgid_plural` with indexed `msgstr[0]`, `msgstr[1]`: plural handling.
- `#~`: obsolete historical strings retained for reference.
- Source mapping comments like `#: src/nmcli/devices.c:...` indicate exact call sites.

**Dependencies**
- GNU gettext PO workflow (extraction, merge, compile).
- Upstream strings from `src/nmcli/*` and `src/nmtui/*`; translation quality depends on source-string stability.
- Runtime locale loading in NetworkManager components (CLI/TUI output paths).

**Integration role**
- User-facing diagnostics/help text in French for:
  - `nmcli connection`, `device`, `general`, `networking`, `radio`, `monitor`.
  - `nmtui` forms and connection editor pages (Wi-Fi, IP, bond/bridge/team/VLAN, WireGuard).
- Includes operational guidance strings and prompts, so it affects both UX clarity and command safety.

**Risks observed in this chunk**
- Multiple `fuzzy` entries, including newly added features (checkpoint, reload flags, migration, WireGuard fields), implying incomplete/stale localization.
- Apparently corrupted or low-quality translations (e.g., stray `erify`, typos like `Networlmanager`, grammar/terminology inconsistencies).
- Potential semantic mismatches in help text (some translated usage blocks appear to reference the wrong subcommand or malformed syntax).
- Placeholder/format risks in `c-format` strings if translator edits tokens incorrectly.
- Mixed “do not translate command token” requirements (`save`, `help`, `print`, etc.); violating these can break user instructions.

**Study notes**
- Prioritize QA on `fuzzy` + `c-format` entries first.
- Diff translated usage blocks against `msgid` for structural fidelity (arguments, flags, command names).
- Validate command-literal preservation and placeholder parity with automated `msgfmt --check-format`.
- Segment review by subsystem in this chunk: `connections.c` → `devices.c` → `general.c` → `nmcli.c` → `nmtui/*` for focused triage.
