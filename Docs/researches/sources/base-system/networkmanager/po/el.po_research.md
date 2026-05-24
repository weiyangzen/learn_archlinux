# Research: sources/base-system/networkmanager/po/el.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/el.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/el.po/chunk-b6e7a089d11c-00001-of-00002_research.md` |
| 2 | 262144-517881 | `Docs/researches/chunks/sources/base-system/networkmanager/po/el.po/chunk-b6e7a089d11c-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-b6e7a089d11c-00001-of-00002`

### `sources/base-system/networkmanager/po/el.po` (Chunk `00001/00002`)

- **Purpose**
  - Greek (`Language: el`) gettext catalog for NetworkManager UI/CLI/runtime messages.
  - Localizes user-facing strings from many components: daemon, `nmcli`, `nmtui`, core validators, VPN/plugin loading, crypto errors, policykit actions, and setting docs/help text.

- **Important symbols/configuration**
  - PO header metadata:
    - `POT-Creation-Date: 2022-08-15`
    - `PO-Revision-Date: 2017-05-29`
    - `Plural-Forms: nplurals=2; plural=(n != 1);`
    - `X-Generator: Zanata 3.9.6`
  - Uses gettext constructs:
    - `msgid` / `msgstr`
    - `msgctxt` (e.g., `"connection id fallback"`, `"long device name"`)
    - `#, c-format` for format-string placeholders
    - `#, fuzzy` marks uncertain/stale translations.
  - Contains many untranslated entries (`msgstr ""`) and fuzzy carryovers, especially for newer features (WireGuard, OVS, MACsec, policy entries, modern validation messages).

- **Dependencies**
  - Runtime i18n stack: gettext/libintl loading `.mo` compiled from this `.po`.
  - Source string producers span modules under `src/core`, `src/libnm-*`, `src/libnmc-*`, `src/nmcli`, `src/nmtui`, plus `data/org.freedesktop.NetworkManager.policy.in.in`.
  - Tight coupling to exact `msgid` text from upstream POT templates.

- **Integration role**
  - Provides Greek localization for:
    - permission/policy prompts,
    - connection type names and state reasons,
    - validation and parser diagnostics (IP routes, MACs, tunnel settings, secrets),
    - interactive prompts in `nmcli`/`nmtui`,
    - long property documentation excerpts (`settings-docs.h.in`).
  - Acts as a cross-cutting UX layer across nearly all NetworkManager surfaces.

- **Risks observed in this chunk**
  - **Version drift risk:** translation revision is much older than POT date; likely incomplete coverage for newer NetworkManager features.
  - **Placeholder correctness risk:** fuzzy/legacy translations around `c-format` strings can cause mistranslation or placeholder mismatch risk if edited incorrectly.
  - **Terminology inconsistency risk:** mixed old/new wording across device types and errors may reduce clarity for Greek users.
  - **Partial-view caution:** this is chunk 1 of 2; final completeness/quality judgments require chunk 2.

- **Study notes**
  - Prioritize audit of:
    - all `#, fuzzy` entries,
    - empty `msgstr`,
    - `c-format`/`msgctxt` entries.
  - Validate placeholder parity (`%s`, `%u`, `%d`, positional formats) before any merge.
  - Use `msgfmt --check` and PO QA tooling to catch format/plural/context issues.
  - Given broad string coverage here, this file is high-impact for Greek UX correctness.

### Chunk 2: `chunk-b6e7a089d11c-00002-of-00002`

## `sources/base-system/networkmanager/po/el.po` (chunk `b6e7a089d11c-00002-of-00002`)

**Purpose**
- Greek (`el`) gettext catalog for NetworkManager user-facing text.
- This chunk is mostly `nm-settings` property documentation strings plus `nmcli`/`nmtui` CLI and TUI messages, help text, prompts, and errors.

**Important symbols/configuration**
- `msgid` / `msgstr`: source string vs Greek translation.
- `#, fuzzy`: translation is uncertain/outdated and needs review.
- Many entries have empty `msgstr ""`: untranslated, so runtime will fall back to source language.
- References (`#: src/...`) map each string to source files like `src/libnmc-setting/settings-docs.h.in`, `src/nmcli/*.c`, `src/nmtui/*.c`.
- Includes plural machinery (`msgid_plural`, `msgstr[0]`, `msgstr[1]`) and contextual strings (`msgctxt`).

**What this chunk reveals about NetworkManager features**
- Very broad setting surface documented via translatable descriptions: DNS priority/split DNS behavior, IPv4/IPv6 methods, policy routing, tunnels, MACsec, MACVLAN, OVS, SR-IOV, TC, team/bond/bridge, VLAN, VPN, WireGuard, Wi-Fi security modes (WEP/WPA/WPA3/OWE/PMF/FILS), WPAN, LLDP, checkpointing.
- Extensive `nmcli` command UX coverage: `connection`, `device`, `general`, `radio`, `agent`, interactive editor commands, and validation/error paths.

**Dependencies**
- Depends on GNU gettext localization pipeline (`.po` -> compiled `.mo`).
- Coupled to upstream source string stability in `nmcli`, `nmtui`, and `libnmc-setting` docs.
- Runtime dependency is locale selection (`LANG/LC_MESSAGES`) and message lookup domain used by NetworkManager binaries.

**Integration role**
- Localization layer only: does not change networking behavior, but strongly affects operator UX, supportability, and comprehension in Greek environments.
- Ships with package to provide localized CLI/TUI/help output and setting descriptions.

**Risks**
- `fuzzy` and empty translations can produce mixed-language output and ambiguous guidance.
- Long, technical docs (DNS routing, policy routing, security modes) are prone to semantic drift when upstream wording changes.
- Help/error wording consistency matters for user troubleshooting; mistranslation can cause wrong operational actions.
- Some command outputs are intended for humans, but scripts that accidentally parse localized output may break.

**Study notes**
- Treat this file as a “feature map” of NetworkManager capabilities visible to users.
- For behavior truth, verify against referenced C sources and man pages; PO text is descriptive, not authoritative logic.
- Prioritize review of `fuzzy`/empty entries for high-impact flows: connection activation, Wi-Fi security, routing/DNS, and failure diagnostics.
