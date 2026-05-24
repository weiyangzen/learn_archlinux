# Research: sources/base-system/systemd/test/test-network/conf/25-activation-policy.network.d/required-yes.conf

Source group: `group-009149-cf17ae4befde`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/test-network/conf/25-activation-policy.network.d/always-down.conf`
- **Purpose:** Test drop-in variant that forces a link to remain administratively down.
- **Key config/symbols:** `[Link]` + `ActivationPolicy=always-down`.
- **Dependencies:** Parsed by `systemd-networkd` test fixtures; behavior depends on activation-policy handling in networkd.
- **Integration role:** One permutation in activation-policy matrix for `test-network` coverage.
- **Risks:** If policy semantics change, expected state transitions may silently diverge from test assumptions.
- **Study notes:** Compare against `down` to verify whether “always” introduces stricter persistence across external state changes.

### `sources/base-system/systemd/test/test-network/conf/25-activation-policy.network.d/always-up.conf`
- **Purpose:** Exercise configuration path that keeps link forced up.
- **Key config/symbols:** `[Link]` + `ActivationPolicy=always-up`.
- **Dependencies:** networkd link-state engine and parser.
- **Integration role:** Positive/upside counterpart to `always-down` in policy permutation tests.
- **Risks:** External carrier/admin toggles may interact with “always” semantics and cause brittle expectations.
- **Study notes:** Contrast with `up` to confirm whether “always” implies re-asserting UP after disturbances.

### `sources/base-system/systemd/test/test-network/conf/25-activation-policy.network.d/bound.conf`
- **Purpose:** Validate activation policy when link behavior is carrier-bound.
- **Key config/symbols:**  
  - `[Link] ActivationPolicy=bound`  
  - `[Network] BindCarrier=dummy98`
- **Dependencies:** Requires presence/creation of interface `dummy98` in test environment; depends on bind-carrier logic.
- **Integration role:** Covers policy path where link activation follows another interface’s carrier state.
- **Risks:** Fragile if `dummy98` is missing/renamed or if test setup timing causes carrier race conditions.
- **Study notes:** This is the only file here coupling `[Link]` policy with `[Network]` dependency wiring.

### `sources/base-system/systemd/test/test-network/conf/25-activation-policy.network.d/down.conf`
- **Purpose:** Baseline “set down” activation policy case.
- **Key config/symbols:** `[Link]` + `ActivationPolicy=down`.
- **Dependencies:** networkd parser and link administration code.
- **Integration role:** Non-“always” down state variant in same scenario family.
- **Risks:** Ambiguity versus `always-down` can lead to mistaken assertions if test logic does not distinguish persistence semantics.
- **Study notes:** Useful reference case for one-shot/down policy behavior.

### `sources/base-system/systemd/test/test-network/conf/25-activation-policy.network.d/manual.conf`
- **Purpose:** Test manual activation mode (networkd should not auto-drive link state aggressively).
- **Key config/symbols:** `[Link]` + `ActivationPolicy=manual`.
- **Dependencies:** networkd’s policy dispatcher and default-link-state logic.
- **Integration role:** Represents operator-controlled mode in policy matrix.
- **Risks:** Environment-side tools/scripts may alter link state and mask intended “manual” behavior.
- **Study notes:** Pair with test assertions checking absence of automatic up/down transitions.

### `sources/base-system/systemd/test/test-network/conf/25-activation-policy.network.d/required-no.conf`
- **Purpose:** Verify online-wait requirement can be disabled for the link.
- **Key config/symbols:** `[Link]` + `RequiredForOnline=no`.
- **Dependencies:** `systemd-networkd-wait-online` interpretation of link metadata.
- **Integration role:** Overrides online gating independently of activation policy, likely for wait-online behavior tests.
- **Risks:** Misread as activation-state control (it is readiness gating, not direct link up/down policy).
- **Study notes:** Complementary toggle to `required-yes.conf`; useful for online dependency matrix.

### `sources/base-system/systemd/test/test-network/conf/25-activation-policy.network.d/required-yes.conf`
- **Purpose:** Enforce that the link is counted as required for online readiness.
- **Key config/symbols:** `[Link]` + `RequiredForOnline=yes`.
- **Dependencies:** wait-online/networkd readiness evaluation pipeline.
- **Integration role:** Explicit “required” counterpart to `required-no` in readiness gating tests.
- **Risks:** Can prolong/fail online waits if link never satisfies readiness in test setup.
- **Study notes:** Important for distinguishing activation policy tests from online dependency behavior.

### `sources/base-system/systemd/test/test-network/conf/25-activation-policy.network.d/up.conf`
- **Purpose:** Baseline activation policy requesting link up.
- **Key config/symbols:** `[Link]` + `ActivationPolicy=up`.
- **Dependencies:** networkd link management and parser.
- **Integration role:** Non-“always” up variant in activation-policy permutations.
- **Risks:** Carrier/device constraints may prevent actual UP, causing false-negative interpretations if tests expect unconditional success.
- **Study notes:** Compare against `always-up` to isolate persistence/reassertion differences.

