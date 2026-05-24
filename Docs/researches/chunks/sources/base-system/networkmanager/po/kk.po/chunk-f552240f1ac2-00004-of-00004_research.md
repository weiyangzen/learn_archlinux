## CHUNK Notes: `sources/base-system/networkmanager/po/kk.po` (bytes `786432-800856`)

**Purpose**
- This chunk is a Kazakh gettext catalog segment for NetworkManager’s TUI (`nmtui`), mapping English UI/CLI strings (`msgid`) to Kazakh (`msgstr`).
- It mainly covers connection editing/activation flows and protocol-specific settings text.

**Important symbols/configuration**
- `msgid` / `msgstr`: source string to localized string mapping.
- `msgctxt`: disambiguation context (seen for Wi‑Fi labels and WEP key index).
- `#, c-format`: marks format-string entries that include placeholders like `%s`; translation must preserve format semantics.
- Source references (`#: src/nmtui/...`) show where each string is used in code.

**What this chunk covers functionally**
- IP settings UI text: IPv4/IPv6 route/DNS ignore flags, “require IPv4/IPv6”.
- Device/security pages: MACsec (`CAK`, `CKN`, validation/encryption), PPP auth/encryption/compression, TEAM/TEAM PORT JSON config, VLAN/VETH.
- Wi‑Fi modes and security options: Client/AP/Ad-Hoc, WPA/WPA2/WPA3, OWE, WEP variants, auth modes, BSSID/channel.
- WireGuard fields: private/public key, allowed IPs, endpoint, preshared key, keepalive, peer routes.
- Core nmtui actions and errors: activate/deactivate, rescan Wi‑Fi, create/delete connection, hostname set, radio hardware/software toggles, argument/daemon contact errors.

**Dependencies and integration role**
- Depends on GNU gettext/i18n pipeline and runtime locale loading.
- Integrates directly with `src/nmtui/*` UI pages and command handlers via string lookup.
- Acts as a non-code but user-facing correctness layer for networking workflows.

**Risks**
- Placeholder safety risk in `c-format` messages (`%s`) if altered or reordered incorrectly.
- Terminology consistency risk across security/networking terms (e.g., “authentication”, “activation”, “endpoint”, “metric”).
- UX risk if translations become stale relative to new/changed upstream options (e.g., protocol/security modes).

**Study notes**
- For QA, prioritize checks on `c-format` entries, context-sensitive strings (`msgctxt`), and security-critical option labels.
- Cross-compare these entries with other locale files to detect drift in newly added nmtui features.

