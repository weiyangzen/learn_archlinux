# Research: sources/virtualization-containers/libvirt/tests/nssdata/virbr2.status

Source group: `group-029737-a2e044e29844`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/nssdata/virbr0.macs`

- **Purpose**: Test fixture mapping VM/domain names to one or more MAC addresses for bridge `virbr0`.
- **Important symbols/config**:
  - Top-level JSON array of objects with `domain` and `macs`.
  - Multi-NIC case: `fedora` has two MACs.
  - Single-NIC cases: `gentoo`, `debian`.
- **Dependencies**:
  - Consumed with corresponding `*.status` lease-like data to resolve name/IP relationships.
  - Requires JSON parser and logic that joins on MAC address.
- **Integration role**:
  - Provides the “domain ownership of MACs” side of NSS/libvirt lookup tests.
  - Enables tests for many-to-one domain↔MAC mapping behavior.
- **Risks / edge cases**:
  - Duplicate/overlapping MACs across files or domains would create ambiguous resolution.
  - Ordering sensitivity if test code assumes first match semantics.
- **Study notes**:
  - Compare against `virbr0.status`: not all `debian` MACs appear in active status entries, so tests likely cover missing/partial lease visibility.

---

### `sources/virtualization-containers/libvirt/tests/nssdata/virbr0.status`

- **Purpose**: Test fixture representing DHCP/lease status entries for `virbr0`.
- **Important symbols/config**:
  - Keys: `ip-address`, `mac-address`, optional `hostname`, optional `client-id`, `expiry-time`.
  - Includes both active-like and special entries:
    - Same MAC appears twice (`52:54:00:a4:6f:91`) with different IP/expiry.
    - Entry without `hostname` (`192.168.122.2`).
    - Entry with `expiry-time: 0` and `client-id`.
- **Dependencies**:
  - Cross-referenced with `virbr0.macs` to infer domain name/IP mappings.
  - Consumed by expiry filtering and hostname fallback logic in tests.
- **Integration role**:
  - Exercises lease parsing, deduplication/conflict handling, hostname presence/absence handling, and expiration behavior.
- **Risks / edge cases**:
  - Conflicting duplicate MAC->IP mappings can expose nondeterministic selection.
  - Interpretation of `expiry-time` boundary values (`0`, very large values) may vary by implementation/time source.
  - Missing `hostname` may force MAC-based lookup path.
- **Study notes**:
  - This file appears intentionally “messy” to validate robust parsing and selection rules, not just happy-path leases.

---

### `sources/virtualization-containers/libvirt/tests/nssdata/virbr1.macs`

- **Purpose**: Second bridge fixture (`virbr1`) for domain-to-MAC mappings, likely to validate per-network isolation.
- **Important symbols/config**:
  - Domains: `fedora` (2 MACs), `gentoo` (1), `suse` (1).
  - MAC set is distinct from `virbr0`.
- **Dependencies**:
  - Joined with `virbr1.status` on `mac-address`.
  - Used by tests that scope lookups by bridge/network.
- **Integration role**:
  - Ensures resolver logic can operate correctly across multiple bridge datasets, not just one global mapping.
- **Risks / edge cases**:
  - If code accidentally mixes bridge contexts, same hostnames across bridges could leak/collide.
- **Study notes**:
  - Presence of `suse` here (not in `virbr0.macs`) helps verify bridge-specific visibility.

---

### `sources/virtualization-containers/libvirt/tests/nssdata/virbr1.status`

- **Purpose**: Lease/status fixture for `virbr1`, including mixed protocol and expiration scenarios.
- **Important symbols/config**:
  - Includes IPv4 and IPv6 `ip-address` values (e.g., `2001:1234:dead:beef::2`).
  - One near-expired/invalid-like lease (`expiry-time: 1`).
  - Entry with `client-id` but no `hostname` (`52:54:00:aa:bb:cc`).
- **Dependencies**:
  - Correlates with `virbr1.macs` domains by MAC.
  - Validates IPv6 handling and expiration filtering in parser/lookup code.
- **Integration role**:
  - Broadens coverage beyond IPv4-only and fully populated lease records.
  - Tests behavior when hostname is absent but MAC/domain mapping exists.
- **Risks / edge cases**:
  - IPv6 parsing/path may diverge from IPv4 handling.
  - Very small expiry value may be treated differently depending on epoch/current-time logic.
- **Study notes**:
  - Good fixture for verifying canonicalization and consistent result ranking between IPv4/IPv6 candidates.

---

### `sources/virtualization-containers/libvirt/tests/nssdata/virbr2.status`

- **Purpose**: Empty status fixture for `virbr2`.
- **Important symbols/config**:
  - File content is empty (no JSON payload shown).
- **Dependencies**:
  - Tests parser/error-handling behavior for empty/missing lease data.
- **Integration role**:
  - Negative-path coverage: no leases available for this bridge.
- **Risks / edge cases**:
  - If parser expects valid JSON array, truly empty content may trigger parse errors rather than “no records”.
  - Behavior may differ from explicit `[]`.
- **Study notes**:
  - Distinguish “empty file” vs “empty JSON array” semantics when reviewing related tests.

