# Research: sources/base-system/networkmanager/src/nmcli/gen-metadata-nm-settings-nmcli.xml.in

Source group: `group-004149-bf551e413566`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/nmcli/gen-metadata-nm-settings-nmcli.xml.in`

**Purpose**
- XML template that defines nmcli-facing metadata for NetworkManager settings and properties.
- Acts as a declarative catalog of connection setting schemas (name, aliases, formats, valid values, flags, special values, and user-facing descriptions).

**Important symbols/configuration**
- Root element: `nm-setting-docs`.
- Core schema elements:
  - `<setting name="...">` with optional `alias`.
  - `<property name="...">` with attributes like `alias`, `nmcli-description`, `format`, `values`, `special-values`.
- Encodes many setting families: link layers (`802-11-wireless`, `802-3-ethernet`), security/auth (`802-11-wireless-security`, `802-1x`), IP (`ipv4`, `ipv6`), tunnels/virtual devices (`vlan`, `vxlan`, `wireguard`, `ip-tunnel`, `macvlan`, `ipvlan`, `geneve`), orchestration (`bridge`, `bond`, `team`, `ovs-*`), device-specific blocks (`gsm`, `cdma`, `wpan`, `infiniband`, `sriov`, `ethtool`, etc.).
- Heavily uses enum/flag type tags in `format`/`values` (for example `NMSetting...`, `NMTernary`, `NM...Flags`) and carries compatibility markers (`deprecated`, aliases like `master`→`controller`, `autoconnect-slaves`→`autoconnect-ports`).

**Dependencies and external coupling**
- Strong semantic coupling to NetworkManager core setting types and D-Bus property model (descriptions reference D-Bus names and behavior).
- Text references behavior from external components: DHCP backends, `wpa_supplicant`, `systemd-resolved`, kernel sysctls/procfs, Open vSwitch, teamd, ethtool, ModemManager, etc.
- Build/runtime dependency implied by `.xml.in` template naming and `gen-metadata-*` path: likely consumed by a metadata/doc/help generation step for nmcli.

**Integration role**
- Central source-of-truth for nmcli property help/metadata consistency across many connection types.
- Bridges low-level NM property semantics to CLI UX: readable descriptions, accepted literals, ranges, and special sentinel values (`default`, `auto`, `ignore`, `unset`, etc.).
- Also preserves backward compatibility in CLI surface via aliases and deprecated properties.

**Risks**
- Schema drift risk: metadata may diverge from actual NM runtime validation/defaults if not updated in lockstep.
- Backward-compat complexity: coexistence of deprecated and replacement keys can cause ambiguity in tooling/tests.
- Security footguns exposed by permissive/insecure options if misunderstood (for example weak cert matching, disabling checks, plaintext-like secret handling flags).
- Maintainability risk from file size and breadth; small edits can unintentionally affect many user-visible docs.

**Study notes**
- Read this file as a taxonomy, not implementation logic: it defines contract/UX metadata.
- For auditing changes, focus on:
  - New/changed `values` and `special-values` (behavioral impact).
  - Alias/deprecation lines (compatibility impact).
  - Security-sensitive descriptions in `802-1x`, wireless security, VPN, DNS, routing.
- For deeper verification, pair each changed property with its corresponding NM setting implementation and validation path in core code.

