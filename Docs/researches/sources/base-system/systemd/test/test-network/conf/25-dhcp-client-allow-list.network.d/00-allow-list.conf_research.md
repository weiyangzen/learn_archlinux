# Research: sources/base-system/systemd/test/test-network/conf/25-dhcp-client-allow-list.network.d/00-allow-list.conf

Source group: `group-009152-61b998d4b0f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/test-network/conf/25-dhcp-client-allow-list.network.d/00-allow-list.conf`

**Purpose**
- Test drop-in for DHCPv4 client filtering behavior with `AllowList=`.
- Explicitly exercises parsing of an IPv4 entry **without prefix length** (`192.168.6.1`).

**Important symbols / configuration**
- `[DHCPv4]` section scope.
- `AllowList=` (empty) first: resets/unsets prior allow-list values in merged config state.
- `AllowList=192.168.6.1`: adds a single host-style allow entry.

**Dependencies**
- Depends on systemd-networkd DHCPv4 config parser/merging semantics.
- Depends on drop-in processing for `.network.d/*.conf` files and key list-reset behavior via empty assignment.

**Integration role**
- Serves as a fixture in `test-network` for the `25-dhcp-client-allow-list` scenario.
- Likely combined with base `.network` and/or sibling drop-ins to validate effective allow/deny behavior.

**Risks**
- If parser semantics for bare IPv4 vs CIDR change, test intent may drift.
- Empty assignment behavior is subtle; ordering/regression in merge logic can silently alter effective policy.

**Study notes**
- Verify whether expected behavior treats `192.168.6.1` as a single-host match.
- Cross-check tests that assert final effective filter set after drop-in merge.

---

### `sources/base-system/systemd/test/test-network/conf/25-dhcp-client-allow-list.network.d/10-deny-list.conf`

**Purpose**
- Companion drop-in to force deny-list path by unsetting `AllowList=`.

**Important symbols / configuration**
- `[DHCPv4]`
- `AllowList=` (empty), with comment: “Unset `AllowList=` to make `DenyList=` be used.”

**Dependencies**
- Relies on systemd’s rule that deny-list handling applies when allow-list is not set.
- Relies on presence of `DenyList=` elsewhere (not in this snippet) and on drop-in precedence/merge order.

**Integration role**
- Acts as a test-state switch in the same `25-dhcp-client-allow-list` fixture set.
- Used to validate fallback/selection logic between allow-list and deny-list mechanisms.

**Risks**
- Behavioral coupling to external config: without an actual `DenyList=` source, this alone only clears allow-list.
- Lexical order interactions (`00-...` then `10-...`) can change outcomes if additional drop-ins are introduced.

**Study notes**
- Inspect corresponding base `.network` and test assertions to confirm where `DenyList=` is defined.
- Confirm precedence rule under test: allow-list configured vs allow-list unset.

