### `sources/base-system/networkmanager/po/ca.po` (CHUNK `chunk-b2c4368c3b97-00002-of-00002`)

**Purpose**
- Catalan (`ca`) gettext catalog for NetworkManager user-facing text.
- This chunk covers:
  - Long property descriptions from `src/libnmc-setting/settings-docs.h.in` (used by settings docs/help).
  - CLI/TUI/runtime strings from `nm-online`, `nmcli`, and `nmtui` sources (usage text, prompts, state labels, warnings/errors).

**Important symbols/configuration surfaced**
- Gettext primitives: `msgid`, `msgstr`, `msgid_plural`, source refs (`#:`), and flags like `#, fuzzy`.
- High-impact property docs include:
  - DNS behavior (`dns-priority`, `dns-search`, split DNS, routing domains `~`, wildcard `~.`).
  - IPv4/IPv6 routing and defaults (`never-default`, route table/metric, policy routing).
  - Security/identity settings (802.1X fields, Wi‑Fi security modes, MAC randomization, WireGuard keys/options).
  - Device/tunnel/virtualization settings (OVS, VXLAN, VLAN, MACsec, SR-IOV, TUN/TAP, IP tunnels).
- CLI contract text:
  - `nmcli connection/device/general/...` usage grammars and option semantics.
  - Interactive editor commands (`goto`, `set`, `add`, `remove`, `verify`, `save`, `activate`).

**Dependencies**
- GNU gettext toolchain (`po` workflow, msgfmt/msgmerge behavior implied by fuzzy/obsolete entries).
- Tight coupling to exact upstream source strings and placeholders from:
  - `src/libnmc-setting/*`
  - `src/nmcli/*`
  - `src/nmtui/*`
  - `src/nm-online/*`

**Integration role**
- Provides Catalan localization for both documentation-like property descriptions and operational UX.
- Affects:
  - `nmcli --help`/interactive flows.
  - `nmtui` menus/forms.
  - Runtime diagnostics and error reporting text.

**Risks**
- Many entries are empty or `fuzzy`; users may see English fallback or stale/incorrect Catalan.
- Format-string safety risk (`%s`, `%d`, `%u`, `%zd`, escaped quotes/backslashes) if translation diverges from source specifiers.
- Terminology drift in security/networking terms can mislead configuration decisions (e.g., routing, MAC spoofing, Wi‑Fi auth).
- Very long technical paragraphs increase risk of truncation/semantic loss during updates.

**Study notes**
- Prioritize review of `fuzzy` and empty `msgstr` entries first.
- Validate placeholder parity automatically (`msgfmt --check-format`).
- Re-check critical command-help blocks and security/routing descriptions after upstream string changes.
- Treat this chunk as a partial tail section (starts mid-sentence), so cross-check adjacent chunk for complete context.
