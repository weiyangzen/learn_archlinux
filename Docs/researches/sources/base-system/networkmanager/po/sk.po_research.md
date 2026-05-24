# Research: sources/base-system/networkmanager/po/sk.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/sk.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/sk.po/chunk-f8dab0b35470-00001-of-00002_research.md` |
| 2 | 262144-409249 | `Docs/researches/chunks/sources/base-system/networkmanager/po/sk.po/chunk-f8dab0b35470-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f8dab0b35470-00001-of-00002`

### `sources/base-system/networkmanager/po/sk.po` (Chunk `f8dab0b35470-00001-of-00002`)

**Purpose**
- Slovak (`sk`) gettext catalog for NetworkManager.
- Maps English UI/CLI/system messages (`msgid`) to Slovak translations (`msgstr`) across daemon, `nmcli`, `nmtui`, libnm, crypto, VPN, and policy text.

**Important symbols/configuration**
- PO header defines locale behavior and metadata:
  - `Language: sk`
  - `Plural-Forms: nplurals=3; plural= (n==1) ? 1 : (n>=2 && n<=4) ? 2 : 0;`
  - `PO-Revision-Date: 2025-09-26`
  - `POT-Creation-Date: 2022-08-15`
- Uses standard gettext constructs:
  - `msgid` / `msgstr`
  - `msgctxt` for disambiguation (e.g., connection-id fallback)
  - flags like `#, c-format` and `#, fuzzy`
- Source references (`#:`) point to many NM modules, so this file is cross-cutting, not feature-local.

**Dependencies**
- gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and runtime locale loading.
- Tight coupling to upstream source strings from many files (`src/core/*`, `src/libnm-*`, `src/nmcli/*`, `src/nmtui/*`).
- Build/install pipeline must include compiled `.mo` output from this `.po`.

**Integration role**
- Provides Slovak text for:
  - PolicyKit actions/descriptions.
  - Connection/device type labels (Ethernet, Wi-Fi, VLAN, WireGuard, OVS, etc.).
  - Validation and error messages (IP config, keyfile parsing, certificates, VPN/plugin loading).
  - Interactive prompts in `nmcli`/`nmtui` (username/password/PIN/keys).
  - Large embedded setting/property documentation strings for CLI help.

**Risks observed in this chunk**
- Many untranslated entries (`msgstr ""`) remain, causing English fallback.
- Multiple `fuzzy` entries indicate potentially outdated/incorrect translations.
- Format-sensitive strings (`c-format`, `%s/%d/%u`) must match placeholders exactly; mismatch risks runtime formatting errors.
- Very long documentation strings increase merge-conflict and drift risk when upstream POT changes.
- Chunk ends mid-entry (partial file view), so completeness/syntax cannot be fully verified from this chunk alone.

**Study notes**
- Priority QA targets:
  - Untranslated and `fuzzy` messages in critical paths (errors, auth prompts, policy prompts).
  - `c-format` placeholder correctness.
- Suggested checks after full file view:
  - `msgfmt --check --check-format sk.po`
  - Review diff vs latest POT for obsolete/new strings.
- For research continuity: inspect chunk `00002-of-00002` for remaining entries and file closure integrity.

### Chunk 2: `chunk-f8dab0b35470-00002-of-00002`

### CHUNK: `sources/base-system/networkmanager/po/sk.po` (`chunk-f8dab0b35470-00002-of-00002`)

**Purpose**
- Slovak gettext catalog for NetworkManager user-facing text.
- This chunk is a late-file slice containing:
  - Property documentation strings from `src/libnmc-setting/settings-docs.h.in` (VPN, VXLAN, WireGuard, Wi-Fi, Ethernet, WPAN, hostname behavior, OVS, veth).
  - CLI/TUI/runtime strings for `nm-online`, `nmcli`, and `nmtui` (usage help, prompts, status, errors, warnings).

**Important Symbols / Configuration Surface**
- High-volume setting/property vocabulary in msgids: `cloned-mac-address`, `assigned-mac-address`, `wireguard.*`, `ipv4.*`, `ipv6.*`, `vpn.timeout`, `NM_TERNARY_*`, `NM_SETTING_*` constants.
- Command grammar/help text for:
  - `nmcli connection ...`
  - `nmcli device ...`
  - `nmcli general/networking/radio/monitor ...`
- Translation-state markers:
  - Many `msgstr ""` entries (untranslated).
  - Multiple `#, fuzzy` entries (needs review/confirmation).
  - Obsoleted strings at end (`#~ ...`).

**Dependencies**
- Gettext PO workflow (`msgid`/`msgstr`, fuzzy/obsolete semantics).
- NetworkManager source extraction references (`#:` lines) across modules:
  - `libnmc-setting`, `nm-online`, `nmcli/*`, `nmtui/*`.
- Runtime consumers: terminal output, help text rendering, editor prompts.

**Integration Role**
- Provides Slovak localization coverage across:
  - Low-level setting descriptions shown in docs/introspection contexts.
  - Operational UX for CLI/TUI flows (connect, edit, delete, monitor, errors).
- Acts as the language layer between upstream source strings and Slovak end users; missing entries fall back to English.

**Risks**
- Untranslated/fuzzy entries can produce mixed-language UX and inconsistent guidance.
- Large, option-dense usage strings are high risk for drift when source command syntax changes.
- Security/networking terminology (WPA/WEP/PMF/FILS/WireGuard/routing policy) is semantically sensitive; mistranslation can mislead configuration.
- This chunk starts mid-entry (`"rty."`), so local context for the first shown string is incomplete.

**Study Notes**
- Prioritize verification of long `nmcli` usage blocks and setting descriptions (highest impact for operator correctness).
- Audit fuzzy entries first, then fill empty `msgstr`.
- Keep exact tokens/keywords/flags untranslated where command syntax requires literal matching.
- Cross-check terminology consistency for connection states, activation errors, and security modes across `nmcli` and `nmtui`.
