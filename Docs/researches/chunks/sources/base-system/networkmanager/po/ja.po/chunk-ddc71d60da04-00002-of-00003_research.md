### `sources/base-system/networkmanager/po/ja.po` (chunk `00002/00003`)
**Purpose**
- Japanese localization catalog for NetworkManager components, mostly:
  - `src/libnmc-setting/settings-docs.h.in` property descriptions
  - `nm-online`, `nmcli`, and `nmtui` UI/help/error strings

**Important symbols / configuration surfaced in this chunk**
- Gettext structures: `msgid`, `msgstr`, source refs (`#:`), `#, fuzzy`, `c-format`, plural blocks (`msgid_plural`, `msgstr[0]`).
- Large concentration of setting-doc text for:
  - 802.1X/EAP cert/key handling (`phase2-*`, `private-key*`, PKCS#12/PKCS#11, CA validation)
  - IP/DHCP/DNS behavior (`dhcp-client-id`, IAID/DUID, DNS priority/search/options, route-table/policy routing)
  - Device/link types (bridge, bond, team, VLAN, VXLAN, WireGuard, Wi‑Fi security, SR-IOV, tunnel modes)
- CLI help/UX strings for `nmcli connection/agent` subcommands and state/error output.

**Dependencies**
- Upstream English strings in referenced C/header sources (`settings-docs.h.in`, `nmcli/*.c`, `nm-online.c`, etc.).
- GNU gettext tooling and PO merge/update workflow (`msgmerge`-style fuzzy marking).
- Runtime consumers: `nmcli`, `nmtui`, `nm-online`, libnmc docs/help text.

**Integration role**
- This file is the JA language layer for operational UX and admin-facing semantics.
- It directly affects how users interpret security/networking behavior and command usage in CLI/TUI.

**Risks in this chunk**
- Multiple untranslated entries (`msgstr ""`) remain in critical settings docs/help text.
- Many `#, fuzzy` entries indicate stale/uncertain translations after source-string changes.
- Security-sensitive wording risk: mistranslation can weaken operator decisions (e.g., CA validation/MITM warnings, default-route/WireGuard behavior).
- Evidence of semantic drift in some entries (example patterns in this chunk):
  - default-value wording mismatches (e.g., `preserve` vs translated `permanent` in some MAC-clone descriptions),
  - small but impactful literal typos in technical values (e.g., malformed `0.0.0.0/0` rendering in one WireGuard sentence),
  - fuzzy entry with clearly mismatched prior translation context (`Error writting connection` block).

**Study notes**
- Treat this as a **partial view**: chunk starts/ends mid-entry, so full consistency/plural completeness must be verified in adjacent chunks.
- Highest-value follow-up review targets:
  1. all `#, fuzzy` entries in this range,
  2. all empty `msgstr`,
  3. security/default-behavior strings (TLS/CA, DHCP IDs, DNS priority/split DNS, WireGuard routing, Wi‑Fi key mgmt).
