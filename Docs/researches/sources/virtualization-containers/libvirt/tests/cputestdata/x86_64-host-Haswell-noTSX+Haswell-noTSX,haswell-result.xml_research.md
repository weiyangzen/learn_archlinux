# Research: sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host-Haswell-noTSX+Haswell-noTSX,haswell-result.xml

Source group: `group-029701-32710339b5fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-w7-3465X.json`
- **Purpose:** Captured QEMU CPU model-expansion + model-definition output for an Intel Xeon w7-3465X test host.
- **Important symbols/config:** Massive `props` map (feature booleans/ints/strings), including VMX, AVX-512/AMX, mitigation flags (`mds-no`, `gds-no`, `rfds-no`), Hyper-V/KVM synthetic flags (`hv-*`, `kvm-*`), and `model-id`.
- **Dependencies/integration role:** Consumed by libvirt CPU test harness to validate CPUID decoding, feature naming aliases, and model compatibility lists (`definitions` array with `migration-safe`, `deprecated`, `unavailable-features`).
- **Risks/study notes:** High churn area; new QEMU/libvirt feature names or mitigation flags can invalidate golden data. Duplicate alias fields (`sse4.1`/`sse4_1`) are intentional normalization test material.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-w7-3465X.sig`
- **Purpose:** Compact CPU signature reference for the same Xeon sample.
- **Important symbols/config:** Raw signature `0806f6`, decoded family `6`, model `143`, stepping `6`.
- **Dependencies/integration role:** Used as quick identity check when mapping CPUID data to expected CPU model family.
- **Risks/study notes:** Small but critical; mismatch with XML/JSON snapshot breaks model matching tests.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-w7-3465X.xml`
- **Purpose:** Raw CPUID/MSR dump fixture for x86 decoding tests.
- **Important symbols/config:** Dense `<cpuid>` leaves (basic, extended, structured features) plus MSRs `0xcf` and `0x10a`; vendor/model string encodings included.
- **Dependencies/integration role:** Source-of-truth input for libvirt CPUID parser before conversion into feature policy/model decisions.
- **Risks/study notes:** Leaf/subleaf coverage must track parser expectations; wrong register constants silently skew many downstream feature inferences.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-baseline-Broadwell-IBRS+Cascadelake.xml`
- **Purpose:** Expected CPU baseline intersection between Broadwell-IBRS and Cascadelake.
- **Important symbols/config:** Result model pinned to `Broadwell-IBRS`; requires shared features like `f16c`, `rdrand`, `xsaveopt`, `pdpe1gb`.
- **Dependencies/integration role:** Validates baseline selection logic prefers compatible older model plus explicit required flags.
- **Risks/study notes:** If model policy changes (e.g., preferred named model), this expected output shifts.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-baseline-Cascadelake+Icelake.xml`
- **Purpose:** Baseline fixture for Cascadelake + Icelake host pair.
- **Important symbols/config:** Chooses `Cascadelake-Server`; requires mitigations/capability flags (`stibp`, `arch-capabilities`, `rdctl-no`, `ibrs-all`).
- **Dependencies/integration role:** Exercises intersection including security-era flags beyond classic ISA.
- **Risks/study notes:** Security feature semantics evolve fastest; this file is sensitive to naming/policy updates.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-baseline-Cascadelake+Skylake-IBRS.xml`
- **Purpose:** Baseline result for Cascadelake with Skylake-IBRS.
- **Important symbols/config:** Base model `Skylake-Server-IBRS`; retains `mpx`, `clflushopt`, `umip`, `pku`, `ssbd`, `xsaves`.
- **Dependencies/integration role:** Confirms baseline settles on older compatible IBRS profile with explicit extras.
- **Risks/study notes:** `mpx` and TSX-era differences are common regression points in CPU map updates.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-baseline-Cascadelake+Skylake.xml`
- **Purpose:** Non-IBRS Skylake/Cascadelake baseline fixture.
- **Important symbols/config:** Model `Skylake-Server`; minimal required extras (`hypervisor`, `ss`, `tsc_adjust`, `mpx`, `clflushopt`).
- **Dependencies/integration role:** Tests baseline behavior without additional mitigation profile.
- **Risks/study notes:** Distinguishing IBRS vs non-IBRS model families must remain deterministic.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-baseline-Cooperlake+Cascadelake.xml`
- **Purpose:** Rich baseline expectation for two close Intel server generations.
- **Important symbols/config:** Model `Cascadelake-Server`; very large required set, especially VMX capability matrix and mitigation flags (`mds-no`, `tsx-ctrl`, `pschange-mc-no`).
- **Dependencies/integration role:** Stress-tests deep feature intersection and VMX subfeature propagation.
- **Risks/study notes:** Most fragile baseline file here; any VMX subfeature naming/order/policy changes can break it.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-baseline-Cooperlake+Icelake.xml`
- **Purpose:** Baseline for Cooperlake + Icelake.
- **Important symbols/config:** Uses `Cascadelake-Server` with key mitigation/common flags similar to other server baselines.
- **Dependencies/integration role:** Verifies fallback to shared predecessor model when peers diverge.
- **Risks/study notes:** Easy to desync with neighboring baseline files if feature lists are edited manually.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-baseline-EPYC+Rome.xml`
- **Purpose:** AMD baseline between EPYC and EPYC-Rome class inputs.
- **Important symbols/config:** Model `EPYC`; requires `npt`, `nrip-save`, `cmp_legacy`; explicitly disables `svm` and `monitor`.
- **Dependencies/integration role:** Tests AMD-specific baseline behavior and disable-policy handling.
- **Risks/study notes:** `svm` disable in baseline is notable; ensure intended by test scenario, not inferred as global AMD policy.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-baseline-Haswell+Skylake.xml`
- **Purpose:** Baseline intersection for Haswell + Skylake.
- **Important symbols/config:** Model `Haswell`; requires common Intel feature set (`f16c`, `rdrand`, `xsaveopt`, `pdpe1gb`, etc.).
- **Dependencies/integration role:** Regression guard for older-client baseline selection.
- **Risks/study notes:** Minimal but repeated across related tests; drift can hide by copy/paste.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-baseline-Haswell-noTSX-IBRS+Broadwell.xml`
- **Purpose:** Baseline between Haswell-noTSX-IBRS and Broadwell.
- **Important symbols/config:** Chooses `Haswell-noTSX`; keeps standard shared required features.
- **Dependencies/integration role:** Validates TSX-disabled model compatibility path.
- **Risks/study notes:** Model name vs expected mitigation profile is subtle; easy assertion confusion.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-baseline-Haswell-noTSX-IBRS+Skylake-IBRS.xml`
- **Purpose:** Baseline for Haswell-noTSX-IBRS + Skylake-IBRS.
- **Important symbols/config:** Model `Haswell-noTSX-IBRS`; same compact required feature set.
- **Dependencies/integration role:** Checks IBRS-capable baseline retention under newer peer.
- **Risks/study notes:** Distinguish from non-IBRS neighbor test; only model label changes.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-baseline-Haswell-noTSX-IBRS+Skylake.xml`
- **Purpose:** Baseline for Haswell-noTSX-IBRS + non-IBRS Skylake.
- **Important symbols/config:** Falls to `Haswell-noTSX`; requires core shared features.
- **Dependencies/integration role:** Exercises downgrade from IBRS variant when peer lacks matching profile.
- **Risks/study notes:** Good case for verifying mitigation compatibility rules.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-baseline-Ryzen+Rome.xml`
- **Purpose:** AMD baseline between Ryzen-like and Rome-like inputs.
- **Important symbols/config:** Model `EPYC`; requires `npt`/`nrip-save`; disables `sha-ni` and `monitor`.
- **Dependencies/integration role:** Validates disable-policy output differences versus EPYC+Rome case.
- **Risks/study notes:** `sha-ni` disable is test-specific and easy to misinterpret as capability absence.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-baseline-Skylake-Client+Server.xml`
- **Purpose:** Baseline between Skylake client/server variants.
- **Important symbols/config:** Chooses `Skylake-Client`; requires `mpx`, `clflushopt`, `pdpe1gb` and common flags.
- **Dependencies/integration role:** Tests intra-generation cross-segment compatibility.
- **Risks/study notes:** Client/server model precedence policy is central here.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-exact-disable-extra.xml`
- **Purpose:** Exact-match policy test disabling a feature not native to Penryn.
- **Important symbols/config:** `match='exact'`, model `Penryn`, `3dnowext` `disable`.
- **Dependencies/integration role:** Ensures disable policy is accepted/normalized even for extra features.
- **Risks/study notes:** Edge-case around “disable nonexistent feature” semantics.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-exact-disable.xml`
- **Purpose:** Exact profile disabling `vmx`.
- **Important symbols/config:** Model `Penryn`, feature policy `disable` on virtualization extension.
- **Dependencies/integration role:** Validates subtractive feature policy in exact mode.
- **Risks/study notes:** Important for VMX masking behavior and migration safety expectations.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-exact-disable2.xml`
- **Purpose:** Exact profile with multiple disables on Nehalem.
- **Important symbols/config:** Disables `popcnt` and `sse4.2`.
- **Dependencies/integration role:** Checks multi-feature disable handling and ordering stability.
- **Risks/study notes:** Feature aliasing (`sse4.2` naming variants) can affect matching.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-exact-forbid-extra.xml`
- **Purpose:** Exact policy forbidding extra feature on Penryn.
- **Important symbols/config:** `3dnowext` with `forbid`.
- **Dependencies/integration role:** Exercises strict rejection semantics versus simple disable.
- **Risks/study notes:** `forbid` vs `disable` distinction is easy to regress.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-exact-forbid.xml`
- **Purpose:** Forbid VMX in exact Penryn profile.
- **Important symbols/config:** `vmx` policy `forbid`.
- **Dependencies/integration role:** Tests hard exclusion of a major feature in exact matching.
- **Risks/study notes:** If parser conflates forbid/disable, this case should catch it.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-exact-force-Haswell.xml`
- **Purpose:** Complex exact-mode policy mix on Haswell.
- **Important symbols/config:** Multiple `force` features (`pcid`, `rtm`, `invpcid`, etc.), `optional` features, and `disable` (`movbe`, `fma`).
- **Dependencies/integration role:** Stress-test of policy precedence and mixed actions in one CPU definition.
- **Risks/study notes:** Highest policy-conflict risk file among exact-mode inputs.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-exact-force.xml`
- **Purpose:** Minimal force-policy test.
- **Important symbols/config:** Force `3dnowext` on Penryn.
- **Dependencies/integration role:** Baseline verification that force adds otherwise-missing features.
- **Risks/study notes:** Non-native force behavior depends on downstream hypervisor support assumptions.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-exact-require-extra.xml`
- **Purpose:** Require-policy test for extra feature.
- **Important symbols/config:** Requires `3dnowext` on Penryn in exact mode.
- **Dependencies/integration role:** Ensures `require` can assert additional capabilities.
- **Risks/study notes:** Should fail where host cannot satisfy requirement; useful negative-path anchor.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-exact-require.xml`
- **Purpose:** Require a mainstream feature on Penryn.
- **Important symbols/config:** Requires `sse4.1`.
- **Dependencies/integration role:** Sanity case for positive `require` on expected model capability.
- **Risks/study notes:** Good reference when debugging stricter policy failures.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-exact.xml`
- **Purpose:** Smallest exact profile fixture.
- **Important symbols/config:** `match='exact'` with model only (`Penryn`).
- **Dependencies/integration role:** Baseline parser/control case for exact mode.
- **Risks/study notes:** Used as “no extra policy” comparator in many tests.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-guest-nofallback.xml`
- **Purpose:** Guest CPU definition with many policy types and `fallback='forbid'`.
- **Important symbols/config:** Topology set; optional/disable/force/forbid mixed; commented-out optional `sse4.1`.
- **Dependencies/integration role:** Exercises full guest policy merge path and strict fallback behavior.
- **Risks/study notes:** Broad policy surface; tiny parser changes can alter canonicalization.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-guest.xml`
- **Purpose:** Same guest policy matrix as above but default model fallback behavior.
- **Important symbols/config:** Model `Penryn` without explicit `fallback`.
- **Dependencies/integration role:** Pairwise comparison with `guest-nofallback` isolates fallback attribute impact.
- **Risks/study notes:** Easy to miss only-difference; good A/B regression fixture.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host+guest,model486-result.xml`
- **Purpose:** Expected merge result (host+guest) where selected model is downgraded to `486`.
- **Important symbols/config:** Large `require` list, forced features (`monitor`, `pbe`, `svm`, `3dnowext`), and disabled/forbid entries.
- **Dependencies/integration role:** Validates normalization and expansion behavior when combining aggressive guest policy with constrained model.
- **Risks/study notes:** Broad output makes ordering/stability important for deterministic tests.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host+guest,models-result.xml`
- **Purpose:** Similar merge-result fixture but with model `qemu64`.
- **Important symbols/config:** Balanced require/force/disable/forbid feature set.
- **Dependencies/integration role:** Checks model choice differences while preserving policy intent.
- **Risks/study notes:** Model-family-specific defaults can subtly change required list over time.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host+guest-result.xml`
- **Purpose:** Canonical expected result for host+guest merge based on Penryn.
- **Important symbols/config:** Topology preserved; require/disable/force/forbid policies retained.
- **Dependencies/integration role:** Primary “golden” output for host+guest composition logic.
- **Risks/study notes:** Duplicate of input-like structure, so accidental coupling between expected and source can hide bugs.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host+guest.xml`
- **Purpose:** Input CPU policy definition for host+guest merge scenario.
- **Important symbols/config:** Custom exact Penryn with topology and mixed feature policies.
- **Dependencies/integration role:** Feeds corresponding `*-result.xml` comparison tests.
- **Risks/study notes:** Changes here require synchronized expected result updates.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host+host+host-model,models-result.xml`
- **Purpose:** Expected result from combining multiple host/model constraints.
- **Important symbols/config:** Result model `core2duo`, vendor Intel, many required legacy-ish features.
- **Dependencies/integration role:** Validates repeated host-model merge and model fallback behavior.
- **Risks/study notes:** Legacy model outputs are sensitive to deprecation policy shifts.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host+host-model-nofallback.xml`
- **Purpose:** Host+host-model merge input with fallback forbidden.
- **Important symbols/config:** `model fallback='forbid'`, explicit topology and required feature set.
- **Dependencies/integration role:** Tests hard no-fallback constraints during host-model expansion.
- **Risks/study notes:** Failure mode expectations differ sharply from `fallback='allow'` sibling.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host+host-model.xml`
- **Purpose:** Same as above with fallback allowed.
- **Important symbols/config:** Identical required feature list, but `fallback='allow'`.
- **Dependencies/integration role:** Paired test to isolate fallback semantics.
- **Risks/study notes:** Critical to keep only intentional diffs vs nofallback variant.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host+host-passthrough-features.xml`
- **Purpose:** Host-passthrough input with explicit feature overrides.
- **Important symbols/config:** `mode='host-passthrough'`, disable `dca`, force `vmx`.
- **Dependencies/integration role:** Ensures passthrough mode still applies per-feature policy edits.
- **Risks/study notes:** Hypervisor backend may restrict which overrides are meaningful.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host+host-passthrough.xml`
- **Purpose:** Minimal host-passthrough input fixture.
- **Important symbols/config:** Only `mode='host-passthrough'`.
- **Dependencies/integration role:** Control case for passthrough parsing/serialization.
- **Risks/study notes:** Useful baseline when override variant fails.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host+min.xml`
- **Purpose:** Merge scenario between host and minimum-like target profile.
- **Important symbols/config:** Penryn exact custom with required legacy feature cluster.
- **Dependencies/integration role:** Tests minimal model merge retaining explicitly required extras.
- **Risks/study notes:** `match='exact'` with “min” naming can mislead; semantics come from XML, not filename.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host+penryn-force-result.xml`
- **Purpose:** Expected result when forcing features on Penryn merge.
- **Important symbols/config:** Force `popcnt` and `sse4.2`.
- **Dependencies/integration role:** Verifies forced feature propagation to resolved CPU output.
- **Risks/study notes:** Good canary for force-policy regression.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host+pentium3.xml`
- **Purpose:** Host+older-model scenario input using Penryn base and required feature list.
- **Important symbols/config:** Same required features as host/min style fixtures.
- **Dependencies/integration role:** Drives tests where host quality exceeds requested model baseline.
- **Risks/study notes:** Filename/model mismatch (mentions pentium3 but model Penryn) requires careful test harness mapping.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host+strict-force-extra-result.xml`
- **Purpose:** Expected output for strict-match merge with extra forced feature.
- **Important symbols/config:** `match='strict'`, Penryn required feature set plus `force 3dnow`.
- **Dependencies/integration role:** Tests strict-mode acceptance of additional forced capability.
- **Risks/study notes:** Strict-mode + force interaction is policy-sensitive.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host-Haswell-noTSX+Haswell,haswell-result.xml`
- **Purpose:** Expected result combining Haswell-noTSX host with Haswell target.
- **Important symbols/config:** Result model `Haswell`; disables `rtm` and `hle`; includes topology.
- **Dependencies/integration role:** Verifies TSX feature subtraction when one side lacks TSX.
- **Risks/study notes:** Ordering of `rtm`/`hle` disables differs in sibling file, so canonical sort behavior matters.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host-Haswell-noTSX+Haswell-noTSX,haswell-result.xml`
- **Purpose:** Similar TSX-compatibility result fixture.
- **Important symbols/config:** Result model still `Haswell`; disables `hle` and `rtm`.
- **Dependencies/integration role:** Ensures consistent output despite different input pairing names.
- **Risks/study notes:** Near-duplicate with swapped line order is brittle if serializer normalizes differently.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host-Haswell-noTSX+Haswell-noTSX-result.xml`
- **Purpose:** Expected merge where both sides align on noTSX profile.
- **Important symbols/config:** Model `Haswell-noTSX`; no explicit disable entries needed.
- **Dependencies/integration role:** Control case for previous TSX-disable outputs.
- **Risks/study notes:** Confirms model-level encoding can replace explicit feature disables.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host-Haswell-noTSX.xml`
- **Purpose:** Host CPU descriptor fixture.
- **Important symbols/config:** Arch `x86_64`, model `Haswell-noTSX`, Intel vendor, 1S/2C/2T topology.
- **Dependencies/integration role:** Input host snapshot for Haswell TSX compatibility tests.
- **Risks/study notes:** Uses short topology form (no dies/clusters), useful parser compatibility check.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host-SandyBridge.xml`
- **Purpose:** SandyBridge host descriptor fixture.
- **Important symbols/config:** Basic arch/model/vendor/topology only.
- **Dependencies/integration role:** Baseline host input for model matching and merge tests.
- **Risks/study notes:** Sparse host data intentionally tests inferred default feature behavior.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host-amd-fake.xml`
- **Purpose:** Contrived host descriptor with Intel-like model/features but AMD vendor tag.
- **Important symbols/config:** Model `Penryn`, vendor `AMD`, Intel-centric feature list.
- **Dependencies/integration role:** Negative/edge test for vendor-model consistency handling.
- **Risks/study notes:** Designed inconsistency; do not “correct” unless test intent changes.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host-amd.xml`
- **Purpose:** Realistic AMD host fixture.
- **Important symbols/config:** Model `Opteron_G3`, AMD vendor, AMD-specific features (`osvw`, `cr8legacy`, `mmxext`, `3dnow*`).
- **Dependencies/integration role:** Exercises AMD CPU map and feature aliasing (`fxsr_opt`, `cmp_legacy`).
- **Risks/study notes:** Mixed naming variants are intentional for normalization tests.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host-better+pentium3-result.xml`
- **Purpose:** Expected merge result where host capabilities exceed old requested model.
- **Important symbols/config:** Model resolves to `Nehalem` with required feature set.
- **Dependencies/integration role:** Tests libvirt’s “better model” selection logic.
- **Risks/study notes:** Model promotion heuristics can change across CPU map revisions.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host-better.xml`
- **Purpose:** “Better” host input snapshot backing previous result.
- **Important symbols/config:** Model `Nehalem`, Intel vendor, richer topology and feature list.
- **Dependencies/integration role:** Input used to validate upward-compatible model decisions.
- **Risks/study notes:** Acts as canonical richer host reference in this fixture set.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host-incomp-arch.xml`
- **Purpose:** Incompatible architecture negative test.
- **Important symbols/config:** `arch` set to `ia64` while file belongs to x86 suite.
- **Dependencies/integration role:** Verifies arch mismatch rejection paths.
- **Risks/study notes:** Important guard against silently accepting wrong-arch host capabilities.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host-invtsc+host-model.xml`
- **Purpose:** Expected merged host-model output when source host has `invtsc`.
- **Important symbols/config:** Resolved to `SandyBridge` custom exact with specific required flags (`osxsave`, `pcid`, `smx`, etc.).
- **Dependencies/integration role:** Checks whether non-migratable/special clock capability is handled via model resolution.
- **Risks/study notes:** `invtsc` often has migration implications; behavior is policy-sensitive.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host-invtsc.xml`
- **Purpose:** Host descriptor including `invtsc` and page size entries.
- **Important symbols/config:** SandyBridge + many features + `<pages>` for 4KiB and 2MiB.
- **Dependencies/integration role:** Input for tests covering CPU + memory page capability parsing.
- **Risks/study notes:** Mixed CPU/page capabilities widen parser surface and failure modes.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host-model-nofallback.xml`
- **Purpose:** Host-model mode fixture with explicit no-fallback.
- **Important symbols/config:** `<cpu mode='host-model'>`, empty `<model fallback='forbid'/>`, topology defined.
- **Dependencies/integration role:** Tests host-model expansion behavior with strict fallback constraint.
- **Risks/study notes:** Empty model element is intentional and can trip simplistic validators.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host-model.xml`
- **Purpose:** Minimal host-model fixture.
- **Important symbols/config:** Only `mode='host-model'`.
- **Dependencies/integration role:** Base case for host-model default expansion.
- **Risks/study notes:** Comparator for nofallback variant.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host-no-vendor.xml`
- **Purpose:** Host descriptor without vendor tag.
- **Important symbols/config:** Penryn + topology + feature list, but no `<vendor>`.
- **Dependencies/integration role:** Tests vendor inference/optionality in host parsing.
- **Risks/study notes:** Missing vendor can alter model matching branch selection.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host-passthrough-features.xml`
- **Purpose:** Host-passthrough with per-feature override (duplicate scenario in this group).
- **Important symbols/config:** Disable `dca`, force `vmx`.
- **Dependencies/integration role:** Confirms passthrough override support in non-merged context.
- **Risks/study notes:** Duplicate fixture names across contexts can cause confusion in test mapping.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host-passthrough.xml`
- **Purpose:** Minimal host-passthrough definition.
- **Important symbols/config:** Bare `<cpu mode='host-passthrough'/>`.
- **Dependencies/integration role:** Parser/control baseline for passthrough mode.
- **Risks/study notes:** Essential for isolating mode-default behavior.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host-worse+guest-result.xml`
- **Purpose:** Expected output merging weaker host with guest requirements.
- **Important symbols/config:** Disables `dca`/`xtpr` and other features, keeps forced guest directives.
- **Dependencies/integration role:** Validates degradation path when host cannot satisfy desired features.
- **Risks/study notes:** Contrast with `host+guest-result` captures host-quality impact clearly.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host-worse.xml`
- **Purpose:** Weak host input profile.
- **Important symbols/config:** Penryn with topology only; no explicit feature list.
- **Dependencies/integration role:** Drives tests expecting more disabled outcomes after merge.
- **Risks/study notes:** Sparse input relies on implicit model defaults; map updates may shift results.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-host.xml`
- **Purpose:** Primary Intel host fixture with explicit feature list.
- **Important symbols/config:** Penryn + Intel vendor + standard required legacy feature cluster.
- **Dependencies/integration role:** Common host baseline reused across many merge/exact/strict tests.
- **Risks/study notes:** Central fixture; edits have wide blast radius in expected outputs.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-min.xml`
- **Purpose:** Minimum-match policy fixture.
- **Important symbols/config:** `match='minimum'`, model `Penryn`.
- **Dependencies/integration role:** Tests minimum compatibility semantics vs exact/strict.
- **Risks/study notes:** Semantic contrast file; good for policy-mode regression triage.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-penryn-force.xml`
- **Purpose:** Exact Penryn with forced modern features.
- **Important symbols/config:** Force `popcnt` and `sse4.2`.
- **Dependencies/integration role:** Input counterpart to forced-feature expected result fixture.
- **Risks/study notes:** Highlights potential unrealistic guest CPU declarations.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-pentium3-amd.xml`
- **Purpose:** Legacy model with mismatched vendor.
- **Important symbols/config:** Model `pentium3`, vendor `AMD`, exact match.
- **Dependencies/integration role:** Vendor/model validation edge case.
- **Risks/study notes:** Intentional contradiction; protects against silent vendor coercion.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-pentium3.xml`
- **Purpose:** Simple minimum policy for legacy model.
- **Important symbols/config:** `match='minimum'`, model `pentium3`.
- **Dependencies/integration role:** Baseline for old CPU family compatibility path.
- **Risks/study notes:** Deprecation of legacy models can affect expected handling.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-strict-disable.xml`
- **Purpose:** Strict-match fixture mixing required and disabled features.
- **Important symbols/config:** Penryn strict with required core set, disables `monitor`, `ss`, `3dnow`.
- **Dependencies/integration role:** Tests strict-mode enforcement plus explicit exclusions.
- **Risks/study notes:** Strict mode is less forgiving; disable decisions here are high-signal for regressions.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-strict-force-extra.xml`
- **Purpose:** Strict profile requiring core Penryn set and forcing extra `3dnow`.
- **Important symbols/config:** All major Penryn extras required; `3dnow` set to `force`.
- **Dependencies/integration role:** Validates strict + force compatibility path.
- **Risks/study notes:** Similar to strict-full except one policy difference; good differential test pair.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-strict-full.xml`
- **Purpose:** Full strict profile with explicit required feature list.
- **Important symbols/config:** Penryn plus 14 required features, no force/disable.
- **Dependencies/integration role:** Canonical strict-mode positive case.
- **Risks/study notes:** Acts as reference for strict policy serialization and deterministic ordering.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-strict.xml`
- **Purpose:** Minimal strict-mode fixture.
- **Important symbols/config:** `match='strict'` with model only (`Penryn`).
- **Dependencies/integration role:** Control case for strict mode before explicit feature policies are applied.
- **Risks/study notes:** Useful first checkpoint when debugging strict-mode regressions.

