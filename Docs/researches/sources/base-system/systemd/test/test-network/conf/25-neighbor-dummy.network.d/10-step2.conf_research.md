# Research: sources/base-system/systemd/test/test-network/conf/25-neighbor-dummy.network.d/10-step2.conf

Source group: `group-009154-8c8ca1034077`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/test-network/conf/25-neighbor-dummy.network.d/10-step1.conf`

- **Purpose**
  - First-stage neighbor configuration for a `systemd-networkd` test case on a dummy interface.
  - Mixes valid and intentionally invalid `[Neighbor]` entries to exercise parser/validation behavior.

- **Important symbols / configuration**
  - Repeated `[Neighbor]` sections define static neighbor entries.
  - Valid-looking pairs:
    - `Address=192.168.10.1` + `LinkLayerAddress=00:00:5e:00:02:65` (IPv4 -> MAC)
    - `Address=2004:da8:1:0::1` + `LinkLayerAddress=00:00:5e:00:02:66` (IPv6 -> MAC)
  - Negative-test entries:
    - IPv6 address with non-MAC link-layer string (`LinkLayerAddress=192.168.0.1`) and comment noting bad length/type.
    - Entry missing `LinkLayerAddress=`.
    - Entry missing `Address=`.

- **Dependencies**
  - `systemd-networkd` neighbor-section parsing/validation.
  - Kernel neighbor table programming (ARP/NDP) for accepted entries.
  - Parent `.network` test config and harness logic (not shown here).

- **Integration role**
  - Establishes baseline + malformed inputs for stepwise test progression.
  - Likely used to confirm valid entries are applied while invalid entries are rejected/logged.

- **Risks**
  - Test brittleness if validation error messages/strictness changes across systemd versions.
  - Ambiguity of “unmatching link layer address length” depends on address-family parsing rules.

- **Study notes**
  - Good file to map expected “accept vs reject” behavior per neighbor block.
  - Compare runtime state/logs after this step to confirm partial application semantics.

---

### `sources/base-system/systemd/test/test-network/conf/25-neighbor-dummy.network.d/10-step2.conf`

- **Purpose**
  - Second-stage config with only valid neighbor entries, changing link-layer addresses from step1.

- **Important symbols / configuration**
  - `192.168.10.1 -> 00:00:5e:00:03:65`
  - `2004:da8:1:0::1 -> 00:00:5e:00:03:66`
  - MAC suffix changes (`02:*` -> `03:*`) indicate update/replacement scenario.

- **Dependencies**
  - Same parser + kernel neighbor programming path as step1.
  - Reload/reconfigure mechanism in test harness to transition from step1.

- **Integration role**
  - Exercises update behavior for existing neighbor records after initial provisioning and invalid-entry filtering.

- **Risks**
  - If prior invalid entries polluted state unexpectedly, update assertions may become noisy.
  - Kernel neighbor caching/timing could affect deterministic verification if harness timing is weak.

- **Study notes**
  - Key comparison target: ensure old MACs from step1 are replaced with new ones for same addresses.
  - Verify no residual malformed entries appear in runtime state.

---

### `sources/base-system/systemd/test/test-network/conf/25-neighbor-dummy.network.d/10-step3.conf`

- **Purpose**
  - Third-stage minimal config that keeps only one neighbor entry.

- **Important symbols / configuration**
  - Single `[Neighbor]`:
    - `192.168.10.1 -> 00:00:5e:00:03:66`
  - This MAC value matches the IPv6 neighbor MAC from step2, signaling another update/change test case.

- **Dependencies**
  - Reconfigure path handling deletions (entries removed from config) and modifications.
  - Neighbor lifecycle behavior in `systemd-networkd` and kernel table cleanup.

- **Integration role**
  - Likely validates that removed neighbor entries are withdrawn and surviving entry is updated to new link-layer value.

- **Risks**
  - Potential confusion if assertions do not distinguish “updated existing IPv4 neighbor” vs “stale IPv6 neighbor still present”.
  - Cleanup timing may cause transient leftovers during verification.

- **Study notes**
  - Check for both positive state (one expected neighbor) and negative state (previous IPv6 neighbor gone).
  - This step is useful for understanding idempotency and pruning behavior in neighbor management.

