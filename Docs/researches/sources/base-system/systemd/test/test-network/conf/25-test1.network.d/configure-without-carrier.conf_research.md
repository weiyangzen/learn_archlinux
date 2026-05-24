# Research: sources/base-system/systemd/test/test-network/conf/25-test1.network.d/configure-without-carrier.conf

Source group: `group-009157-76f08bca63e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `25-test1.network.d/configure-without-carrier.conf`

**Purpose**
- Test drop-in that forces network configuration to proceed even when link carrier is absent.

**Important symbols / configuration**
- `[Network]`
- `ConfigureWithoutCarrier=true`: instructs `systemd-networkd` to apply config without waiting for physical link/carrier.

**Dependencies**
- Parsed by `systemd-networkd` as a drop-in for `25-test1.network`.
- Effective behavior depends on base `25-test1.network` content and any other drop-ins in the same `.d/` directory.

**Integration role**
- Supports test scenarios where virtual/test interfaces may not report carrier but still need address/routes setup.
- Likely paired with carrier-loss behavior knobs to validate state transitions under no-link conditions.

**Risks / edge cases**
- Can mask real link readiness problems in non-test contexts.
- May race with services expecting actual connectivity rather than just configured interface state.

**Study notes**
- Verify merge precedence with other drop-ins by lexical filename order.
- Check interaction with DHCP/static config in the parent `.network` file to see what “configured” means in this test.

---

### `25-test1.network.d/ignore-carrier-loss-no.conf`

**Purpose**
- Explicitly disables ignoring carrier loss, so link-loss events should be handled normally.

**Important symbols / configuration**
- `[Network]`
- `IgnoreCarrierLoss=false`: networkd should react to carrier drop instead of suppressing loss handling.

**Dependencies**
- Consumed by `systemd-networkd` within the same `25-test1.network` drop-in chain.
- Final behavior depends on whether another drop-in overrides this key later in lexical order.

**Integration role**
- Establishes strict/explicit baseline for carrier-loss semantics in tests.
- Useful contrast case against configs that set `IgnoreCarrierLoss=true`.

**Risks / edge cases**
- In flappy/virtual links, can cause frequent reconfiguration and test instability.
- May produce timing-sensitive failures if tests assume interface remains configured after transient link drops.

**Study notes**
- Compare with sibling test configs that toggle `IgnoreCarrierLoss` to map expected state machine differences.
- Confirm whether test assertions target administrative state, operational state, or address retention across carrier loss.

