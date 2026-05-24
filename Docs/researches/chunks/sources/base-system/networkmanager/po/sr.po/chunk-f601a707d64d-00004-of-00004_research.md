## `sources/base-system/networkmanager/po/sr.po` (chunk `f601a707d64d-00004-of-00004`)

- **Purpose**: Serbian (`sr`) gettext catalog for NetworkManager, specifically UI strings used by `nmtui` modules in this chunk (IPv4/IPv6, Wi‑Fi, PPP, WireGuard, MACsec, connection activation/editing, hostname/radio controls, and CLI usage/errors).

- **Important symbols/configuration**:
  - `msgid` / `msgstr` pairs localize user-facing text.
  - Source references (`#: src/nmtui/...`) map each string to exact C source locations.
  - `msgctxt` disambiguates identical English terms in different contexts (for example Wi‑Fi mode/security, WEP key index, seconds unit).
  - `#, c-format` marks format-string entries requiring placeholder fidelity (for example `%s` in activation/deletion/contact errors).
  - Translator notes/comments appear for edge cases (for example dynamic-WEP “FIXME” unsupported text).

- **Dependencies**:
  - GNU gettext tooling and `.po` compilation flow (into runtime message catalogs).
  - NetworkManager `nmtui` code paths listed in references; runtime selection depends on locale settings and installed language packs.
  - Correct interpolation behavior from C `printf`-style formatting.

- **Integration role**:
  - Provides localized terminal UX for configuration and operational flows:
    - Connection lifecycle (`Activate`, `Deactivate`, create/delete/edit).
    - Network feature setup (Wi‑Fi security variants, PPP compression/encryption, WireGuard peer fields, MACsec validation, VLAN/team/veth).
    - Device/radio/scan status and error reporting.
  - Helps align low-level network features with user-comprehensible prompts in Serbian environments.

- **Risks observed in this chunk**:
  - Placeholder integrity risk in `c-format` entries if `%s` is altered/removed.
  - Terminology consistency risk across security/protocol terms (WEP/WPA/MPPE/OWE/EAP) affecting operator clarity.
  - Potential string-quality anomalies visible in chunk (for example WEP key index `4` translation format differs from `1/2/3`; some protocol wording may read awkwardly), which can reduce UX quality.
  - Unsupported-feature text (“No support for dynamic-wep yet...”) is user-visible and may require periodic review as feature support changes.

- **Study notes**:
  - Focus review on high-impact operational/error strings and all `c-format` lines first.
  - Cross-check context-tagged entries (`msgctxt`) for consistency with adjacent options.
  - Compare security/authentication vocabulary against other locales or upstream terminology guidelines to avoid mistranslation drift.

