# Research: sources/base-system/networkmanager/po/pa.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/pa.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/pa.po/chunk-4bd798bebab2-00001-of-00002_research.md` |
| 2 | 262144-510853 | `Docs/researches/chunks/sources/base-system/networkmanager/po/pa.po/chunk-4bd798bebab2-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4bd798bebab2-00001-of-00002`

## `sources/base-system/networkmanager/po/pa.po` (CHUNK `chunk-4bd798bebab2-00001-of-00002`)

### Purpose
Punjabi (`pa`) gettext catalog for NetworkManager.  
It localizes user-facing strings across daemon logs, `nmcli`/`nmtui`, policy prompts, validation errors, VPN/crypto errors, and connection-setting documentation.

### Important symbols / configuration
- PO header metadata:
  - `Language: pa`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2019-04-19` (older than POT; likely stale)
- Standard gettext fields used heavily:
  - `msgid` / `msgstr`
  - `msgctxt` (context disambiguation, e.g., `"connection id fallback"`)
  - `#, c-format` (format-placeholder-sensitive strings)
  - `#, fuzzy` (needs translator review)
- Source references (`#:`) map each string to C sources and generated docs (e.g., `src/libnm-core-impl/...`, `src/libnmc-setting/settings-docs.h.in`).

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and PO-format validation.
- NetworkManager build/install i18n pipeline that compiles PO to MO and loads translations at runtime.
- Tight coupling to upstream source-string stability: changed `msgid` values require merge/update.

### Integration role
- Provides Punjabi UI/CLI text for:
  - PolicyKit authorization prompts.
  - Device/connection type names.
  - Connection validation and parse errors.
  - Security/auth prompts (802.1x, VPN, WireGuard, MACsec).
  - Long inline help/docs used by `nmcli` setting descriptions.
- Directly affects operator usability/debuggability for Punjabi-speaking users.

### Risks observed in this chunk
- Many `#, fuzzy` markers and several empty `msgstr` entries indicate incomplete/outdated translation coverage.
- Old revision date vs newer POT suggests drift from upstream strings/features (e.g., WireGuard/OVS/MPTCP-era messages).
- `c-format` entries are high risk for runtime formatting issues if placeholders diverge.
- Large number of nuanced validation/error strings increases chance of mistranslation that can mislead troubleshooting.
- Long generated-doc strings are difficult to keep synchronized and linguistically consistent.

### Study notes
- Prioritize QA on:
  - `c-format` messages (`%s`, `%d`, `%u`, positional forms).
  - Security/networking correctness terms (WPA/WEP/EAP, routing, VLAN/VRF/VXLAN, crypto).
  - Fuzzy/empty entries with operational impact (policy, activation failures, secrets prompts).
- Run automated checks: `msgfmt --check` and placeholder consistency checks.
- Compare against latest POT and regenerate merges before manual review to reduce stale/fuzzy backlog.

### Chunk 2: `chunk-4bd798bebab2-00002-of-00002`

### `sources/base-system/networkmanager/po/pa.po` (chunk 2/2)

- **Purpose**
  - Punjabi (`pa`) gettext catalog for NetworkManager user-facing text.
  - This chunk mostly covers:
    - `libnmc-setting` property documentation strings (`settings-docs.h.in` references).
    - `nmcli` CLI help/usage, runtime errors, prompts, and status messages.
    - `nmtui` TUI labels, dialogs, and workflow text.

- **Important symbols / configuration patterns**
  - Standard PO primitives: `msgid`, `msgstr`, source refs `#:`, `msgctxt`, `msgid_plural`.
  - Many entries are untranslated (`msgstr ""`) in this chunk, so runtime likely falls back to source English.
  - `#, fuzzy` markers indicate potentially stale/uncertain translations needing review.
  - Format placeholders (`%s`, `%d`, `%u`, `%lld`, `%zd`) and newline/spacing in usage blocks are critical for correctness.
  - Large settings-doc blocks document many NM properties (DNS, routing, DHCP, WireGuard, Wi-Fi security, tunnels, SR-IOV, OVS, team/bond/bridge, etc.).

- **Dependencies**
  - Consumed by gettext/libintl at runtime.
  - String sources come from many C modules (`src/nmcli/*.c`, `src/nmtui/*.c`, `src/libnmc-setting/settings-docs.h.in`).
  - Behavior depends on locale selection and plural-form handling in the PO header (not visible in this chunk).

- **Integration role**
  - Central localization layer for operator UX in both CLI (`nmcli`) and TUI (`nmtui`).
  - Also localizes detailed property descriptions shown in editors/help flows, affecting admin comprehension and safe configuration.

- **Risks**
  - Placeholder mismatch can cause broken output or runtime formatting issues.
  - `fuzzy`/empty translations may produce mixed-language UX and misunderstandings.
  - Highly technical/security-sensitive text (routing, DHCP, VPN/Wi-Fi auth) can be mistranslated and lead to misconfiguration.
  - Long help/usage text is prone to drift when command syntax changes upstream.
  - Existing source typos reflected in strings (e.g., “writting”, “exernal-ids”) complicate translation consistency.

- **Study notes**
  - Prioritize QA on:
    - All `%`-formatted messages.
    - `msgid_plural` pairs.
    - `nmcli connection/device/general` usage blocks.
    - Security and networking-setting descriptions with operational impact.
  - For this file, cross-check fuzzy entries against current `POT` and verify terminology consistency for VPN/Wi-Fi/routing terms.
