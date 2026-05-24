# Research: sources/base-system/networkmanager/po/gu.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/gu.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/gu.po/chunk-bba57b5e710d-00001-of-00002_research.md` |
| 2 | 262144-523660 | `Docs/researches/chunks/sources/base-system/networkmanager/po/gu.po/chunk-bba57b5e710d-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-bba57b5e710d-00001-of-00002`

## `sources/base-system/networkmanager/po/gu.po` (chunk 1/2)

- **Purpose**
  - Gujarati (`Language: gu`) gettext catalog for NetworkManager UI/CLI/polkit/runtime messages.
  - Maps English `msgid` strings from core daemon, `libnm*`, `nmcli`, `nmtui`, crypto, VPN/plugin loading, and settings docs to Gujarati `msgstr`.

- **Important symbols/configuration**
  - Standard PO header metadata: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Plural-Forms: nplurals=2; plural=(n!=1);`.
  - Many entries carry `#, fuzzy` and many newer strings are untranslated (`msgstr ""`), indicating partial/stale localization.
  - `#, c-format` and `msgctxt` entries are present; placeholder fidelity matters (examples include `%s`, `%u`, `%ld`, `%c`).
  - Source references (`#:`) point directly to originating files/lines across the codebase, useful for tracing behavior.

- **Dependencies**
  - GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and NetworkManager i18n build flow.
  - Runtime consumers: NetworkManager daemon logs/errors, polkit prompts, nmcli/nmtui prompts, VPN/plugin and crypto error paths.

- **Integration role**
  - User-facing localization layer for operational messages, validation errors, security/auth prompts, and settings help text.
  - Bridges low-level validation logic (in C sources) to Gujarati operator/admin UX across CLI and TUI.

- **Risks**
  - **Staleness risk:** Header revision is old relative to POT date; many new features (WireGuard, OVS, MACsec, MPTCP, etc.) appear untranslated/fuzzy.
  - **Consistency risk:** Fuzzy or outdated translations may fall back to English or convey incorrect meaning.
  - **Format-string risk:** Any incorrect placeholder translation in non-fuzzy entries can cause malformed output or runtime formatting issues.
  - **UX/security risk:** Ambiguous translation in auth/error prompts can mislead troubleshooting or credential handling.

- **Study notes**
  - Run strict checks (`msgfmt -c`) and placeholder audits for all `c-format` entries.
  - Quantify untranslated/fuzzy coverage before release gating.
  - Prioritize high-impact domains for translation refresh: authentication, VPN, certificate/crypto, device-state reasons.
  - This chunk ends mid-entry (partial file view); final assessment should include chunk 2 before concluding completeness.

### Chunk 2: `chunk-bba57b5e710d-00002-of-00002`

### `sources/base-system/networkmanager/po/gu.po` (chunk `00002/00002`)

**Purpose**  
Gujarati (`gu`) gettext catalog for NetworkManager, covering long-form setting/property docs plus runtime CLI/TUI strings (especially `nmcli`, `nm-online`, and `nmtui`).

**Important symbols/configuration observed**  
- Gettext units: `msgid` (source EN), `msgstr` (Gujarati translation), source refs via `#:`.  
- Translation state markers: `#, fuzzy` (needs review), plus many empty `msgstr ""` (untranslated).  
- Format-sensitive entries: `c-format`, `%s/%d/%u/%lld`, escaped newlines `\n`, and interactive prompts.  
- Pluralization forms present: `msgid_plural` with `msgstr[0]`/`msgstr[1]`.  
- Context/scoping markers present: `msgctxt`, and obsolete historical entries prefixed `#~`.

**Dependencies**  
- GNU gettext toolchain and PO compilation flow.  
- Upstream string extraction from NetworkManager sources (`src/libnmc-setting/settings-docs.h.in`, `src/nmcli/*.c`, `src/nmtui/*.c`, etc.).  
- Runtime consumers: `nmcli`, `nm-online`, `nmtui`, libnmc docs/help output.

**Integration role**  
This file localizes user-facing network configuration semantics and command UX. In this chunk, it includes critical docs for DHCP/DNS/routing/tunnels/VPN/Wi-Fi/WireGuard plus command usage and error text used directly in terminal workflows.

**Risks**  
- High untranslated surface area in this chunk (`msgstr ""`) means English fallback/incomplete Gujarati UX.  
- `fuzzy` entries may be semantically wrong for technical terms.  
- Placeholder or newline mishandling can break formatting or runtime output clarity.  
- Command/help strings include literals users must type; inaccurate translation can mislead command usage.  
- Security/network terms (WPA/WPA3, PMF, FILS, DUID/IAID, policy routing) are precision-sensitive.

**Study notes**  
- Large block maps to `NMSetting*` property documentation; this is effectively localized API/operator documentation embedded in CLI/UI.  
- Numerous “Since …” / “Deprecated …” notes indicate version-coupled text that should be audited with upstream updates.  
- This chunk shifts from property docs into operational UX text for `nmcli`/`nmtui`; review priority should focus on:  
`c-format` correctness, command syntax fidelity, and fuzzy/untranslated critical error/help paths.
