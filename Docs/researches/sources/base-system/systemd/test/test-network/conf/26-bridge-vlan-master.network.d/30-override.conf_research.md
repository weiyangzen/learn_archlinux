# Research: sources/base-system/systemd/test/test-network/conf/26-bridge-vlan-master.network.d/30-override.conf

Source group: `group-009159-74deb327ea5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [10-override.conf](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/test/test-network/conf/26-bridge-vlan-master.network.d/10-override.conf)
- **Purpose:** Test drop-in override behavior for `[BridgeVLAN]` with explicit resets first, then multi-range redefinition of `PVID`, `VLAN`, and `EgressUntagged`.
- **Important symbols/config:**
  - `PVID=`, `VLAN=`, `EgressUntagged=` empty assignments likely clear earlier accumulated values.
  - `PVID=2020` sets bridge port default VLAN ID.
  - `VLAN=2018-2023` and `VLAN=2200-2210` define allowed/tagged VLAN ranges.
  - `EgressUntagged=2022-2025` and `EgressUntagged=2203-2208` define untagged egress ranges.
- **Dependencies:** systemd-networkd `.network` parser semantics for repeated keys, range parsing, and reset/clear behavior in drop-ins.
- **Integration role:** Part of `test-network` fixture `26-bridge-vlan-master`; likely validates merge order and final effective bridge VLAN config after override layering.
- **Risks:** Overlap/ordering edge cases (`VLAN` vs `EgressUntagged` ranges) can expose parser or normalization bugs; incorrect clear semantics would leak prior config.
- **Study notes:** Compare against sibling overrides (`20`, `30`) to understand intended precedence and how “clear then repopulate” differs from “disable”.

### [20-override.conf](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/test/test-network/conf/26-bridge-vlan-master.network.d/20-override.conf)
- **Purpose:** Simpler override variant of `[BridgeVLAN]` reset + single-range redefinition, likely a control case against the more complex `10-override.conf`.
- **Important symbols/config:**
  - Clears `PVID`, `VLAN`, `EgressUntagged` first.
  - Reapplies `PVID=2020`, `VLAN=2018-2023`, `EgressUntagged=2022-2025`.
  - Omits second VLAN/egress ranges present in `10-override.conf`.
- **Dependencies:** Same networkd key merge/reset behavior; filename ordering in `.d` directory if multiple drop-ins are combined.
- **Integration role:** Provides a narrower expected-result scenario for test assertions around override minimalism and deterministic parsing.
- **Risks:** If test expectations assume additive behavior instead of full clear+set, this file can reveal mismatch in parser/test logic.
- **Study notes:** Useful baseline to isolate whether failures come from multi-range handling or from reset semantics themselves.

### [30-override.conf](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/test/test-network/conf/26-bridge-vlan-master.network.d/30-override.conf)
- **Purpose:** Override case that explicitly disables/neutralizes bridge VLAN defaults after clearing list-like fields.
- **Important symbols/config:**
  - `PVID=no` is a semantic toggle (not numeric VID), likely meaning “no PVID/default VLAN”.
  - `VLAN=` and `EgressUntagged=` empty assignments clear configured VLAN memberships/untagged egress.
- **Dependencies:** Parser support for boolean-like `PVID` special value (`no`) and empty-list clearing behavior.
- **Integration role:** Negative/disable test case in the same fixture set; likely checks that prior VLAN state is fully removed in final effective config.
- **Risks:** Ambiguity between `PVID=` (empty) vs `PVID=no` semantics can cause subtle regressions; implementation may treat them differently across versions.
- **Study notes:** Key file for understanding “clear value” vs “explicit disable” behavior in systemd-networkd bridge VLAN configuration.

