# Research: sources/base-system/systemd/test/integration-tests/TEST-62-RESTRICT-IFACES/TEST-62-RESTRICT-IFACES.units/TEST-62-RESTRICT-IFACES-5.service

Source group: `group-009000-f0aed77995c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `TEST-62-RESTRICT-IFACES-1.service`
**Purpose**  
Baseline case: with `RestrictNetworkInterfaces=` (empty assignment), no interface restriction should apply, so all three `ping` checks are expected to succeed.

**Important symbols/configuration**  
- `Type=oneshot`: runs `ExecStart` lines sequentially; any nonzero exit fails the unit.  
- Three positive probes: `192.168.113.1`, `.5`, `.9`.  
- `RestrictNetworkInterfaces=`: explicit reset/empty value.

**Dependencies**  
- `bash`, `ping`, and prebuilt test networking in the VM.  
- Reachability assumptions for those three IPs.

**Integration role**  
- Control/reference behavior for the rest of the suite’s allow/deny semantics.

**Risks**  
- Tight timeout `-W 0.2` can introduce flaky failures under transient network load.

**Study notes**  
- Confirms “no effective filter” behavior from empty assignment.

---

## `TEST-62-RESTRICT-IFACES-2.service`
**Purpose**  
Allow-list scenario: only traffic via interfaces named in `RestrictNetworkInterfaces` should work.

**Important symbols/configuration**  
- `RestrictNetworkInterfaces=veth0` and `veth1` (merged across repeated lines).  
- Positive checks for `.1` and `.5`; negative check (`! ping`) for `.9`.

**Dependencies**  
- Same runtime deps as above, plus correct mapping of routes/IPs to interfaces in harness setup.

**Integration role**  
- Validates additive allow-list behavior with repeated directive use.

**Risks**  
- If topology/routing changes, expected pass/fail IPs may no longer reflect `veth0`/`veth1` access.

**Study notes**  
- Demonstrates “multiple assignments merge” behavior for same list type.

---

## `TEST-62-RESTRICT-IFACES-3.service`
**Purpose**  
Deny-list scenario: explicitly blocked interfaces should fail while others remain usable.

**Important symbols/configuration**  
- `RestrictNetworkInterfaces=~veth0` and `~veth1` (inverted/deny rules).  
- Negative checks for `.1` and `.5`; positive for `.9`.

**Dependencies**  
- Harness must provide at least one alternate usable interface/path (implied by `.9` success).

**Integration role**  
- Counterpart to file 2; proves inversion (`~`) semantics.

**Risks**  
- Interpretation depends on stable mapping of IPs to blocked vs non-blocked interfaces.

**Study notes**  
- Good practical check that deny mode still permits non-listed interfaces.

---

## `TEST-62-RESTRICT-IFACES-4.service`
**Purpose**  
Reset behavior test: an earlier non-empty allow-list is cleared by a later empty assignment.

**Important symbols/configuration**  
- First `RestrictNetworkInterfaces=veth0`, then `RestrictNetworkInterfaces=`.  
- All three pings are expected to succeed, proving reset took effect.

**Dependencies**  
- Parser/runtime honoring empty assignment reset logic.

**Integration role**  
- Regression guard for list-reset semantics across repeated entries.

**Risks**  
- Would silently mask parser regressions if network itself is overly permissive in unexpected ways.

**Study notes**  
- Mirrors documented “empty string resets set” behavior.

---

## `TEST-62-RESTRICT-IFACES-5.service`
**Purpose**  
Mixed allow+deny precedence test (“invert assignment”): verifies first rule decides default mode, later opposite-type entries modify membership.

**Important symbols/configuration**  
- Sequence:
  - `RestrictNetworkInterfaces=veth0`
  - `RestrictNetworkInterfaces=veth0 veth1`
  - `RestrictNetworkInterfaces=~veth0`
- Expected outcomes: `.5` succeeds, `.1` and `.9` fail.

**Dependencies**  
- Correct implementation of mixed-rule semantics in parser/BPF install path.

**Integration role**  
- High-value semantic test for nontrivial merge/remove behavior with mixed types.

**Risks**  
- Hard to reason about without docs/source: failures can look like routing issues instead of rule-set math.

**Study notes**  
- Matches documented model: first encountered type sets default action; opposite-type lines remove entries from current set under that default.

---

## `TEST-62-RESTRICT-IFACES-6.service`
**Purpose**  
Alternative interface name handling test (long altname strings).

**Important symbols/configuration**  
- Uses:
  - `veth0-altname-with-more-than-15-chars`
  - `veth1-altname-with-more-than-15-chars`
- `.1` and `.5` expected success, `.9` expected failure (allow-list effect via altnames).

**Dependencies**  
- Kernel/systemd support for interface alternative names and their resolution in restriction logic.

**Integration role**  
- Guards compatibility for `ifname_valid_full(..., IFNAME_VALID_ALTERNATIVE)`-style acceptance and runtime matching of alt names.

**Risks**  
- Sensitive to whether altnames are actually configured in the test VM; missing setup causes false negatives.

**Study notes**  
- Important edge-case coverage beyond classic short ifname matching.

