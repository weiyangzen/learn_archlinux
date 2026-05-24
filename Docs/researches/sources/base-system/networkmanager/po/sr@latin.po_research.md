# Research: sources/base-system/networkmanager/po/sr@latin.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/sr@latin.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/sr@latin.po/chunk-067746f02a04-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/networkmanager/po/sr@latin.po/chunk-067746f02a04-00002-of-00003_research.md` |
| 3 | 524288-658021 | `Docs/researches/chunks/sources/base-system/networkmanager/po/sr@latin.po/chunk-067746f02a04-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-067746f02a04-00001-of-00003`

## `sources/base-system/networkmanager/po/sr@latin.po` (CHUNK `chunk-067746f02a04-00001-of-00003`)

### Purpose
- Serbian (Latin script) localization catalog for NetworkManager, mapping English `msgid` strings to Serbian `msgstr`.
- Covers user-facing text across daemon, CLI/TUI, policy prompts, validation errors, crypto/plugin failures, and settings documentation.

### Important symbols / configuration
- Standard gettext PO structure: header + many `msgid`/`msgstr` pairs, with `#:` source references.
- Header metadata is significant:
  - `POT-Creation-Date: 2026-03-12`
  - `PO-Revision-Date: 2026-03-20`
  - `Language: sr`
  - `Plural-Forms: nplurals=4; ...` (Serbian plural rules).
- Uses `msgctxt` for disambiguation (e.g., connection fallback ID formats, long device name).
- Uses `#, c-format` in many entries; format placeholders (`%s`, `%u`, `%d`, `%lld`, etc.) must remain compatible.
- Includes long translatable documentation blocks from `settings-docs.h.in`, not only short UI strings.

### Dependencies
- Gettext PO toolchain and runtime localization loading in NetworkManager components.
- Tight coupling to source strings from many modules (`src/core`, `libnm-*`, `nmcli`, `nmtui`, policy files, plugin loaders, crypto backends).
- Depends on exact placeholder/type compatibility with upstream C format strings and contexts.

### Integration role
- Central locale layer for Serbian output in:
  - authorization/polkit messages,
  - connection/device type labels,
  - validation and parser errors,
  - nmcli/nmtui interactive prompts,
  - VPN/plugin/crypto diagnostics,
  - settings help text shown to users.
- Because references span many subsystems, this file is effectively cross-cutting i18n glue for the whole NetworkManager UX in Serbian.

### Risks observed in this chunk
- Placeholder integrity risk: many `c-format` messages; any mismatch can break output or crash formatting paths.
- Terminology consistency risk across huge domain surface (Wi-Fi/WPA/WEP/WireGuard/OVS/etc.) and mixed transliteration choices.
- Potential quality drift in very long docs/help text (readability, truncation, stale semantics).
- Chunk ends mid-entry (partial file view), so completeness/consistency cannot be concluded yet.
- A few translations appear awkward/inconsistent in style; should be reviewed but not auto-corrected without glossary policy.

### Study notes
- Next pass should run automated checks (`msgfmt --check`) for placeholder/plural/context correctness.
- Build a terminology/glossary checklist for repeated technical terms (MAC, VLAN, gateway, controller, plugin, etc.) before editing.
- In remaining chunks, focus on:
  - unfinished/fuzzy entries,
  - context collisions (`msgid` reused with different meanings),
  - long `settings-docs` block consistency and punctuation style.

### Chunk 2: `chunk-067746f02a04-00002-of-00003`

### CHUNK Notes — `sources/base-system/networkmanager/po/sr@latin.po` (chunk-067746f02a04-00002-of-00003)

**Purpose**
- This chunk is a Serbian Latin (`sr@latin`) gettext catalog segment for NetworkManager.
- It localizes:
  - `NMSetting` property documentation strings (mostly from `src/libnmc-setting/settings-docs.h.in`, ids ~62–520).
  - User-facing CLI/TUI text from `nm-online`, `nmcli`, and `nmtui` (`OK`, errors, usage/help text, status labels).

**Important symbols / configuration surface**
- Core gettext structure: `msgid` (English source), `msgstr` (Serbian translation), source refs via `#:` comments.
- Strong concentration of networking configuration vocabulary:
  - `802-1x`, EAP/PEAP/TTLS/TLS, cert/password flags.
  - IPv4/IPv6 behavior (`method`, `gateway`, `route-table`, DHCP options, DNS priorities/options).
  - Tunnel/virtual interfaces: WireGuard, VXLAN, GENEVE, GRE/IPIP, MACsec, SR-IOV, OVS, team/bond/bridge/VLAN.
