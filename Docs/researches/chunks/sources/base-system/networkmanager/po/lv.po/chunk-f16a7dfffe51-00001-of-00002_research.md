## `sources/base-system/networkmanager/po/lv.po` (Chunk 1/2)

- **Purpose**: Latvian (`lv`) gettext catalog for NetworkManager. It localizes CLI/UI/polkit text, validation errors, and settings documentation shown across `nmcli`, `nmtui`, core daemon messages, and plugin-related flows.
- **Important symbols/configuration**:
  - PO header fields: `Project-Id-Version`, `POT-Creation-Date: 2022-08-15`, `PO-Revision-Date: 2017-04-21`, `Language: lv`, `Plural-Forms: nplurals=3; ...`.
  - Translation units use `msgid`/`msgstr`; contextual keys via `msgctxt` (e.g., connection-id fallback); format-sensitive entries marked `c-format`.
  - Many entries are marked `#, fuzzy` or have empty `msgstr`, indicating stale or untranslated strings.
  - Source references (`#:`) map each string to C sources across NetworkManager subsystems (core, libnm, crypto, settings, nmcli/nmtui).
- **Dependencies**: Standard gettext localization pipeline (`.po` -> compiled catalog), and runtime locale loading by NetworkManager components. String correctness depends on upstream source string stability and placeholder consistency (`%s`, `%u`, etc.).
- **Integration role**: Central localization layer for Latvian output of policy prompts, connection/device type labels, network/security validation failures, and extensive user-facing setting docs (including VPN, WireGuard, 802.1x, VLAN/OVS/TC, DHCP/IP config).
- **Risks**:
  - High drift risk: PO revision is much older than POT date, with many fuzzy/empty translations likely causing English fallback or inaccurate Latvian text.
  - Safety/usability risk: mistranslated auth/security/error messages can mislead users during credential, certificate, or policy decisions.
  - Formatting risk: `c-format` entries must preserve placeholders/order; bad translations can trigger runtime formatting issues.
- **Study notes**:
  - This chunk is mostly message inventory and validation/error vocabulary, not behavior logic.
  - Useful focus areas for QA: fuzzy entries, untranslated critical prompts (auth/polkit/security), and all `c-format` lines.
  - Since this is chunk 1/2, completeness/coverage assessment should be finalized after reviewing chunk 2.
