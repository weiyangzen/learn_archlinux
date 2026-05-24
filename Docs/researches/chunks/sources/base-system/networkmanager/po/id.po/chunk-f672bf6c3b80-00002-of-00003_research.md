## `sources/base-system/networkmanager/po/id.po` (chunk 2/3)

**Purpose**
- Indonesian (`id`) gettext catalog for NetworkManager user-facing text.
- This chunk is mostly:
  - Property documentation strings from `src/libnmc-setting/settings-docs.h.in` (used by nmcli/nmtui docs/help).
  - CLI/runtime messages from `nm-online`, `nmcli`, and device/connection editors.

**Important symbols / configuration**
- Core PO mechanics: `msgid` (source EN), `msgstr` (Indonesian translation), `#, fuzzy` markers, and source refs (`#:`).
- Many strict-format strings appear and must stay format-safe:
  - printf tokens: `%s`, `%d`, `%u`, `%1$s`, `%3$u`
  - escapes/newlines: `\n`
  - literal command tokens/options: `--help`, `id|uuid|path`, etc.
- High-density setting identifiers and enums are documented verbatim in strings:
  - `NM_SETTING_*`, `NM_DHCP_*`, `NM_IP_TUNNEL_*`, `NM_WEP_*`, `NM_TERNARY_*`, etc.
- Behavioral docs include defaults/fallback logic (global config fallback, plugin-dependent behavior, D-Bus/keyfile differences), so wording accuracy matters.

**Dependencies**
- Upstream C headers/sources that define the English strings:
  - `settings-docs.h.in`, `nmcli/*.c`, `nm-online.c`, `libnmt-newt/*`.
- Gettext toolchain (`xgettext/msgmerge/msgfmt`) to compile PO → MO.
- Runtime consumers: `nmcli`, `nmtui`, `nm-online`, and NetworkManager settings documentation output.

**Integration role**
- Localizes both:
  - Operational UX (errors, prompts, usage/help, activation/deactivation messages).
  - Deep configuration guidance (IP/DHCP/DNS/Wi-Fi/WireGuard/VLAN/OVS/SR-IOV/etc property semantics).
- Acts as a translation layer between NetworkManager’s evolving API semantics and Indonesian CLI users.

**Risks spotted in this chunk**
- Multiple untranslated entries (`msgstr ""`) remain.
- Many `fuzzy` entries indicate potentially stale translations after source changes.
- Long, technical strings with recent feature additions (e.g., DHCP ID modes, IPv6 addr-gen modes, WireGuard auto-default-route) are prone to semantic drift.
- Placeholder/format risk: any mismatch in `%` tokens can break output or runtime formatting.
- Terminology/typo inconsistencies are visible (spelling, mixed phrasing, occasional awkward mistranslations), which can mislead CLI usage.
- Some help text appears partially outdated vs newer command set (e.g., newer subcommands/options introduced nearby).

**Study notes**
- Prioritize review of `fuzzy` + empty `msgstr` entries first.
- Validate with `msgfmt --check-format` and strict placeholder parity checks.
- Reconcile Indonesian wording for new network features against current `settings-docs.h.in` semantics (especially defaults/fallback behavior).
- Normalize terminology for consistency across `nmcli` help and setting docs (route/metric/default, “profile”, “device”, “interface”, etc.).
