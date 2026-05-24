# Research: sources/base-system/networkmanager/po/oc.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/oc.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/oc.po/chunk-999f16659e78-00001-of-00002_research.md` |
| 2 | 262144-436377 | `Docs/researches/chunks/sources/base-system/networkmanager/po/oc.po/chunk-999f16659e78-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-999f16659e78-00001-of-00002`

## CHUNK Notes — `sources/base-system/networkmanager/po/oc.po` (bytes 0–262144)

### Purpose
- Occitan (`oc`) gettext catalog for NetworkManager UI/CLI/runtime messages.
- Localizes user-facing strings from many components: daemon (`src/core/*`), libnm/libnmc, nmcli/nmtui, crypto/VPN handling, policykit action prompts, and generated setting docs.

### Important Symbols / Configuration
- PO header metadata defines catalog behavior:
  - `Language: oc`, `Content-Type: UTF-8`, `Plural-Forms: nplurals=2; plural=n > 1;`
  - `POT-Creation-Date: 2022-08-15`, `PO-Revision-Date: 2021-05-18`
- Translation units use:
  - `msgid` / `msgstr` pairs
  - `msgctxt` for disambiguation (for example connection/device naming contexts)
  - `#, fuzzy` markers indicating uncertain/outdated translations
- Source references (`#:`) map each string to precise NetworkManager source files and lines.

### Dependencies
- GNU gettext tooling and PO compile pipeline (`msgfmt`/locale install path).
- Upstream string templates (`*.pot`) generated from NetworkManager C sources and docs.
- Runtime consumers: NetworkManager daemon, nmcli, nmtui, policykit prompts, VPN/plugin messaging.

### Integration Role
- This file is part of i18n packaging for base system networking.
- At build/install time, compiled MO artifacts are loaded by locale; incorrect entries directly affect CLI prompts, errors, and policy messages shown to Occitan users.

### Risks
- Many untranslated (`msgstr ""`) and `fuzzy` entries in this chunk can cause mixed-language UX (English fallback + partial Occitan).
- Header revision date predates template creation date, suggesting potential drift from newer msgids.
- Some security-/operation-critical strings (auth failures, cert/key parsing, policy permissions) may be ambiguous if stale/incomplete.

### Study Notes
- This chunk is only the first half of the PO file; it cuts off mid-entry near `settings-docs.h.in:300`, so completion assessment is partial.
- High-value follow-up checks:
  - Count untranslated/fuzzy entries and prioritize policy/auth/network-failure strings.
  - Run PO validation (`msgfmt --check`) and format checks.
  - Compare against latest POT to identify obsolete/missing entries before translation refresh.

### Chunk 2: `chunk-999f16659e78-00002-of-00002`

## `sources/base-system/networkmanager/po/oc.po` (chunk `00002/00002`)

### Purpose
- GNU gettext PO catalog for Occitan (`oc`) translations used by NetworkManager components.
- This chunk is mostly UI/help/error text for `nmcli`, `nmtui`, `nm-online`, and generated setting documentation strings.

### Important symbols/configuration in this chunk
- PO entry structure: source refs (`#:`), original text (`msgid`), translation (`msgstr`), flags like `#, fuzzy`.
- Strong concentration of setting-doc strings from `src/libnmc-setting/settings-docs.h.in`:
  - Team/teamd, VLAN, VPN, VXLAN, WireGuard, Wi-Fi/Wi-Fi security, hostname policy, OVS external IDs, veth peer.
- Extensive command help/usage and runtime messages from:
  - `src/nmcli/*.c`
  - `src/nmtui/*.c`
  - `src/nm-online/nm-online.c`
- Obsolete historical entries are present (`#~ msgid ...`), indicating catalog drift over versions.

### Dependencies
- Gettext toolchain (`xgettext/msgmerge/msgfmt`) and runtime locale loading.
- Upstream source strings in NetworkManager C sources and generated docs (`settings-docs.h.in`).
- Formatting semantics from C `printf`-style placeholders (`%s`, `%d`, `%u`, `%lld`, etc.).

### Integration role
- Provides localized CLI/TUI text for end users in Occitan.
- Covers both operational output (errors/status) and built-in help/manual-like guidance.
- Tied directly to source line references, so string changes in code trigger translation updates.

### Risks observed
- Many `msgstr ""` entries remain untranslated in this chunk, so users will see fallback English.
- Multiple `fuzzy` entries may be semantically stale and need review before release quality localization.
- Placeholder safety risk: translated strings must preserve format specifiers exactly.
- Terminology consistency risk across networking/security concepts (WPA/WEP/WireGuard/VXLAN/etc.).
- Since this is a partial chunk, global catalog metadata (plural rules, headers) is not visible here.

### Study notes
- Prioritize untranslated/fuzzy entries in high-frequency paths: `nmcli connection/device/general` errors and usage text.
- Validate placeholder integrity with `msgfmt --check-format`.
- Review long setting-description strings for technical correctness against current NetworkManager docs/manpages.
- Treat `#~` obsolete blocks as reference only; they should not be considered active runtime translations.