- Version-sensitive semantics are embedded in docs (`Since 1.24`, `1.34`, `1.52`), so translation must preserve temporal qualifiers.
- Formatting-sensitive entries present:
  - C-format placeholders (`%s`).
  - Escapes/newlines in usage blocks (`\n`), quoted literals, code-like tokens (`--help`, property names).

**Dependencies and integration role**
- Depends on gettext tooling and NetworkManager’s message extraction pipeline.
- Runtime impact areas:
  - `nmcli` help/diagnostics.
  - `nm-online` status/errors.
  - `nmtui` dialogs/prompts.
  - Property descriptions shown to users/admins (including security-critical settings guidance).
- References indicate cross-module integration between libnmc docs and command frontends.

**Risks in this chunk**
- **Placeholder/escape corruption risk**: any `%s`, newline, or quoting mismatch can break rendering or format checks.
- **Semantic drift risk** in security-sensitive text (cert validation, DHCP identity, PMF/FILS/WEP/WPA behavior).
- **Terminology inconsistency/typos** visible in places (example patterns: mixed transliterations, occasional lexical mistakes), which can reduce operator clarity.
- **Long usage blocks** are easy to desynchronize from upstream command syntax when source changes.

**Study notes**
- Validate with `msgfmt --check --check-format` to catch format/placeholder issues.
- Prioritize review of entries that:
  - mention auth/crypto flags,
  - include deprecation/version notes,
  - define CLI usage grammar.
- For future diffs, track `settings-docs.h.in` line movement and revalidate translated property names/enum literals remain exact.

### Chunk 3: `chunk-067746f02a04-00003-of-00003`

## `sources/base-system/networkmanager/po/sr@latin.po` (chunk `...00003-of-00003`)

**Purpose**
- Serbian Latin (`sr@latin`) localization catalog for NetworkManager CLI/TUI surfaces.
- This chunk is heavily focused on `nmcli`/`nmtui` user-facing text: command usage, interactive editor help, prompts, status labels, and error/warning messages.

**Important symbols/configuration**
- Core gettext units: `msgid` (English source), `msgstr` (localized output), plus `msgid_plural`/`msgstr[0..]`.
- Many entries are `#, c-format`, so `%s`, `%d`, `%u`, `%zd`, `%lld` placeholder integrity is critical.
- Source anchors (`#: src/nmcli/...`, `src/nmtui/...`) map each string to originating C files and line regions.
- Translator comments include stability constraints for parse-sensitive output (notably around “successfully added” scripting expectations).
- Contains command grammars and option contracts for `nmcli connection/device/general/networking/radio/monitor` flows.

**Dependencies**
- Runtime i18n stack (`gettext`-style PO/MO consumption) in NetworkManager tools.
- Tied to behavior/UX of modules referenced in this chunk: `nmcli` (`connections.c`, `devices.c`, `general.c`, `nmcli.c`, `settings.c`, `utils.c`) and `nmtui` UI pages/widgets.

**Integration role**
- Acts as the locale layer between stable command semantics and end-user Serbian output.
- Impacts both human guidance (help text/menu prompts) and diagnostics/operators’ troubleshooting paths.
- Cross-cuts many feature areas: connection lifecycle, device operations, Wi‑Fi/hotspot, LLDP, checkpoint rollback, VPN import/export, radio/network state.

**Risks observed in this chunk**
- Multiple apparent translation-quality defects/inconsistencies (mismatched semantics, legacy/incorrect usage text, garbled substitutions, inconsistent terminology).
- Potential placeholder/plural handling risk if any `%` token ordering/count diverges from `msgid`.
- Parse-sensitive CLI output may break scripts or operator expectations if translated text drifts from intended conventions.
- Mixed transliteration/term choices (e.g., interface/device wording) can reduce operational clarity.

**Study notes**
- Prioritize validation of all `c-format` and plural entries with `msgfmt --check` and plural-rule review.
- Audit high-impact commands first: `nmcli connection *`, `nmcli device wifi *`, `nmcli general *`, interactive editor menus.
- Compare suspicious entries against neighboring locales or upstream templates to identify regressions vs. intentional updates.
- Treat strings referenced by translator warnings/comments as compatibility-sensitive.
