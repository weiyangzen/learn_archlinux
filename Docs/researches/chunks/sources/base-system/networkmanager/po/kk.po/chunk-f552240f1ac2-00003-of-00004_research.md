### `sources/base-system/networkmanager/po/kk.po` (chunk `f552240f1ac2-00003-of-00004`)

**Purpose**
- Kazakh (`kk`) localization catalog for NetworkManager user-facing text.
- This chunk focuses on:
  - `libnmc-setting` property documentation strings (network setting semantics shown in tools/UIs).
  - `nm-online`, `nmcli`, and `nmtui` help text, prompts, statuses, and errors.

**Important symbols/configuration in this chunk**
- Gettext structures: `msgid`/`msgstr`, `#, c-format`, source refs (`#:`), and plural handling (`msgid_plural`, `msgstr[0]`).
- Large block of setting-doc translations from `settings-docs.h.in`, including key properties for:
  - VLAN/VXLAN/GENEVE/WireGuard/VRF/VPN/tun/tap/Wi-Fi/WEP/WPA/WPS/802.1X/MAC cloning/offload tuning.
  - Many enum-like literal values that must stay exact: e.g. `"random"`, `"stable"`, `"default"`, `"yes|no"`, `"802.1Q"`, `"802.1ad"`.
- CLI contract text for `nmcli`:
  - Command grammar (`usage` blocks), argument names, option names, and interactive editor commands (`goto`, `set`, `save`, `verify`, etc.).
  - Runtime diagnostics and success/failure messages.
- `nmtui` labels for editor pages and networking concepts (`BOND`, `BRIDGE`, `IPv4 CONFIGURATION`, etc.).

**Dependencies**
- GNU gettext localization pipeline (PO -> MO at build/install time).
- NetworkManager components consuming these strings:
  - `libnmc-setting` docs/help surfaces.
  - `nm-online`, `nmcli`, `nmtui` runtime UI/CLI outputs.
- Tight coupling to upstream source message templates; source reference lines indicate origin but localization validity depends on exact msgid matching.

**Integration role**
- Provides Kazakh UX consistency across CLI/TUI and setting documentation.
- Directly affects operator workflows: command discoverability, troubleshooting clarity, and interpretation of security/network behavior.
- Critical for interactive flows where translated prompts guide destructive or state-changing actions.

**Risks**
- Placeholder correctness risk (`%s`, `%d`, `%u`, `%zd`, `%1$s`): any mismatch can break formatting/runtime output.
- Terminology drift risk in security/networking terms (WEP insecurity warnings, PMF/FILS behavior, MAC randomization semantics).
- Command-keyword translation risk: some comments explicitly require not translating command tokens; violating this can mislead users in interactive editors.
- Enum/literal value corruption risk (`"auto"`, `"inherit"`, `"ap"`, etc.) if translated when they should remain protocol/config literals.
- Chunk starts/ends mid-content, so cross-chunk consistency (style, term choices, plural forms) must be validated in full-file review.

**Study notes**
- Prioritize QA on `c-format` entries and long option-rich help blocks.
- Verify that protocol literals and property names remain exact while explanatory prose is localized.
- Cross-check repeated concepts across device types (MAC cloning, MTU, routing defaults) for consistent Kazakh wording.
- Full-file pass needed for plural/header metadata and any fuzzy/obsolete markers not visible in this chunk.
