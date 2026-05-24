# Research: sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-baseline-Westmere+Nehalem-migratable.xml

Source group: `group-029691-3e32b44b4058`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/cputestdata/aarch64-guest.xml`
- Purpose/integration: AArch64 guest CPU expectation for libvirt CPU test paths; models exact custom guest policy resolution.
- Key config/risk/study: `mode='custom'`, `match='exact'`, model `cortex-a57` with `fallback='forbid'`, requires `pauth`; sensitive to host/QEMU support for pointer authentication feature naming.

### `sources/virtualization-containers/libvirt/tests/cputestdata/cpu-data.py`
- Purpose/integration/deps: Utility that gathers host CPUID/MSR/QEMU QMP CPU data and emits libvirt test artifacts (`*.xml`, `*.json`, enabled/disabled diffs); depends on `cpuid` tool, `/dev/cpu/*/msr` or `/dev/kvm`, QEMU QMP, and `x86_features.xml`.
- Key symbols/risk/study: Core flows are `gather_*`, `parse*`, `diff`; `_KEYS/_REGS` define register schema; APIC masking normalizes noisy leaves; risks are environment dependence, QEMU output drift, and feature-alias mismatch between QEMU props and libvirt map.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-baseline-incompatible-models.xml`
- Purpose/integration/deps: Input fixture for baseline computation on PPC64 with incompatible POWER generations.
- Key config/risk/study: Contains `POWER7` + `POWER8` (IBM) CPUs; expected to trigger incompatibility handling rather than a clean common baseline.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-baseline-incompatible-vendors.xml`
- Purpose/integration/deps: Negative baseline fixture validating vendor mismatch handling on PPC64.
- Key config/risk/study: Uses `vendor=Intel` with POWER models; intentionally invalid combination to ensure robust rejection and error-path coverage.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-baseline-legacy.xml`
- Purpose/integration/deps: Baseline fixture for legacy PPC model naming/versioning behavior.
- Key config/risk/study: Mixes `POWER8` and lowercase `power8e`; checks canonicalization/legacy alias handling, with risk if alias tables change.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-baseline-no-vendor-result.xml`
- Purpose/integration/deps: Expected result for baseline when vendor is omitted.
- Key config/risk/study: Exact custom CPU with `POWER7`, no `<vendor>`; confirms baseline can be derived from model alone.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-baseline-no-vendor.xml`
- Purpose/integration/deps: Input for no-vendor PPC64 baseline path.
- Key config/risk/study: Single `POWER7` CPU without vendor; validates defaulting logic and non-failure when vendor metadata is absent.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-baseline-same-model-result.xml`
- Purpose/integration/deps: Expected baseline result when both inputs are same model.
- Key config/risk/study: Output remains exact `POWER8`; verifies baseline stability independent of differing topology.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-baseline-same-model.xml`
- Purpose/integration/deps: Input fixture for identical-model PPC baseline test.
- Key config/risk/study: Two `POWER8` entries with different topology; confirms topology should not alter selected baseline model.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-guest-compat-bad.xml`
- Purpose/integration/deps: Guest compatibility negative fixture for host-model mode.
- Key config/risk/study: `model=power7+`; exercises rejection of unsupported/invalid compat target string.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-guest-compat-incompatible.xml`
- Purpose/integration/deps: Guest compatibility fixture expecting incompatibility outcome.
- Key config/risk/study: `mode='host-model'` with `model=power8`; checks incompatibility detection against assumed host constraints.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-guest-compat-none.xml`
- Purpose/integration/deps: Fixture for unspecified compat model under host-model.
- Key config/risk/study: Empty host-model CPU element; validates default compat behavior and no explicit model fallback logic.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-guest-compat-valid.xml`
- Purpose/integration/deps: Positive guest compat fixture.
- Key config/risk/study: Requests `power6` in host-model mode; checks accepted down-level compatibility path.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-guest-exact.xml`
- Purpose/integration/deps: PPC guest exact-match parsing fixture.
- Key config/risk/study: `match='exact'` with `POWER8`; validates exact policy semantics independent of explicit `mode`.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-guest-legacy-bad.xml`
- Purpose/integration/deps: Legacy-model negative fixture.
- Key config/risk/study: `POWER8E_v1.0` with `fallback='allow'`; tests invalid/unsupported legacy versioned model rejection.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-guest-legacy-incompatible.xml`
- Purpose/integration/deps: Legacy model incompatibility fixture.
- Key config/risk/study: `POWER8_v1.0`; ensures legacy syntax may parse but fail compatibility checks.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-guest-legacy.xml`
- Purpose/integration/deps: Positive legacy model fixture.
- Key config/risk/study: `POWER7_v2.3`; validates supported legacy version mapping behavior.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-guest-nofallback.xml`
- Purpose/integration/deps: Strict no-fallback guest model fixture.
- Key config/risk/study: `fallback='forbid'` on `POWER8`; catches any accidental fallback broadening.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-guest-strict.xml`
- Purpose/integration/deps: Strict-match policy fixture.
- Key config/risk/study: `match='strict'` with `POWER7`; verifies strict policy handling distinct from exact/minimum.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-guest.xml`
- Purpose/integration/deps: Baseline PPC guest fixture.
- Key config/risk/study: `match='exact'`, `fallback='allow'`, `POWER7`; common control case for guest parsing and normalization.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-host+guest,ppc_models-result.xml`
- Purpose/integration/deps: Expected result for host+guest merge test using PPC model map context.
- Key config/risk/study: Resolves to exact custom `POWER7`; checks map-driven canonical output.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-host+guest-compat-bad.xml`
- Purpose/integration/deps: Host+guest compat negative fixture.
- Key config/risk/study: Host-model with fallback + invalid `power7+`; ensures bad compat targets fail even with fallback allow.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-host+guest-compat-incompatible.xml`
- Purpose/integration/deps: Host+guest incompatibility fixture.
- Key config/risk/study: Host-model `power8`; validates combined host/guest reconciliation failure path.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-host+guest-compat-none.xml`
- Purpose/integration/deps: Host+guest default compat fixture.
- Key config/risk/study: Empty host-model; validates implicit model derivation in combined test path.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-host+guest-compat-valid.xml`
- Purpose/integration/deps: Host+guest compat positive fixture.
- Key config/risk/study: Host-model `power6`; validates accepted compatibility downgrade under combined logic.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-host+guest-legacy,ppc_models-result.xml`
- Purpose/integration/deps: Expected output for legacy host+guest path with model map.
- Key config/risk/study: Resolves to exact `POWER7`; confirms legacy input canonicalizes to non-versioned stable output.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-host+guest-legacy-bad.xml`
- Purpose/integration/deps: Legacy host+guest negative fixture.
- Key config/risk/study: `POWER8E_v1.0`; checks rejection in merged host/guest flow.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-host+guest-legacy-incompatible.xml`
- Purpose/integration/deps: Legacy host+guest incompatibility fixture.
- Key config/risk/study: `POWER8_v1.0`; validates incompatibility diagnosis rather than parse failure.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-host+guest-legacy.xml`
- Purpose/integration/deps: Positive legacy host+guest fixture.
- Key config/risk/study: `POWER7_v2.3` with allow fallback; regression target for legacy compatibility.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-host+guest-nofallback.xml`
- Purpose/integration/deps: No-fallback host+guest fixture.
- Key config/risk/study: `fallback='forbid'` on `POWER8`; enforces exact host/guest merge output with no model substitution.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-host+guest.xml`
- Purpose/integration/deps: Default host+guest PPC control fixture.
- Key config/risk/study: Exact custom `POWER7` with fallback allow; baseline comparator for related compat/legacy/no-fallback tests.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-host-better.xml`
- Purpose/integration/deps: Host descriptor representing stronger/newer PPC host.
- Key config/risk/study: `POWER8` IBM host with large core count; used to validate guest selection from superior host model.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-host-incomp-arch.xml`
- Purpose/integration/deps: Negative host fixture for architecture mismatch.
- Key config/risk/study: `arch=x86_64` paired with POWER model; ensures arch gate triggers before model checks.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-host-no-vendor.xml`
- Purpose/integration/deps: Host fixture without vendor metadata.
- Key config/risk/study: `POWER7` with no `<vendor>`; tests optional vendor handling.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-host-worse.xml`
- Purpose/integration/deps: Host descriptor representing older/weaker PPC host.
- Key config/risk/study: `POWER6` IBM host; used for incompatibility/compat-downgrade comparisons.

### `sources/virtualization-containers/libvirt/tests/cputestdata/ppc64-host.xml`
- Purpose/integration/deps: Baseline PPC host fixture.
- Key config/risk/study: `POWER7` IBM host; primary reference for ppc64 host+guest computations.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-Haswell-noTSX-nofallback.xml`
- Purpose/integration/deps: x86 guest model fixture for strict Haswell-noTSX.
- Key config/risk/study: `fallback='forbid'`, topology `1x2x2`; detects any undesired model fallback in TSX-mitigated profiles.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-Haswell-noTSX.xml`
- Purpose/integration/deps: Same as above but fallback-allowed variant.
- Key config/risk/study: `fallback='allow'`; validates behavior difference versus nofallback case.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-Haswell.xml`
- Purpose/integration/deps: Haswell exact guest fixture with explicit TSX disable policies.
- Key config/risk/study: Disables `rtm`/`hle`; regression guard for TSX-off configuration correctness.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-baseline-Westmere+Nehalem-migratable.xml`
- Purpose/integration/deps: Expected migratable baseline between Westmere and Nehalem.
- Key config/risk/study: Requires common features but omits `invtsc`; demonstrates migration-safe baseline pruning.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-baseline-Westmere+Nehalem-result.xml`
- Purpose/integration/deps: Non-migratable/regular baseline expected result counterpart.
- Key config/risk/study: Includes `invtsc` compared with migratable variant; isolates migration flag effect.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-baseline-Westmere+Nehalem.xml`
- Purpose/integration/deps: Input pair for Westmere/Nehalem baseline computation.
- Key config/risk/study: Two CPUs with overlapping features plus Nehalem-only `aes`; baseline should retain intersection and model coherence.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-baseline-features-expanded.xml`
- Purpose/integration/deps: Expanded feature-list expected output for simple baseline case.
- Key config/risk/study: Explicitly materializes many implied x86 features for `Westmere`; used to verify feature-expansion mode behavior.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-baseline-features-result.xml`
- Purpose/integration/deps: Non-expanded baseline result for explicit feature input.
- Key config/risk/study: Contains only requested/required subset; contrasts with expanded output to test mode toggle.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-baseline-features.xml`
- Purpose/integration/deps: Baseline input with one CPU and selected feature set.
- Key config/risk/study: Tests pass-through of explicit required features (`hypervisor`, `avx`, `xsave`, etc.) without full expansion.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-baseline-incompatible-vendors.xml`
- Purpose/integration/deps: Vendor incompatibility baseline input on x86.
- Key config/risk/study: Intel `Penryn` + AMD `Opteron_G3`; should fail common-vendor/model baseline resolution.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-baseline-no-vendor-result.xml`
- Purpose/integration/deps: Expected baseline output when input vendors are absent.
- Key config/risk/study: Falls to `kvm64` + required `lahf_lm`; shows conservative model selection in ambiguous-vendor scenarios.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-baseline-no-vendor.xml`
- Purpose/integration/deps: Input fixture for missing-vendor baseline path.
- Key config/risk/study: Penryn + Opteron_G3 without vendor tags; checks safe cross-vendor fallback behavior.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-baseline-simple-expanded.xml`
- Purpose/integration/deps: Expanded expected baseline for single Westmere model.
- Key config/risk/study: Emits full implied feature set; validates that expansion derives architectural defaults correctly.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-baseline-simple-result.xml`
- Purpose/integration/deps: Minimal expected baseline output for same simple case.
- Key config/risk/study: Keeps only model (`Westmere`) with no explicit features; baseline non-expanded control.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-baseline-simple.xml`
- Purpose/integration/deps: Input for simple one-CPU baseline test.
- Key config/risk/study: Single Westmere entry; should baseline to itself.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-baseline-some-vendors-result.xml`
- Purpose/integration/deps: Expected output when only some inputs define vendor.
- Key config/risk/study: Resolves to `Opteron_G1`; tests partial vendor metadata handling.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-baseline-some-vendors.xml`
- Purpose/integration/deps: Input pair for partial-vendor baseline test.
- Key config/risk/study: `Opteron_G1` no vendor + `Opteron_G3` with AMD; verifies stable AMD-family baseline derivation.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-bogus-feature.xml`
- Purpose/integration/deps: Parser/validation negative fixture for unknown feature names.
- Key config/risk/study: `feature name='bogus' policy='optional'`; should produce explicit unsupported-feature diagnostics.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-bogus-model.xml`
- Purpose/integration/deps: Negative fixture for unknown model handling.
- Key config/risk/study: `model=Bogus`; verifies model lookup failure path.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-A10-5800K-disabled.xml`
- Purpose/integration/deps: Diff artifact listing features QEMU masks/omits vs raw host data.
- Key config/risk/study: CPUID leaves include reduced virtualization/security bits; useful to detect model sanitization regressions.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-A10-5800K-enabled.xml`
- Purpose/integration/deps: Diff artifact listing features QEMU exposes/enables.
- Key config/risk/study: Includes hypervisor-visible and virtualization-related bits; pairing with disabled file isolates translation policy.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-A10-5800K-guest.xml`
- Purpose/integration/deps: Expected libvirt guest CPU XML derived from host CPUID/MSR sample.
- Key config/risk/study: Model `Opteron_G5`, vendor AMD, many required AMD SVM-related features; catches feature mapping drift.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-A10-5800K-host.xml`
- Purpose/integration/deps: Expected host capability XML from raw sample.
- Key config/risk/study: `model=Opteron_G5-v1`, signature family/model/stepping, same AMD feature set as guest target baseline.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-A10-5800K-json.xml`
- Purpose/integration/deps: Guest XML derived from QEMU model-expansion JSON path.
- Key config/risk/study: Smaller feature subset plus explicit disables (`svm`, `rdtscp`); validates JSON-to-libvirt feature translation path.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-A10-5800K.json`
- Purpose/integration/deps: Raw QMP `model-expansion` response fixture consumed by diff/parsing code.
- Key config/risk/study: Dense `props` map with many alias spellings (`foo-bar`, `foo_bar`); risk is alias normalization inconsistency across parsers.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-A10-5800K.sig`
- Purpose/integration/deps: Human-readable CPU signature reference for sample.
- Key config/risk/study: Hex signature `610f01` and decoded family/model/stepping; sanity check for host/guest model mapping.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-A10-5800K.xml`
- Purpose/integration/deps: Raw CPUID dump fixture (plus metadata comment) used as canonical input.
- Key config/risk/study: Comprehensive leaf coverage including extended AMD leaves; test sensitivity to exact register values and masking policy.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Atom-D510-guest.xml`
- Purpose/integration/deps: Guest model expectation for Atom D510 sample.
- Key config/risk/study: Maps to `n270` with explicit Intel legacy/power-management features; guards old-Atom mapping behavior.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Atom-D510-host.xml`
- Purpose/integration/deps: Host capability XML expectation for D510.
- Key config/risk/study: `n270-v1`, signature `6/28/10`; aligns with guest fixture and tests host model selection.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Atom-D510.sig`
- Purpose/integration/deps: Signature metadata for D510 sample.
- Key config/risk/study: `0106ca`; aids cross-check between raw CPUID and model classification.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Atom-D510.xml`
- Purpose/integration/deps: Raw CPUID register fixture for D510.
- Key config/risk/study: Older leaf set and limited extended capabilities; useful for backward-compatibility regression coverage.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Atom-N450-guest.xml`
- Purpose/integration/deps: Guest expectation for Atom N450 sample.
- Key config/risk/study: Similar to D510 but includes `est` and `syscall`; verifies subtle feature differences map correctly.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Atom-N450-host.xml`
- Purpose/integration/deps: Host capability XML for N450 fixture.
- Key config/risk/study: Still `n270-v1` family with adjusted features; checks model stability despite minor feature deltas.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Atom-N450.sig`
- Purpose/integration/deps: Signature reference for N450 sample.
- Key config/risk/study: Same signature class as D510 (`0106ca`), emphasizing feature-level rather than signature-only differentiation.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Atom-N450.xml`
- Purpose/integration/deps: Raw CPUID dump for N450.
- Key config/risk/study: Includes per-leaf register changes vs D510 (e.g., power management bits); supports differential parser validation.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Atom-P5362-2-disabled.xml`
- Purpose/integration/deps: QEMU-disabled diff artifact for Atom P5362 stepping 7 sample.
- Key config/risk/study: Includes CPUID and `msr 0xcf` reduction; highlights mitigations/capability filtering differences.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Atom-P5362-2-enabled.xml`
- Purpose/integration/deps: QEMU-enabled diff artifact for same sample.
- Key config/risk/study: Adds many VMX MSRs (`0x480`..`0x491`) and security bits; key for virtualization-feature exposure regression checks.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Atom-P5362-2-guest.xml`
- Purpose/integration/deps: Guest CPU expectation for P5362-2.
- Key config/risk/study: `Snowridge` base with many required mitigations/features and explicit disables (`mpx`, `core-capability`, `split-lock-detect`).

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Atom-P5362-2-host.xml`
- Purpose/integration/deps: Host capability XML for P5362-2.
- Key config/risk/study: `Snowridge-v1`, signature `6/134/7`; includes security flags (`mds-no`, `pschange-mc-no`) used by guest derivation.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Atom-P5362-2-json.xml`
- Purpose/integration/deps: JSON-derived guest expectation for P5362-2 with very large VMX feature expansion.
- Key config/risk/study: Exercises deep mapping of QEMU `props` to libvirt VMX feature names; high risk for alias/name drift.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Atom-P5362-2.json`
- Purpose/integration/deps: Large QMP fixture containing `model-expansion` + `query-cpu-definitions`.
- Key config/risk/study: Critical for validating parser on huge property space, aliases, migration-safe metadata, and unavailable-features lists.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Atom-P5362-2.sig`
- Purpose/integration/deps: Signature metadata for P5362-2 sample.
- Key config/risk/study: `080667` (family 6/model 134/stepping 7); anchors host model identity.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Atom-P5362-2.xml`
- Purpose/integration/deps: Raw CPUID+MSR fixture for P5362-2.
- Key config/risk/study: Broad modern leaf/MSR coverage (including topology, RDT, PT, VMX MSR-related bits); strong end-to-end parser stress file.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Atom-P5362-disabled.xml`
- Purpose/integration/deps: QEMU-disabled diff artifact for P5362 stepping 5.
- Key config/risk/study: Similar to `-2` but with different security/MSR deltas (`0x10a` difference); captures stepping-dependent masking.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Atom-P5362-enabled.xml`
- Purpose/integration/deps: QEMU-enabled diff artifact for P5362.
- Key config/risk/study: Includes VMX MSR exposure and selected CPUID bits; compare with `-2-enabled` to study stepping-level behavior changes.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Atom-P5362-guest.xml`
- Purpose/integration/deps: Guest expectation for P5362.
- Key config/risk/study: `Snowridge` with required mitigations plus explicit disables (`pdpe1gb` included here unlike some variants); ensures policy consistency.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Atom-P5362-host.xml`
- Purpose/integration/deps: Host XML for P5362 sample.
- Key config/risk/study: Notably reports `model=Westmere-v2` despite signature/model 134-style modern feature set, indicating intentional mapping edge-case coverage.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Atom-P5362-json.xml`
- Purpose/integration/deps: JSON-derived guest expectation for P5362.
- Key config/risk/study: Extensive VMX feature mapping and disables; validates consistency with raw CPUID-derived guest file.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Atom-P5362.json`
- Purpose/integration/deps: QMP fixture for P5362 (`model-expansion` + definitions list).
- Key config/risk/study: Large alias-heavy property map and per-model `unavailable-features`; useful for migration-compat matrix parsing robustness.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Atom-P5362.sig`
- Purpose/integration/deps: Signature metadata for P5362 stepping 5.
- Key config/risk/study: `080665`; enables quick cross-check against host/guest classification artifacts.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Atom-P5362.xml`
- Purpose/integration/deps: Raw CPUID+MSR data for P5362 stepping 5.
- Key config/risk/study: Similar structure to `-2.xml` but with step-specific register differences; central for detecting parser assumptions about stable bits.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Cooperlake-disabled.xml`
- Purpose/integration/deps: QEMU-disabled diff artifact for Cooperlake sample.
- Key config/risk/study: Captures filtered CPUID bits (`leaf 0x7` etc.); good indicator of migration-safe masking decisions.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Cooperlake-enabled.xml`
- Purpose/integration/deps: QEMU-enabled diff artifact for Cooperlake sample.
- Key config/risk/study: Includes advanced CPUID leaf `0x7,0x1` and VMX MSRs; validates enabled virtualization/security exposure.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Cooperlake-guest.xml`
- Purpose/integration/deps: Guest CPU expectation for Cooperlake host data.
- Key config/risk/study: Requires modern Intel server features (`mpx`, `ospke`, `tsx-ctrl`, cache monitoring); sensitive to QEMU/libvirt feature naming alignment.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Cooperlake-host.xml`
- Purpose/integration/deps: Host capability expectation for Cooperlake.
- Key config/risk/study: `Cooperlake-v1`, signature `6/85/11`; compact canonical feature list used by host capability tests.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Cooperlake-json.xml`
- Purpose/integration/deps: JSON-derived guest expectation for Cooperlake with expanded VMX capabilities.
- Key config/risk/study: Emphasizes hypervisor + VMX fine-grained flags and mitigation features; checks parser completeness versus `props`.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Cooperlake.json`
- Purpose/integration/deps: Large QMP fixture (`model-expansion` and full CPU definitions) for Cooperlake-era CPU landscape.
- Key config/risk/study: Contains alias relationships (`alias-of`), migration-safe flags, and per-model unavailable feature sets; high-value for compatibility-matrix parsing.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Cooperlake.sig`
- Purpose/integration/deps: Signature reference for Cooperlake sample.
- Key config/risk/study: `05065b` (family 6/model 85/stepping 11); baseline identity marker for surrounding host/guest/JSON fixtures.

