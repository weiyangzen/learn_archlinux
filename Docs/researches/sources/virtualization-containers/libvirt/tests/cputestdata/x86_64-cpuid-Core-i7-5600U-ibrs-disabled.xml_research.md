# Research: sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-5600U-ibrs-disabled.xml

Source group: `group-029693-f9200a8e2403`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-2600-xsaveopt.json`
- **Purpose:** Expected QMP CPU expansion/definitions fixture for Sandy Bridge where `xsaveopt` is **absent**.
- **Key symbols/config:** `model=42`, `family=6`, `stepping=7`; `xsave=true`, `xsaveopt=false`; definitions mark `SandyBridge` unavailable feature `xsaveopt`.
- **Deps/integration:** Consumed by libvirt CPU test comparing parsed CPUID XML vs QEMU JSON expansion.
- **Risks/study:** Easy regression target for `xsaveopt` inference logic; compare against non-`-xsaveopt` sibling fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-2600-xsaveopt.sig`
- **Purpose:** Compact signature oracle for the `-xsaveopt` variant.
- **Key symbols/config:** `0206a7` (`family 6`, `model 42`, `stepping 7`).
- **Deps/integration:** Cross-check for host-model matching and fixture identity.
- **Risks/study:** Signature is identical to non-variant; only feature bits distinguish cases.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-2600-xsaveopt.xml`
- **Purpose:** Raw CPUID leaf dump used to derive/validate feature set for 2600 variant.
- **Key symbols/config:** Missing leaf `0x0d, ecx=1` entry (no XSAVEOPT subleaf), while `0x0d, ecx=2` present.
- **Deps/integration:** Input to libvirt CPU decode path.
- **Risks/study:** Subleaf presence/absence semantics are subtle; this file is a precision test for that parser path.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-2600.json`
- **Purpose:** Baseline 2600 JSON expansion where `xsaveopt` is enabled.
- **Key symbols/config:** Same signature as above; `xsaveopt=true`; definitions omit `xsaveopt` from SandyBridge unavailable-features.
- **Deps/integration:** Paired expected output for standard 2600 CPUID input.
- **Risks/study:** Direct A/B with `-xsaveopt.json` verifies one-feature delta handling.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-2600.sig`
- **Purpose:** Signature fixture for baseline 2600.
- **Key symbols/config:** `0206a7`, `family 6 model 42 stepping 7`.
- **Deps/integration:** Identity check used across related fixtures.
- **Risks/study:** Duplicate signature across variants means tests must rely on feature leaves too.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-2600.xml`
- **Purpose:** Full CPUID leaf dump for baseline 2600.
- **Key symbols/config:** Includes `0x0d, ecx=1` XSAVE subleaf (`eax=1`) indicating XSAVEOPT capability.
- **Deps/integration:** Source fixture for generating expected guest/JSON outcomes.
- **Risks/study:** Critical for detecting regressions in CPUID leaf `0x0d` decoding.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-3520M-guest.xml`
- **Purpose:** Expected guest CPU XML (custom exact IvyBridge) for migration-safe exposure.
- **Key symbols/config:** Requires IvyBridge-era features including `xsaveopt` and `invtsc`.
- **Deps/integration:** Used by libvirt `host -> guest CPU` translation tests.
- **Risks/study:** Feature-policy `require` list is strict; ordering/normalization can break tests.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-3520M-host.xml`
- **Purpose:** Canonical host capability snapshot for i7-3520M.
- **Key symbols/config:** `model IvyBridge-v1`, signature `6/58/9`, feature list mirrors guest requirements.
- **Deps/integration:** Input to baseline CPU model selection.
- **Risks/study:** Model alias version (`-v1`) must stay stable relative to test expectations.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-3520M.sig`
- **Purpose:** Signature fixture for i7-3520M.
- **Key symbols/config:** `0306a9`, `family 6 model 58 stepping 9`.
- **Deps/integration:** Quick identity verification for IvyBridge class.
- **Risks/study:** Same signature family appears in other IvyBridge CPUs; feature set disambiguates.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-3520M.xml`
- **Purpose:** Full CPUID data for mobile IvyBridge sample.
- **Key symbols/config:** Leaf `0x07 ebx=0x281` and XSAVE subleafs define post-SNB deltas.
- **Deps/integration:** Feeds host model derivation and JSON expansion tests.
- **Risks/study:** Topology leaf (`0x0b`) values differ from desktop peers; parser must not overfit.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-3740QM-disabled.xml`
- **Purpose:** Explicit mask of features QEMU suppresses.
- **Key symbols/config:** Minimal leaves (`0x1`, `0x6`, `0x80000007`) with low feature bitmaps.
- **Deps/integration:** Applied in tests that merge host+enabled/disabled feature masks.
- **Risks/study:** Bit-level semantics are opaque without mapping table; easy to misread.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-3740QM-enabled.xml`
- **Purpose:** Counterpart mask of features QEMU exposes.
- **Key symbols/config:** Adds `0x7`, `0x0d:1`, `0x80000001` feature-bearing leaves.
- **Deps/integration:** Combined with `-disabled` in synthetic host capability generation.
- **Risks/study:** Conflicts between enabled/disabled masks can hide logic bugs.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-3740QM-guest.xml`
- **Purpose:** Expected exact guest model XML for 3740QM.
- **Key symbols/config:** IvyBridge profile without explicit `xsaveopt` requirement here.
- **Deps/integration:** Assertion target for `cpuBaseline`/guest XML rendering.
- **Risks/study:** Subtle differences vs 3520M guest fixture check feature-minimization behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-3740QM-host.xml`
- **Purpose:** Host CPU capability fixture for 3740QM.
- **Key symbols/config:** `IvyBridge-v1`, requires `invtsc`, excludes some optional flags.
- **Deps/integration:** Source for guest model derivation.
- **Risks/study:** Host feature set intentionally constrained; avoid assuming full physical CPU exposure.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-3740QM-json.xml`
- **Purpose:** Expected CPU XML reconstructed from JSON expansion path.
- **Key symbols/config:** Minimal `require` set (`vmx`, `pcid`, `hypervisor`, `ss`, `tsc_adjust`, `xsaveopt`).
- **Deps/integration:** Validates JSON->libvirt feature mapping.
- **Risks/study:** Compact list can hide missing optional flags; test focuses on canonical essentials.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-3740QM.json`
- **Purpose:** JSON model expansion for 3740QM.
- **Key symbols/config:** `model 58`; `vmx=true`, `xsaveopt=true`, `hypervisor=true`; many legacy/KVM flags duplicated with alias names.
- **Deps/integration:** Expected output from QEMU query-model-expansion in tests.
- **Risks/study:** Alias keys (`sse4_1`/`sse4.1`/`sse4-1`) are normalization stress points.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-3740QM.sig`
- **Purpose:** Signature fixture.
- **Key symbols/config:** `0306a9`.
- **Deps/integration:** Identity matching.
- **Risks/study:** Same as other IvyBridge signatures; must pair with feature fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-3740QM.xml`
- **Purpose:** Raw CPUID dump for 3740QM.
- **Key symbols/config:** Includes unusual `0x0d ecx=0x3e` zeroed entry (parser robustness case).
- **Deps/integration:** Input to decode + baseline tests.
- **Risks/study:** Non-standard extra subleaf entry is a good negative-case signal.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-3770-disabled.xml`
- **Purpose:** QEMU-disabled feature mask for i7-3770.
- **Key symbols/config:** Similar structure to 3740QM with slightly different `ecx` bits in leaf `0x1`.
- **Deps/integration:** Used with enabled mask in synthesis tests.
- **Risks/study:** Desktop/mobile deltas are mostly bit-level; require mapping table for interpretation.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-3770-enabled.xml`
- **Purpose:** QEMU-enabled feature mask for i7-3770.
- **Key symbols/config:** `0x7 ebx=0x283`, `0x0d:1` present.
- **Deps/integration:** Feature toggling validation.
- **Risks/study:** Missing leaves in either mask can silently alter effective feature union.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-3770-guest.xml`
- **Purpose:** Expected exact guest XML for IvyBridge desktop.
- **Key symbols/config:** Requires `xsaveopt`, `invtsc`, and classic Intel power/virtualization flags.
- **Deps/integration:** Guest-CPU rendering target.
- **Risks/study:** Strong policy requirements can fail when defaults change upstream.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-3770-host.xml`
- **Purpose:** Host capability XML fixture.
- **Key symbols/config:** `IvyBridge-v1`, includes `xsaveopt`, `invtsc`.
- **Deps/integration:** Baseline input for guest model generation.
- **Risks/study:** Versioned model name is compatibility-sensitive.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-3770-json.xml`
- **Purpose:** JSON-derived minimal guest CPU expectation.
- **Key symbols/config:** Requires `pcid`, `hypervisor`, `ss`, `tsc_adjust`, `xsaveopt`.
- **Deps/integration:** Confirms JSON path picks a stable minimal feature surface.
- **Risks/study:** Minimal set can differ from host/guest full fixtures by design.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-3770.json`
- **Purpose:** Model expansion JSON for i7-3770.
- **Key symbols/config:** `model 58`; `vmx=false` here despite host fixture requiring `vmx` (virtualized context artifact).
- **Deps/integration:** Input to JSON-based CPU compare tests.
- **Risks/study:** Apparent contradictions (e.g., `vmx`) are intentional in guest-visible CPUID context.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-3770.sig`
- **Purpose:** Signature file for 3770.
- **Key symbols/config:** `0306a9`.
- **Deps/integration:** Identity assertion.
- **Risks/study:** Same caution as other IvyBridge signatures.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-3770.xml`
- **Purpose:** Full CPUID fixture for desktop IvyBridge.
- **Key symbols/config:** Rich leaves, XSAVE subleaf present; topology IDs differ from mobile.
- **Deps/integration:** Core parser fixture for this SKU.
- **Risks/study:** Topology/leaf `0x0b` values influence vCPU topology interpretation.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-4510U-disabled.xml`
- **Purpose:** Disabled-feature mask for Haswell-noTSX era mobile CPU.
- **Key symbols/config:** Adds leaf `0x7` disabled mask (`ebx=0x2000`).
- **Deps/integration:** Part of enabled/disabled merge tests.
- **Risks/study:** Mask-only files need bit decoding to reason about exact feature names.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-4510U-enabled.xml`
- **Purpose:** Enabled-feature mask for 4510U.
- **Key symbols/config:** `0x7 ebx=0x7ab`; `0x80000001 ecx=0x21` indicating extra ext features.
- **Deps/integration:** Validates exposure logic for Haswell-noTSX profile.
- **Risks/study:** Easy place for regressions in ABM/PDPE1GB handling.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-4510U-guest.xml`
- **Purpose:** Expected custom guest model for `Haswell-noTSX`.
- **Key symbols/config:** Requires many modern flags (`f16c`, `rdrand`, `xsaveopt`, `abm`, `pdpe1gb`) and disables `x2apic`.
- **Deps/integration:** Tests policy mix (`require` + `disable`).
- **Risks/study:** Disable policy coverage is important; missing it can regress guest ABI stability.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-4510U-host.xml`
- **Purpose:** Host capability file for 4510U.
- **Key symbols/config:** Model shown as `Westmere-v1` despite Haswell-era features (intentional baseline behavior test).
- **Deps/integration:** Exercises model selection fallback/versioning logic.
- **Risks/study:** This “older model + newer features” mix is a non-obvious compatibility scenario.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-4510U-json.xml`
- **Purpose:** JSON-derived expected guest XML.
- **Key symbols/config:** Compact required set focused on virtualization-visible essentials.
- **Deps/integration:** Checks JSON feature extraction to libvirt XML.
- **Risks/study:** Diverges intentionally from full guest fixture; do not compare naively.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-4510U.json`
- **Purpose:** QMP expansion output fixture for 4510U.
- **Key symbols/config:** `model 69`; `avx2/bmi1/bmi2/invpcid/pdpe1gb=true`; `hypervisor=true`.
- **Deps/integration:** Used by JSON parser normalization and baseline selection tests.
- **Risks/study:** Dense alias keys and KVM-specific props can cause brittle compare code.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-4510U.sig`
- **Purpose:** Signature reference.
- **Key symbols/config:** `040651` (`6/69/1`).
- **Deps/integration:** Links CPUID fixture to host/JSON fixtures.
- **Risks/study:** Signature same as 4600U family; rely on feature/body deltas.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-4510U.xml`
- **Purpose:** Full CPUID leaf data for 4510U.
- **Key symbols/config:** Leaf `0x7 ebx=0x27ab`; `0x80000001 ecx=0x21`; XSAVE subleafs present.
- **Deps/integration:** Raw source for all derived expectations.
- **Risks/study:** Frequency/model string encoding differs in ext brand leaves; parser must preserve text correctly.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-4600U-disabled.xml`
- **Purpose:** Disabled mask for 4600U.
- **Key symbols/config:** Same pattern as 4510U disabled file.
- **Deps/integration:** Pairwise feature exposure test.
- **Risks/study:** Near-duplicate fixture; duplication can hide accidental drift.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-4600U-enabled.xml`
- **Purpose:** Enabled mask for 4600U.
- **Key symbols/config:** Matches 4510U enabled structure/values.
- **Deps/integration:** Regression guard for identical exposure expectations across close SKUs.
- **Risks/study:** If one changes and the other doesn’t, tests catch inconsistent SKU handling.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-4600U-guest.xml`
- **Purpose:** Guest CPU expectation for Haswell-noTSX (4600U path).
- **Key symbols/config:** Similar to 4510U guest but without `x2apic` disable line.
- **Deps/integration:** Validates policy differences between sibling CPUs.
- **Risks/study:** Small policy list changes have large ABI effects.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-4600U-host.xml`
- **Purpose:** Host capability fixture.
- **Key symbols/config:** `Haswell-v2`; includes `smx`, `invtsc`, `xsaveopt`, `zero-fcs-fds`.
- **Deps/integration:** Reference for model/version mapping behavior.
- **Risks/study:** Contrasts with 4510U host model choice; useful to study model policy transitions.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-4600U-json.xml`
- **Purpose:** JSON-to-guest expected XML for 4600U.
- **Key symbols/config:** Same minimal set as 4510U-json.
- **Deps/integration:** JSON normalization assertion.
- **Risks/study:** Redundant fixtures ensure stability across close microarchitectures.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-4600U.json`
- **Purpose:** JSON expansion for 4600U.
- **Key symbols/config:** Similar to 4510U JSON; `model-id` differs (`2.10GHz`), feature set largely same.
- **Deps/integration:** Per-SKU expected output fixture.
- **Risks/study:** Mostly duplicate content; maintainers should avoid accidental divergence.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-4600U.sig`
- **Purpose:** Signature fixture.
- **Key symbols/config:** `040651`.
- **Deps/integration:** Identity binding for 4600U set.
- **Risks/study:** Same signature as 4510U means non-signature data is critical.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-4600U.xml`
- **Purpose:** Raw CPUID dump for 4600U.
- **Key symbols/config:** Similar leaves to 4510U with different brand string and APIC/topology values.
- **Deps/integration:** Source for decoding and compare tests.
- **Risks/study:** Differences are subtle; good fixture for regression diff tooling.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-5600U-arat-disabled.xml`
- **Purpose:** Disabled mask for Broadwell `arat` variant.
- **Key symbols/config:** Includes leaf `0x6` disabled bits and `0x7 ebx=0x02002000`.
- **Deps/integration:** Verifies ARAT-related exposure toggling.
- **Risks/study:** ARAT semantics cross leaf `0x1/0x6`; easy to mask wrong bit.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-5600U-arat-enabled.xml`
- **Purpose:** Enabled mask for Broadwell `arat` variant.
- **Key symbols/config:** `0x7 ebx=0x001c0fbb`, `0x80000001 ecx=0x121`.
- **Deps/integration:** Pair with disabled file in feature toggling tests.
- **Risks/study:** `intel-pt`/security-era features begin appearing; compatibility drift risk.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-5600U-arat-guest.xml`
- **Purpose:** Guest expectation using `Broadwell` model with ARAT and Intel PT.
- **Key symbols/config:** Requires `arat`, `intel-pt`, `xsaveopt`, `abm`, `pdpe1gb`, `invtsc`.
- **Deps/integration:** Baseline of Broadwell guest feature policy.
- **Risks/study:** Acts as predecessor to IBRS variant; compare for mitigation-only deltas.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-5600U-arat-host.xml`
- **Purpose:** Host capability fixture for ARAT path.
- **Key symbols/config:** `Broadwell-v1`, signature `6/61/4`.
- **Deps/integration:** Host->guest model derivation source.
- **Risks/study:** Versioned model pinning is key for migration compatibility tests.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-5600U-arat-json.xml`
- **Purpose:** JSON-derived guest expectation for ARAT case.
- **Key symbols/config:** Minimal require set; notably omits many full host flags.
- **Deps/integration:** JSON mapping verification.
- **Risks/study:** Intentional reduction can confuse if compared against `-guest.xml` directly.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-5600U-arat.json`
- **Purpose:** Expansion JSON for Broadwell ARAT fixture.
- **Key symbols/config:** `rtm/hle/adx/rdseed/smap=true`; includes definitions block with unavailable-features matrices.
- **Deps/integration:** Used for both property parsing and model-definition matching tests.
- **Risks/study:** Large definitions list is snapshot-sensitive; upstream QEMU model catalog changes can churn this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-5600U-arat.sig`
- **Purpose:** Signature file for Broadwell sample.
- **Key symbols/config:** `0306d4` (`6/61/4`).
- **Deps/integration:** Identity anchor.
- **Risks/study:** Shared across non-IBRS/IBRS variants.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-5600U-arat.xml`
- **Purpose:** Full CPUID raw data for ARAT variant.
- **Key symbols/config:** Extends max leaf to `0x14`; includes PT-related leaves and `0x14` payload.
- **Deps/integration:** Parser stress for extended leaves beyond classic `0x0d`.
- **Risks/study:** Extended leaf coverage is valuable for non-legacy parser paths.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-5600U-disabled.xml`
- **Purpose:** Disabled-feature mask for base 5600U fixture.
- **Key symbols/config:** Same bit pattern as ARAT-disabled in provided data.
- **Deps/integration:** Base vs ARAT variant consistency check.
- **Risks/study:** Likely duplicate; drift between duplicates is a maintenance hazard.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-5600U-enabled.xml`
- **Purpose:** Enabled-feature mask for base 5600U.
- **Key symbols/config:** Same as ARAT-enabled.
- **Deps/integration:** Supports non-suffixed fixture family.
- **Risks/study:** Duplicate content implies test suite may intentionally preserve backward naming.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-5600U-guest.xml`
- **Purpose:** Guest expected XML for base 5600U.
- **Key symbols/config:** Same policy set as ARAT guest (`Broadwell`, includes `intel-pt`).
- **Deps/integration:** Baseline Broadwell guest test.
- **Risks/study:** Duplicates should stay synchronized to avoid false negatives.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-5600U-host.xml`
- **Purpose:** Host capability XML for base 5600U.
- **Key symbols/config:** Same as ARAT host (`Broadwell-v1` + matching feature set).
- **Deps/integration:** Host fixture for non-suffixed naming path.
- **Risks/study:** Duplicate model snapshots can complicate fixture updates.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-5600U-ibrs-disabled.xml`
- **Purpose:** Disabled mask for IBRS-related variant.
- **Key symbols/config:** Leaf `0x7 edx=0x0c000000` contains mitigation-related bits in disabled set.
- **Deps/integration:** Used in security-feature exposure tests.
- **Risks/study:** Security-bit placement across leaves is easy to regress.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-5600U-ibrs-enabled.xml`
- **Purpose:** Enabled mask for IBRS variant.
- **Key symbols/config:** Similar enabled mask to non-IBRS case in provided snippet.
- **Deps/integration:** Complements `-ibrs-disabled` for combined effective model.
- **Risks/study:** Small mask differences may be only in disabled file; both must be reviewed together.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-5600U-ibrs-guest.xml`
- **Purpose:** Guest expected XML for `Broadwell-IBRS`.
- **Key symbols/config:** Adds mitigation feature `stibp` relative to non-IBRS guest profile.
- **Deps/integration:** Confirms model upgrade path from `Broadwell` to `Broadwell-IBRS`.
- **Risks/study:** Security feature deltas are narrow; accidental omission is high risk.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-5600U-ibrs-host.xml`
- **Purpose:** Host capability for IBRS variant.
- **Key symbols/config:** `Broadwell-v3`; includes `stibp`.
- **Deps/integration:** Host model version shift validates mitigation-era model catalog.
- **Risks/study:** Version bump (`v1`->`v3`) is migration ABI relevant.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-5600U-ibrs-json.xml`
- **Purpose:** JSON-derived expected XML for IBRS dataset.
- **Key symbols/config:** Uses `Broadwell` model in JSON-path expectation despite IBRS host variant.
- **Deps/integration:** Tests JSON path’s model normalization/minimization.
- **Risks/study:** Model-name mismatch with `-guest.xml` is intentional and easy to misinterpret.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-5600U-ibrs.json`
- **Purpose:** Rich JSON fixture for IBRS Broadwell case including model definitions.
- **Key symbols/config:** Includes many KVM/hypervisor keys plus extensive definitions list with `*-IBRS` models.
- **Deps/integration:** Exercises parser against larger schema and newer model catalog.
- **Risks/study:** Definitions list has duplicates/odd entries (e.g., repeated features, empty string) that test parser robustness.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-5600U-ibrs.sig`
- **Purpose:** Signature for IBRS variant.
- **Key symbols/config:** `0306d4`.
- **Deps/integration:** Identity remains same as non-IBRS; feature bits encode mitigation state.
- **Risks/study:** Reinforces that signature alone is insufficient for security capability classification.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-5600U-ibrs.xml`
- **Purpose:** Raw CPUID dump for 5600U IBRS scenario.
- **Key symbols/config:** Leaf `0x7 edx=0x0c000000` carries mitigation indicators.
- **Deps/integration:** Source for deriving IBRS guest/host expectations.
- **Risks/study:** Need careful leaf/bit mapping to tie to libvirt feature names (`stibp`, etc.).

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-5600U-json.xml`
- **Purpose:** JSON-derived guest expectation for base 5600U.
- **Key symbols/config:** Requires virtualization-visible subset (`vmx`, `hypervisor`, `xsaveopt`, `abm`, `pdpe1gb`, etc.).
- **Deps/integration:** JSON path assertion.
- **Risks/study:** Same structure reused across variants; good candidate for templating in tooling.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-5600U.json`
- **Purpose:** Base 5600U expansion JSON.
- **Key symbols/config:** Broadwell-class features (`rtm`, `hle`, `rdseed`, `smap`, `invpcid`, `xsaveopt`) with `model 61`.
- **Deps/integration:** Expected QMP parse output for non-IBRS path.
- **Risks/study:** Compare with `-ibrs.json` for mitigation-only delta understanding.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-5600U.sig`
- **Purpose:** Signature fixture.
- **Key symbols/config:** `0306d4`.
- **Deps/integration:** Links all 5600U fixture variants.
- **Risks/study:** Same as ARAT/IBRS signatures.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-5600U.xml`
- **Purpose:** Full CPUID baseline for 5600U.
- **Key symbols/config:** Extended leaves through `0x14`; no IBRS bits in leaf `0x7 edx`.
- **Deps/integration:** Baseline decode source.
- **Risks/study:** Extended-leaf decoding path is shared with later Skylake/KabyLake fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-7600U-disabled.xml`
- **Purpose:** Disabled-feature mask for Kaby Lake mobile (`7600U`).
- **Key symbols/config:** Leaf `0x7` includes disabled security bits (`edx=0x18000000`) and extra `ebx` flags.
- **Deps/integration:** Input for mitigation-capability tests.
- **Risks/study:** Security bits move across generations; hard-coded assumptions break easily.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-7600U-enabled.xml`
- **Purpose:** Enabled-feature mask for 7600U.
- **Key symbols/config:** `0x7 ebx=0x009c4fbb`, `ecx=0x4`, `edx=0x84000000`; includes `msr 0x10a`.
- **Deps/integration:** Adds MSR-based mitigation signaling to CPUID-based checks.
- **Risks/study:** MSR parsing path must be covered; CPUID-only logic is insufficient.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-7600U-guest.xml`
- **Purpose:** Guest expectation for `Skylake-Client-IBRS`.
- **Key symbols/config:** Requires modern/security features (`sgx`, `mpx`, `stibp`, `flush-l1d`, `ssbd`, `xsaves`, `skip-l1dfl-vmentry`).
- **Deps/integration:** High-value fixture for mitigation-era CPU policy.
- **Risks/study:** Wide policy set can regress when model aliases/features are renamed.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-7600U-host.xml`
- **Purpose:** Host capability XML for 7600U.
- **Key symbols/config:** `Skylake-Client-v2`, signature `6/142/9`.
- **Deps/integration:** Host model version determines expected guest baseline.
- **Risks/study:** Version mismatch with guest model name (`-IBRS`) is intentional and test-relevant.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-7600U-json.xml`
- **Purpose:** JSON-path expected guest XML.
- **Key symbols/config:** Requires `umip`, `ssbd`, `xsaves`, `skip-l1dfl-vmentry` plus virtualization essentials.
- **Deps/integration:** Ensures JSON model expansion carries mitigation features into libvirt feature names.
- **Risks/study:** Feature naming (`skip-l1dfl-vmentry`) is especially typo-sensitive.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-7600U.json`
- **Purpose:** Large modern JSON expansion + definitions catalog snapshot.
- **Key symbols/config:** Rich keys including `spec-ctrl`, `ssbd`, `umip`, many KVM/HV aliases; definitions include many versioned CPU models.
- **Deps/integration:** Stresses JSON parser, alias normalization, and model-definition compatibility logic.
- **Risks/study:** High churn risk as QEMU adds/removes model versions/features; expect fixture update burden.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-7600U.sig`
- **Purpose:** Signature fixture for 7600U.
- **Key symbols/config:** `0806e9` (`6/142/9`).
- **Deps/integration:** Binds CPUID/JSON/guest-host variants.
- **Risks/study:** Same family/model appears with different stepping in nearby SKUs.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-7600U.xml`
- **Purpose:** Full CPUID+extended leaves and MSR-adjacent context for 7600U.
- **Key symbols/config:** Max leaf `0x16`, detailed XSAVE state components (`0x0d` subleafs 3/4/8), PT leaves (`0x14`).
- **Deps/integration:** Deep parser coverage for modern Intel leaves.
- **Risks/study:** Complex leaf set makes it a prime regression detector for leaf iteration logic.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-7700-disabled.xml`
- **Purpose:** Disabled mask for 7700 desktop Kaby Lake.
- **Key symbols/config:** Includes leaf `0x0d:1 eax=0x8` in disabled set.
- **Deps/integration:** Validates feature masking including XSAVE-related bits.
- **Risks/study:** XSAVE subleaf bit masks are easy to mishandle.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-7700-enabled.xml`
- **Purpose:** Enabled mask for 7700.
- **Key symbols/config:** `0x7 ebx=0x009c4fbb`; `0x0d:1 eax=0x7`.
- **Deps/integration:** Works with disabled mask to derive net feature set.
- **Risks/study:** Off-by-one errors in combining `0x0d:1` masks can flip XSAVE features.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-7700-guest.xml`
- **Purpose:** Expected guest XML for `Skylake-Client` model (non-IBRS naming path).
- **Key symbols/config:** Requires `sgx`, `mpx`, `clflushopt`, `intel-pt`, `xsaves`, `invtsc`.
- **Deps/integration:** Tests non-IBRS model resolution on Kaby Lake hardware.
- **Risks/study:** Model naming policy is subtle vs 7600U/8700 fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-7700-host.xml`
- **Purpose:** Host capability fixture.
- **Key symbols/config:** `Skylake-Client-v1`, signature `6/158/9`.
- **Deps/integration:** Source for guest profile generation.
- **Risks/study:** Versioned model progression (`v1` vs `v2/v3`) is key migration compatibility axis.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-7700-json.xml`
- **Purpose:** JSON-derived minimal guest expectation.
- **Key symbols/config:** Requires `hypervisor`, `ss`, `tsc_adjust`, `mpx`, `clflushopt`, `pdpe1gb`.
- **Deps/integration:** JSON path focused on minimal invariant features.
- **Risks/study:** Omission of many host features is expected, not an error.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-7700.json`
- **Purpose:** Expansion JSON for 7700 plus model definitions.
- **Key symbols/config:** `model 158`, `xsavec=true`, `mpx=true`, `vmx=false` (guest-visible), definitions include mainstream models.
- **Deps/integration:** Parses into libvirt CPU feature map and model compatibility checks.
- **Risks/study:** `vmx=false` despite Intel host data is a virtualization-context gotcha.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-7700.sig`
- **Purpose:** Signature fixture.
- **Key symbols/config:** `0906e9`.
- **Deps/integration:** Links 7700 variant files.
- **Risks/study:** Very close to 7600U signature family; stepping/model text matters.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-7700.xml`
- **Purpose:** Full CPUID leaves for desktop Kaby Lake.
- **Key symbols/config:** Extended leaves through `0x16`, detailed `0x0d` subleafs, PT leaf entries.
- **Deps/integration:** Raw source for all derived 7700 fixtures.
- **Risks/study:** Contains large topology/cache differences vs mobile SKUs.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-8550U-disabled.xml`
- **Purpose:** Disabled mask for 8550U (Kaby Lake-R).
- **Key symbols/config:** `0x7 edx=0x10000000` in disabled path.
- **Deps/integration:** Mitigation and feature mask tests.
- **Risks/study:** Minor edx differences vs 7600U/8700 indicate generation-specific mitigations.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-8550U-enabled.xml`
- **Purpose:** Enabled mask including CPUID and multiple mitigation-related MSRs.
- **Key symbols/config:** MSRs `0x10a`, `0x480`, `0x485`, `0x48b-0x491` included.
- **Deps/integration:** Tests libvirt/QEMU handling of CPUID+MSR-derived security features.
- **Risks/study:** MSR fixtures are fragile across microcode/kernel changes; keep deterministic expectations.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-8550U-guest.xml`
- **Purpose:** Expected `Skylake-Client-IBRS` guest with security mitigations and TSX disabled.
- **Key symbols/config:** Requires `md-clear`, `stibp`, `flush-l1d`, `skip-l1dfl-vmentry`, `pschange-mc-no`; disables `hle` and `rtm`.
- **Deps/integration:** Canonical mitigation-policy fixture.
- **Risks/study:** Critical for ensuring TSX-off policies remain enforced.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-8550U-host.xml`
- **Purpose:** Host capability fixture for 8550U.
- **Key symbols/config:** `Skylake-Client-v3`, signature `6/142/10`, mitigation features included.
- **Deps/integration:** Version bump reflects post-mitigation model lineage.
- **Risks/study:** Model version and feature list must stay aligned; mismatches break migration semantics.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-8550U-json.xml`
- **Purpose:** Extensive JSON-path expected guest XML including VMX subfeatures.
- **Key symbols/config:** Long list of `vmx-*` capabilities plus mitigation flags; disables `hle`/`rtm`.
- **Deps/integration:** Deep validation of VMX capability translation from JSON props.
- **Risks/study:** Highest-maintenance fixture in this set due large feature surface and naming sensitivity.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-8550U.json`
- **Purpose:** Very large model-expansion + definitions snapshot for 8550U.
- **Key symbols/config:** Hundreds of props including `vmx-*`, `arch-capabilities`, `md-clear`, `spec-ctrl`, `pschange-mc-no`.
- **Deps/integration:** Exercises broadest parser path (aliases, VMX flags, mitigation flags, model catalog versioning).
- **Risks/study:** Extremely susceptible to upstream QEMU schema/catalog drift; strong candidate for tooling-assisted diff review.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-8550U.sig`
- **Purpose:** Signature fixture for 8550U.
- **Key symbols/config:** `0806ea` (`6/142/10`).
- **Deps/integration:** Distinguishes stepping from 7600U.
- **Risks/study:** Signature delta (stepping) correlates with mitigation feature expectations.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-8550U.xml`
- **Purpose:** Full CPUID dump with one MSR (`0x10a`) for 8550U.
- **Key symbols/config:** Leaf `0x7` includes mitigation bits; has additional `0x20000000` leaf entry.
- **Deps/integration:** Source data for mitigation-aware baseline generation.
- **Risks/study:** Non-standard extra leaf and MSR combination is a parser edge case.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-8700-disabled.xml`
- **Purpose:** Disabled mask for Coffee Lake 8700.
- **Key symbols/config:** `0x7 ecx=0x40000000`, `edx=0x18000000`.
- **Deps/integration:** Security/exposure mask regression checks.
- **Risks/study:** Ecx bit usage differs from prior gen; mapping accuracy is important.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-8700-enabled.xml`
- **Purpose:** Enabled mask for 8700.
- **Key symbols/config:** `0x7 ebx=0x009c4fbb`, `ecx=0x4`, `edx=0x84000000`.
- **Deps/integration:** Merge target with disabled mask.
- **Risks/study:** Similar to 7600U but not identical; avoid blanket reuse assumptions.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-8700-guest.xml`
- **Purpose:** Guest expectation for `Skylake-Client-IBRS` on Coffee Lake host.
- **Key symbols/config:** Includes `sgxlc`, `stibp`, `flush-l1d`, `ssbd`, `xsaves`.
- **Deps/integration:** Confirms Coffee Lake mapped into Skylake-IBRS ABI model.
- **Risks/study:** Cross-generation model mapping is policy-driven and can be controversial.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-8700-host.xml`
- **Purpose:** Host capability fixture.
- **Key symbols/config:** `Skylake-Client-v2`, signature `6/158/10`; includes `sgxlc`.
- **Deps/integration:** Source for guest policy derivation.
- **Risks/study:** Host model version differs from 7700/8550U patterns; useful for evolution study.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-8700-json.xml`
- **Purpose:** JSON-derived guest expectation for 8700.
- **Key symbols/config:** Requires `umip`, `ssbd`, `xsaves`, `pdpe1gb`, plus base virtualization flags.
- **Deps/integration:** Checks JSON feature selection consistency.
- **Risks/study:** Minimal expected set may mask richer host capabilities by design.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-8700.json`
- **Purpose:** Expansion JSON + definitions for 8700.
- **Key symbols/config:** `model 158`, `stepping 10`; modern flags (`umip`, `ssbd`, `spec-ctrl`) and wide definitions list.
- **Deps/integration:** Validates parsing of post-meltdown/spectre feature space.
- **Risks/study:** Another high-churn snapshot; versioned model entries may change across QEMU updates.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-8700.sig`
- **Purpose:** Signature fixture.
- **Key symbols/config:** `0906ea`.
- **Deps/integration:** Identity verification across 8700 fixtures.
- **Risks/study:** Close to 7700 signature; stepping is key differentiator.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-8700.xml`
- **Purpose:** Full CPUID dump for 8700.
- **Key symbols/config:** Larger cache/topology values (`0x04 ecx`), modern `0x7` and `0x0d` subleaf landscape.
- **Deps/integration:** Raw oracle for Coffee Lake decode path.
- **Risks/study:** Good fixture for testing scalability of topology parsing (more cores/threads).

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core2-E6850-disabled.xml`
- **Purpose:** Disabled mask for older Core2 generation.
- **Key symbols/config:** Only leaf `0x1` present; no extended modern leaves.
- **Deps/integration:** Legacy-path feature masking test.
- **Risks/study:** Ensures code still handles sparse, pre-AVX CPUID datasets.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core2-E6850-enabled.xml`
- **Purpose:** Enabled mask for Core2 E6850.
- **Key symbols/config:** Leaf `0x1` plus limited `0x7` and `0x80000001`; much smaller feature surface.
- **Deps/integration:** Legacy model baseline comparison.
- **Risks/study:** Modern parser assumptions (many leaves) must not break old CPUs.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core2-E6850-guest.xml`
- **Purpose:** Expected guest profile for `Conroe`.
- **Key symbols/config:** Requires older Intel virtualization/power features (`dtes64`, `vmx`, `tm2`, `cx16`, etc.) without modern mitigations.
- **Deps/integration:** Anchor fixture for backward-compatibility of model selection.
- **Risks/study:** Useful baseline to verify no unintended uplift of legacy guest ABI.

