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
