# Research: sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-2600-xsaveopt-disabled.xml

Source group: `group-029692-0ebce0ca2140`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Cooperlake.xml`
- **Purpose:** Full raw CPUID+MSR snapshot for Intel Cooper Lake, used as a high-feature server baseline fixture.
- **Key symbols/config:** Dense leaf coverage (`0x0..0x1f`, `0x80000000+`), extended topology leaves (`0x1f`), XSAVE matrix (`0x0d` subleaves), and `msr 0x10a` (security/capability state).
- **Dependencies/integration:** Consumed by libvirt CPU decode/compare tests alongside model mapping logic (e.g., Cooperlake aliases/versions).
- **Risks/study notes:** Very sensitive to bit drift; includes many advanced bits (PT, XSAVE states, freq/topology leaves) that can regress when CPUID normalization changes.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-2500-disabled.xml`
- **Purpose:** Minimal “features disabled by QEMU” delta input for Sandy Bridge i5-2500 tests.
- **Key symbols/config:** Only leaf `0x1` and `0x80000007` masks are present; values represent stripped feature set.
- **Dependencies/integration:** Paired with `...-enabled.xml` to verify feature gating logic.
- **Risks/study notes:** Sparse fixtures can hide unintended dependencies on omitted leaves.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-2500-enabled.xml`
- **Purpose:** Minimal “features enabled by QEMU” counterpart for i5-2500.
- **Key symbols/config:** Enables key bits across leaves `0x1`, `0x6`, `0x7`, `0x0d.1`, `0x80000001`.
- **Dependencies/integration:** Compared against disabled fixture and guest policy XML to validate expected adds.
- **Risks/study notes:** If QEMU/libvirt feature names remap, expected mask mismatches appear here first.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-2500-guest.xml`
- **Purpose:** Expected guest CPU policy (custom exact) for SandyBridge mapping.
- **Key symbols/config:** `model=SandyBridge`, `vendor=Intel`, `policy='require'` feature list (e.g., `pcid`, `xsaveopt`, `invtsc`).
- **Dependencies/integration:** Checked against host decode and enabled/disabled CPUID deltas.
- **Risks/study notes:** Strict `match='exact'` makes tests brittle to intentional model evolution.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-2500-host.xml`
- **Purpose:** Expected host capabilities abstraction for i5-2500.
- **Key symbols/config:** `model=SandyBridge-v1`, signature `family=6 model=42 stepping=7`, feature set mirrors guest-required baseline.
- **Dependencies/integration:** Acts as host-side canonical parse output from raw CPUID.
- **Risks/study notes:** Versioned model name (`-v1`) ties tests to model catalog revisions.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-2500-json.xml`
- **Purpose:** Expected CPU XML generated from QEMU JSON expansion path.
- **Key symbols/config:** Smaller required set (`pcid`, `hypervisor`, `tsc_adjust`, `xsaveopt`, etc.).
- **Dependencies/integration:** Validates libvirt’s JSON->feature translation against static expectation.
- **Risks/study notes:** Divergence between native CPUID parsing and JSON expansion can cause subtle inconsistency.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-2500.json`
- **Purpose:** QEMU `model-expansion` response fixture for i5-2500 (“base” model props).
- **Key symbols/config:** Large `props` map including aliases (`kvm_pv_eoi` vs `kvm-pv-eoi`, `tsc_adjust` vs `tsc-adjust`), model-id string, family/model/stepping.
- **Dependencies/integration:** Source input for generating `...-json.xml` expectations.
- **Risks/study notes:** Alias duplication and naming variants are high-risk normalization points.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-2500.sig`
- **Purpose:** Compact signature oracle for CPUID leaf `0x1` decode.
- **Key symbols/config:** Hex signature `0206a7`, parsed `family 6 / model 42 / stepping 7`.
- **Dependencies/integration:** Cross-check for host model selection in tests.
- **Risks/study notes:** Small file but foundational; wrong parse breaks many fixture mappings.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-2500.xml`
- **Purpose:** Full raw CPUID dump for i5-2500 hardware.
- **Key symbols/config:** Sandy Bridge-era leaves up to `0x0d`, brand string leaves `0x80000002-4`, xsave base subleaves.
- **Dependencies/integration:** Primary source for deriving `.sig`, `-host.xml`, and comparison masks.
- **Risks/study notes:** Historical hardware snapshot; modern parsers must remain backward-compatible.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-2540M-disabled.xml`
- **Purpose:** QEMU-disabled feature delta for mobile Sandy Bridge i5-2540M.
- **Key symbols/config:** Same minimal mask structure as i5-2500 disabled fixture.
- **Dependencies/integration:** Paired enabled/guest/host/json fixtures form one test scenario.
- **Risks/study notes:** Similarity with i5-2500 can hide CPU-specific regressions if fixtures are over-generalized.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-2540M-enabled.xml`
- **Purpose:** QEMU-enabled feature delta for i5-2540M.
- **Key symbols/config:** Identical enabled-mask pattern to sibling Sandy Bridge fixtures.
- **Dependencies/integration:** Validates enabling path for same model family under mobile SKU.
- **Risks/study notes:** Tests functional parity across near-identical CPUs; useful for regression triangulation.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-2540M-guest.xml`
- **Purpose:** Guest policy expectation for i5-2540M (SandyBridge exact).
- **Key symbols/config:** Required feature list mirrors i5-2500 guest policy.
- **Dependencies/integration:** Confirms SKU differences do not alter selected guest model contract.
- **Risks/study notes:** If model policy differentiates mobile/desktop later, this fixture must diverge.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-2540M-host.xml`
- **Purpose:** Host abstraction for i5-2540M.
- **Key symbols/config:** Same signature/model tuple (`SandyBridge-v1`, family 6 model 42 stepping 7).
- **Dependencies/integration:** Validates host parser consistency across i5-25xx variants.
- **Risks/study notes:** Shared signature across multiple SKUs can obscure brand-specific behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-2540M-json.xml`
- **Purpose:** JSON-derived expected CPU XML for i5-2540M.
- **Key symbols/config:** Requires hypervisor-oriented subset plus `pcid`, `tsc_adjust`, `xsaveopt`.
- **Dependencies/integration:** Checked against large QEMU JSON fixture.
- **Risks/study notes:** Feature alias handling remains key risk.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-2540M.json`
- **Purpose:** QEMU JSON expansion fixture; includes model props and model definitions list.
- **Key symbols/config:** Two concatenated JSON documents (`model-expansion` + `definitions`) in one file.
- **Dependencies/integration:** Drives both per-model feature extraction and model catalog compatibility checks.
- **Risks/study notes:** Multi-document JSON in one file is parser-fragile; requires split-aware test loader.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-2540M.sig`
- **Purpose:** CPUID signature reference for i5-2540M.
- **Key symbols/config:** `0206a7` => family 6 / model 42 / stepping 7.
- **Dependencies/integration:** Signature-to-model resolution guardrail.
- **Risks/study notes:** Duplicate signature with i5-2500/i7-2600 class requires extra context (features/model-id) for disambiguation.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-2540M.xml`
- **Purpose:** Full raw CPUID dump for i5-2540M.
- **Key symbols/config:** Similar Sandy Bridge leaves, differing topology/cache/APM details and brand string.
- **Dependencies/integration:** Ground truth backing host/guest/signature fixtures.
- **Risks/study notes:** Small leaf-level deltas are useful for ensuring parser fidelity, not just model-level matching.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-4670T-disabled.xml`
- **Purpose:** Disabled-mask fixture for Haswell i5-4670T.
- **Key symbols/config:** Includes disabled deltas for leaves `0x1`, `0x6`, `0x7`, `0x80000007`.
- **Dependencies/integration:** Paired with enabled mask to validate Haswell feature transitions.
- **Risks/study notes:** Leaf `0x7` presence introduces more modern bit-surface than Sandy Bridge tests.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-4670T-enabled.xml`
- **Purpose:** Enabled-mask fixture for i5-4670T.
- **Key symbols/config:** Adds Haswell-era bits (`0x7 ebx=0x7ab`) and xsaveopt availability signal.
- **Dependencies/integration:** Confirms QEMU enables expected post-SNB features.
- **Risks/study notes:** Bitfield shifts across QEMU versions can break this quickly.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-4670T-guest.xml`
- **Purpose:** Guest policy for Haswell-noTSX exact model.
- **Key symbols/config:** Requires Haswell additions (`f16c`, `rdrand`, `tsc_adjust`, `abm`, `pdpe1gb`, `zero-fcs-fds`).
- **Dependencies/integration:** Validates libvirt picks noTSX variant and explicit features.
- **Risks/study notes:** TSX-related model naming is historically sensitive across mitigations.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-4670T-host.xml`
- **Purpose:** Host abstraction for i5-4670T.
- **Key symbols/config:** `Haswell-v2`, signature family 6 model 60 stepping 3, feature list includes noTSX-friendly set.
- **Dependencies/integration:** Source expectation for CPU map classification.
- **Risks/study notes:** Model version (`v2`) can change with policy updates, causing fixture churn.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-4670T-json.xml`
- **Purpose:** JSON-derived expected custom CPU for Haswell-noTSX.
- **Key symbols/config:** Requires virtualization and ISA subset (`vmx`, `hypervisor`, `f16c`, `rdrand`, etc.).
- **Dependencies/integration:** Bridges QEMU JSON props to libvirt CPU XML representation.
- **Risks/study notes:** Selection of `Haswell-noTSX` vs `Haswell` is a regression hotspot.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-4670T.json`
- **Purpose:** QEMU model-expansion properties for i5-4670T.
- **Key symbols/config:** Shows Haswell capabilities (`avx2`, `bmi1/2`, `fsgsbase`, `invpcid`, etc.) plus hypervisor bits.
- **Dependencies/integration:** Input for feature resolution and JSON->XML tests.
- **Risks/study notes:** Mixed host/guest/hypervisor flags can be misinterpreted if normalization is weak.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-4670T.sig`
- **Purpose:** Signature fixture for Haswell i5-4670T.
- **Key symbols/config:** `0306c3` => family 6 model 60 stepping 3.
- **Dependencies/integration:** Signature guard for model classification.
- **Risks/study notes:** Needed to distinguish Haswell class from nearby Intel generations.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-4670T.xml`
- **Purpose:** Full raw CPUID dump for i5-4670T.
- **Key symbols/config:** Includes leaf `0x7` features, sparse `0x0d` subleaves, and branded extended leaves.
- **Dependencies/integration:** Canonical raw input for host/guest/feature-delta expectations.
- **Risks/study notes:** Presence of unusual `0x0d ecx=0x3e` zero entry tests parser robustness for unknown subleaves.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-650-disabled.xml`
- **Purpose:** Disabled-mask fixture for Westmere i5-650.
- **Key symbols/config:** Older mask pattern (no leaf `0x7` features expected).
- **Dependencies/integration:** Baseline for enabling transitions in legacy CPU model tests.
- **Risks/study notes:** Legacy CPUs are good for regression of backward-compatible defaults.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-650-enabled.xml`
- **Purpose:** Enabled-mask fixture for i5-650.
- **Key symbols/config:** Enables minimal modernized bits (`0x6`, small `0x7` marker, ext leaf `0x80000001`).
- **Dependencies/integration:** Pairwise compare with disabled file checks QEMU augmentation behavior.
- **Risks/study notes:** Westmere expectations differ notably from later Intel families; avoid overfitting.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-650-guest.xml`
- **Purpose:** Guest policy for `Westmere` exact model.
- **Key symbols/config:** Requires Westmere-relevant set including `pclmuldq`, `rdtscp`, `invtsc`.
- **Dependencies/integration:** Ensures model selection and feature requirements are coherent with host snapshot.
- **Risks/study notes:** `invtsc` on older CPUs is often migration-sensitive in real deployments.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-650-host.xml`
- **Purpose:** Host abstraction for i5-650.
- **Key symbols/config:** `Westmere-v1`, signature family 6 model 37 stepping 2.
- **Dependencies/integration:** Expected output of host capability parse stage.
- **Risks/study notes:** Westmere model aliases (`-IBRS` etc.) in newer QEMU may require fixture updates.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-650-json.xml`
- **Purpose:** JSON-derived CPU expectation for Westmere path.
- **Key symbols/config:** Requires `x2apic`, `tsc-deadline`, `tsc_adjust`, `hypervisor` and Westmere core features.
- **Dependencies/integration:** Verifies translation from JSON props to required CPU XML list.
- **Risks/study notes:** Some required bits here are virtualization-exposed rather than raw host-native.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-650.json`
- **Purpose:** Large QEMU model-expansion plus definitions fixture for i5-650.
- **Key symbols/config:** Extensive property set includes hypervisor knobs and legacy toggles; second JSON contains many model definitions and unavailable feature lists.
- **Dependencies/integration:** Used for both feature extraction and CPU model catalog compatibility tests.
- **Risks/study notes:** Multi-JSON concatenation and repeated unavailable-feature names require careful parser handling.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-650.sig`
- **Purpose:** Signature oracle for Westmere i5-650.
- **Key symbols/config:** `020652` => family 6 model 37 stepping 2.
- **Dependencies/integration:** Simple discriminator for CPU family mapping.
- **Risks/study notes:** Essential for detecting decode regressions in low-level family/model extraction.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-650.xml`
- **Purpose:** Full CPUID snapshot for i5-650.
- **Key symbols/config:** Westmere-era leaves up to `0x0b`, no advanced func7 capabilities.
- **Dependencies/integration:** Base artifact for derived host/guest/delta fixtures.
- **Risks/study notes:** Good regression sample for older topology leaf behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-6600-disabled.xml`
- **Purpose:** Disabled-mask fixture for Skylake i5-6600.
- **Key symbols/config:** Includes leaf `0x7` disabled pattern (`0x02002000`) and ext power leaf.
- **Dependencies/integration:** Complement to enabled fixture to test masking of Skylake features.
- **Risks/study notes:** Func7 masks are dense; one-bit shifts can misclassify many features.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-6600-enabled.xml`
- **Purpose:** Enabled-mask fixture for i5-6600.
- **Key symbols/config:** Shows richer `0x7 ebx=0x009c4fbb`, xsave state leaf `0x0d.1=0x0f`, ext features.
- **Dependencies/integration:** Confirms enabled feature policy for Skylake client baseline.
- **Risks/study notes:** Includes MPX/XSAVES-era bits that are frequently policy-toggled.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-6600-guest.xml`
- **Purpose:** Guest policy for `Skylake-Client` exact model.
- **Key symbols/config:** Requires modern features (`mpx`, `clflushopt`, `intel-pt`, `xsaves`, `pdpe1gb`, `invtsc`).
- **Dependencies/integration:** Validates CPU model mapping from host to guest contract.
- **Risks/study notes:** Features later deprecated in practice (e.g., MPX) make long-term stability sensitive.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-6600-host.xml`
- **Purpose:** Host capability abstraction for i5-6600.
- **Key symbols/config:** `Skylake-Client-v1`, signature family 6 model 94 stepping 3.
- **Dependencies/integration:** Expected parser output from raw CPUID.
- **Risks/study notes:** Versioned model names can shift with TSX/mitigation policy history.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-6600-json.xml`
- **Purpose:** JSON-derived expected CPU XML for Skylake client.
- **Key symbols/config:** Focuses on `hypervisor`, `tsc_adjust`, `mpx`, `clflushopt`, `xsaves`, `pdpe1gb`.
- **Dependencies/integration:** Checked against large JSON property expansion.
- **Risks/study notes:** Chosen subset intentionally differs from full guest XML; mismatch here can indicate translation bugs.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-6600.json`
- **Purpose:** QEMU model-expansion properties for i5-6600.
- **Key symbols/config:** Shows Skylake-era capabilities (`avx2`, `bmi*`, `rdseed`, `xsavec`, `xsaves`, `rtm/hle` true).
- **Dependencies/integration:** Primary source for JSON-path tests and feature canonicalization.
- **Risks/study notes:** Presence of TSX bits while some named models disable TSX is a common confusion point.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-6600.sig`
- **Purpose:** Signature reference for i5-6600.
- **Key symbols/config:** `0506e3` => family 6 model 94 stepping 3.
- **Dependencies/integration:** Used in signature decode assertions.
- **Risks/study notes:** Distinguishes Skylake from earlier Haswell/Broadwell ranges.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i5-6600.xml`
- **Purpose:** Full CPUID snapshot for Skylake i5-6600.
- **Key symbols/config:** Leaf coverage up to `0x16`, richer `0x0d` subleaves, PT leaf `0x14`, frequency leaves.
- **Dependencies/integration:** Ground truth for derived host/guest and mask fixtures.
- **Risks/study notes:** Broad leaf set stresses parser coverage across non-feature informational leaves too.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-1270P-disabled.xml`
- **Purpose:** Disabled-mask fixture for Alder Lake-era i7-1270P, including MSR gating.
- **Key symbols/config:** CPUID masks plus `msr 0xcf` and `msr 0x10a` disabled-state values.
- **Dependencies/integration:** Paired with enabled fixture to verify both CPUID and MSR feature-policy effects.
- **Risks/study notes:** MSR handling adds another failure mode beyond CPUID bit comparison.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-1270P-enabled.xml`
- **Purpose:** Enabled-mask fixture for i7-1270P with modern security/virtualization features.
- **Key symbols/config:** `0x7` subleaves (`ecx_in 0/1/2`), `0x80000008` data, and many MSRs (`0x10a`, `0x480+`).
- **Dependencies/integration:** Used to validate advanced feature exposure and MSR propagation in libvirt/QEMU pipeline.
- **Risks/study notes:** High churn area due to microcode/security mitigation feature evolution.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-1270P-guest.xml`
- **Purpose:** Strict guest policy for `Snowridge` model with extensive required mitigations/features.
- **Key symbols/config:** Long require list (ISA, VMX, security controls) plus explicit disables (`mpx`, `cldemote`, `core-capability`, `split-lock-detect`).
- **Dependencies/integration:** Tests policy synthesis from high-end host into migration-safe named model constraints.
- **Risks/study notes:** Very brittle; any feature rename/deprecation can invalidate large portions.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-1270P-host.xml`
- **Purpose:** Host abstraction for i7-1270P.
- **Key symbols/config:** `Skylake-Client-v3`, signature family 6 model 154 stepping 3, broad security/mitigation feature set.
- **Dependencies/integration:** Expected host parse output feeding guest model selection.
- **Risks/study notes:** Host model name is older-family alias despite newer silicon; this intentional abstraction can surprise maintainers.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-1270P-json.xml`
- **Purpose:** JSON-derived custom CPU expectation using `SierraForest`.
- **Key symbols/config:** Requires hypervisor/mitigation/vmx capability bits and disables newer unsupported ones (`bus-lock-detect`, `avx-ifma`, etc.).
- **Dependencies/integration:** Validates model-expansion translation for modern Intel model catalogs.
- **Risks/study notes:** Cross-family mapping (`Alder Lake` host -> `SierraForest` guest policy) is easy to misread without model-catalog context.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-1270P.json`
- **Purpose:** Very large QEMU JSON fixture containing `model-expansion` and a huge `definitions` catalog.
- **Key symbols/config:** Massive props map with VMX subfeatures, Hyper-V flags, mitigation booleans, plus extensive named model inventory and alias/version metadata.
- **Dependencies/integration:** Core input for JSON-path parsing, feature normalization, and CPU model availability checks.
- **Risks/study notes:** Highest parser complexity in this group; multi-document format and dense naming aliases are regression-prone.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-1270P.sig`
- **Purpose:** Signature fixture for i7-1270P.
- **Key symbols/config:** `0906a3` => family 6 model 154 stepping 3.
- **Dependencies/integration:** Quick verifier for CPUID signature decoding.
- **Risks/study notes:** Needed to separate 12th-gen and 13th-gen fixtures with similar feature surfaces.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-1270P.xml`
- **Purpose:** Full CPUID+MSR snapshot for 12th-gen i7-1270P.
- **Key symbols/config:** Very broad leaf range up to `0x20`, many func7/funcD subleaves, topology/hybrid leaves, plus `msr 0xcf` and `0x10a`.
- **Dependencies/integration:** Ground truth backing all i7-1270P derived fixtures.
- **Risks/study notes:** Hybrid-era leaves (`0x1a`, extended topology) and numerous subleaves demand robust unknown-leaf handling.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-1365U-disabled.xml`
- **Purpose:** Disabled-mask fixture for 13th-gen i7-1365U.
- **Key symbols/config:** Similar to 1270P disabled masks but without explicit `msr 0xcf` entry.
- **Dependencies/integration:** Pairwise compare against enabled fixture for policy gating validation.
- **Risks/study notes:** Near-duplicate structure with 1270P helps detect subtle generation-specific diffs.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-1365U-enabled.xml`
- **Purpose:** Enabled-mask fixture for i7-1365U with modern CPUID/MSR bits.
- **Key symbols/config:** Func7 subleafs and mitigation MSRs (`0x10a`, `0x480+`) included.
- **Dependencies/integration:** Tests expected enabled exposure for newer mobile SKU.
- **Risks/study notes:** Security/microcode-driven bit volatility is high.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-1365U-guest.xml`
- **Purpose:** Guest policy for Snowridge mapping from i7-1365U host data.
- **Key symbols/config:** Long required list like 1270P, plus `ddpd-u`; explicit disable list for selected features.
- **Dependencies/integration:** Validates chosen migration-safe profile and feature constraints.
- **Risks/study notes:** Policy list size increases maintenance burden; one renamed feature can break exact-match tests.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-1365U-host.xml`
- **Purpose:** Host abstraction for i7-1365U.
- **Key symbols/config:** `Skylake-Client-v3`, signature family 6 model 186 stepping 3, broad mitigation set including `ddpd-u`.
- **Dependencies/integration:** Expected host parse output for 13th-gen sample.
- **Risks/study notes:** Same abstract model family as 1270P but different signature/feature details tests parser discrimination.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-1365U-json.xml`
- **Purpose:** JSON-derived custom CPU for `SierraForest` with required/disabled features.
- **Key symbols/config:** Similar to 1270P JSON policy but includes `ddpd-u` requirement.
- **Dependencies/integration:** Ensures JSON expansion path captures the generation-specific mitigation bit.
- **Risks/study notes:** Subtle one-feature differences are easy to regress in templated test generation.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-1365U.json`
- **Purpose:** Large QEMU JSON fixture (`model-expansion` + `definitions`) for i7-1365U.
- **Key symbols/config:** Similar giant feature matrix to 1270P with key delta `ddpd-u=true` and model-id updated to 13th gen.
- **Dependencies/integration:** Drives JSON->XML expected output and model catalog validation.
- **Risks/study notes:** Duplicate-structure huge files are prone to accidental partial edits and stale copy issues.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-1365U.sig`
- **Purpose:** Signature oracle for i7-1365U.
- **Key symbols/config:** `0b06a3` => family 6 model 186 stepping 3.
- **Dependencies/integration:** Quick decode check for generation differentiation.
- **Risks/study notes:** Signature-only comparison is insufficient for policy equivalence; must pair with feature sets.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-1365U.xml`
- **Purpose:** Full CPUID+MSR snapshot for 13th-gen i7-1365U.
- **Key symbols/config:** Broad modern leaf set (`0x00..0x20`, many subleaves), MSRs `0xcf`/`0x10a`.
- **Dependencies/integration:** Primary raw source for all 1365U derived fixtures.
- **Risks/study notes:** Hybrid/topology/frequency and mitigation leaves are extensive; parser fallback behavior is critical.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-2600-disabled.xml`
- **Purpose:** Disabled-mask fixture for Sandy Bridge i7-2600.
- **Key symbols/config:** Same minimal disabled mask pattern as i5-25xx.
- **Dependencies/integration:** Baseline for enabled diff and guest policy checks.
- **Risks/study notes:** Shared masks across multiple SNB SKUs require careful fixture association by filename.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-2600-enabled.xml`
- **Purpose:** Enabled-mask fixture for i7-2600.
- **Key symbols/config:** Enables expected SNB+virtualization bits (`0x1`, `0x6`, `0x7`, `0x0d.1`, `0x80000001`).
- **Dependencies/integration:** Compared against disabled fixture in QEMU feature toggling tests.
- **Risks/study notes:** Small fixture means each bit has outsized semantic impact.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-2600-guest.xml`
- **Purpose:** Exact guest policy for SandyBridge i7-2600.
- **Key symbols/config:** Requires SNB feature set including `xsaveopt` and `invtsc`.
- **Dependencies/integration:** Validates guest model feature contract from host snapshot.
- **Risks/study notes:** Later companion xsaveopt-disabled scenario shows this file is a control case.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-2600-host.xml`
- **Purpose:** Host abstraction for i7-2600.
- **Key symbols/config:** `SandyBridge-v1`, signature family 6 model 42 stepping 7.
- **Dependencies/integration:** Expected parse output used by CPU map comparison.
- **Risks/study notes:** Same signature as several SNB fixtures; differentiation depends on scenario naming and policy files.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-2600-json.xml`
- **Purpose:** JSON-derived guest expectation for i7-2600.
- **Key symbols/config:** Requires `pcid`, `hypervisor`, `vme`, `ss`, `arat`, `tsc_adjust`, `xsaveopt`.
- **Dependencies/integration:** Checks JSON expansion translation for SNB baseline.
- **Risks/study notes:** `xsaveopt` presence is intentionally contrasted with xsaveopt-disabled variant.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-2600-xsaveopt-disabled.xml`
- **Purpose:** Disabled-mask fixture for explicit “xsaveopt off” scenario.
- **Key symbols/config:** Same disabled mask as default i7-2600 scenario.
- **Dependencies/integration:** Used with altered enabled/guest/json fixtures to isolate xsaveopt behavior.
- **Risks/study notes:** Scenario relies on cross-file differences, not this file alone.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-2600-xsaveopt-enabled.xml`
- **Purpose:** Enabled-mask fixture where xsaveopt is intentionally not surfaced.
- **Key symbols/config:** Similar to normal enabled file but notably omits `0x0d.1` line.
- **Dependencies/integration:** Critical comparator for testing disable-policy on `xsaveopt`.
- **Risks/study notes:** Omitted leaf vs zeroed leaf semantics can affect parser behavior; tests should assert intended interpretation.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-2600-xsaveopt-guest.xml`
- **Purpose:** Guest policy for xsaveopt-disabled scenario.
- **Key symbols/config:** Same SNB required set but explicitly `policy='disable' name='xsaveopt'`.
- **Dependencies/integration:** Verifies libvirt can force-disable a feature otherwise typical for model generation.
- **Risks/study notes:** Exact-model + explicit disable may conflict with future model defaults.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-2600-xsaveopt-host.xml`
- **Purpose:** Host abstraction for xsaveopt-disabled scenario.
- **Key symbols/config:** Mirrors SandyBridge-v1 host file but excludes `xsaveopt` feature.
- **Dependencies/integration:** Ensures host capability output reflects disabled policy path.
- **Risks/study notes:** Distinguishes true host absence from policy suppression; easy to conflate.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core-i7-2600-xsaveopt-json.xml`
- **Purpose:** JSON-derived policy expectation with explicit xsaveopt disable.
- **Key symbols/config:** Requires standard subset but `policy='disable' name='xsaveopt'`.
- **Dependencies/integration:** Confirms JSON expansion path respects negative feature policy.
- **Risks/study notes:** Disable semantics are often less-tested than require semantics; this file is important coverage.

