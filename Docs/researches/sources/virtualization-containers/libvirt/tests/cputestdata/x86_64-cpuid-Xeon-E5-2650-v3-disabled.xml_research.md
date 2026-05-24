# Research: sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E5-2650-v3-disabled.xml

Source group: `group-029698-397179eecf87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `x86_64-cpuid-Xeon-E3-1270-v5.json`
- **Purpose:** QEMU `model-expansion` + `definitions` fixture for Skylake-era Xeon E3-1270 v5 CPUID behavior in libvirt CPU tests.
- **Important symbols/config:** Very large `props` map (`model=94`, `family=6`, `stepping=3`), many KVM/Hyper-V knobs, VMX capability flags, and `unavailable-features` lists per named CPU model/version.
- **Dependencies/integration:** Consumed with matching `.xml` and `.sig` to validate libvirt’s JSON parsing path and CPU model compatibility/migration logic.
- **Risks/study notes:** Heavy key aliasing (`sse4.1`/`sse4-1`/`sse4_1`, etc.) and duplicated semantic keys can mask parser regressions; model catalog contents are QEMU-version sensitive.

### `x86_64-cpuid-Xeon-E3-1270-v5.sig`
- **Purpose:** Minimal CPU signature fixture for quick model-family-stepping checks.
- **Important symbols/config:** `0506e3`, `family 6`, `model 94 (0x5e)`, `stepping 3`.
- **Dependencies/integration:** Cross-check companion raw CPUID XML and JSON-expanded model.
- **Risks/study notes:** Any mismatch with `.xml` leaf `eax` signature should fail classification tests early.

### `x86_64-cpuid-Xeon-E3-1270-v5.xml`
- **Purpose:** Raw CPUID/MSR capture for Xeon E3-1270 v5.
- **Important symbols/config:** Broad leaf coverage (`0x0`..`0x16`, extended leaves), topology (`0x0b`), XSAVE leaves (`0x0d`), PT leaf (`0x14`), and MSRs `0xcf`, `0x10a`.
- **Dependencies/integration:** Source-of-truth input for libvirt CPU decode; correlated to `.sig`, `.json`, and derived host/guest expectations.
- **Risks/study notes:** Vendor-specific leaves (`0x20000000`, `0x80860000`, `0xc0000000`) and zeroed leaves are easy to mishandle in parsers.

### `x86_64-cpuid-Xeon-E5-2609-v3-disabled.xml`
- **Purpose:** Feature-mask fixture showing bits QEMU disables for this Haswell-v4 class host.
- **Important symbols/config:** Disabled bitmaps in leaves `0x1`, `0x7`, `0x80000007`.
- **Dependencies/integration:** Paired with `-enabled.xml` to compute effective guest feature set.
- **Risks/study notes:** Wrong bit polarity (disabled vs enabled set math) is a common regression point.

### `x86_64-cpuid-Xeon-E5-2609-v3-enabled.xml`
- **Purpose:** Feature-mask fixture of QEMU-enabled guest-visible features.
- **Important symbols/config:** Leaves `0x1`, `0x6`, `0x7`, `0xd:1`, `0x80000001` include core enabled bits.
- **Dependencies/integration:** Combined with disabled/raw sets to validate libvirt feature synthesis.
- **Risks/study notes:** XSAVE-related `0xd` enablement must remain coherent with `osxsave` policy generation.

### `x86_64-cpuid-Xeon-E5-2609-v3-guest.xml`
- **Purpose:** Expected libvirt guest CPU XML (`custom exact`) for this dataset.
- **Important symbols/config:** Model `Haswell-noTSX-IBRS`, required feature list (VMX, `stibp`, `invtsc`, etc.).
- **Dependencies/integration:** Output-side assertion against host+QEMU masks and model selection logic.
- **Risks/study notes:** Over/under-specifying `require` features can break migration compatibility.

### `x86_64-cpuid-Xeon-E5-2609-v3-host.xml`
- **Purpose:** Expected host CPU characterization extracted by libvirt.
- **Important symbols/config:** `<model>Haswell-v4</model>`, signature `family 6 model 63 stepping 2`, explicit host features.
- **Dependencies/integration:** Baseline for deriving guest model downgrade (`Haswell-noTSX-IBRS`).
- **Risks/study notes:** Model-version mapping drift across QEMU/libvirt versions can change expected model string.

### `x86_64-cpuid-Xeon-E5-2609-v3-json.xml`
- **Purpose:** Expected guest CPU XML when source is JSON model expansion path.
- **Important symbols/config:** Smaller required set (`f16c`, `rdrand`, `hypervisor`, `tsc_adjust`, `pdpe1gb`).
- **Dependencies/integration:** Validates parity between CPUID-bit path and JSON-path feature materialization.
- **Risks/study notes:** JSON-path often omits some host-only flags; test catches accidental over-inference.

### `x86_64-cpuid-Xeon-E5-2609-v3.json`
- **Purpose:** JSON fixture for Haswell-v3 E5-2609 model expansion and CPU definitions list.
- **Important symbols/config:** `model-id` E5-2609 v3, many boolean `props`, and `definitions` with `unavailable-features` per named model.
- **Dependencies/integration:** Drives `-json.xml` expected output and model compatibility checks.
- **Risks/study notes:** Repeated feature names and alias variants in definitions can hide duplicate-handling bugs.

### `x86_64-cpuid-Xeon-E5-2609-v3.sig`
- **Purpose:** Signature shorthand for E5-2609 v3.
- **Important symbols/config:** `0306f2`, family 6/model 63/stepping 2.
- **Dependencies/integration:** Ensures host decode aligns with Haswell generation.
- **Risks/study notes:** Signature collision across SKUs means tests must rely on full feature set too.

### `x86_64-cpuid-Xeon-E5-2609-v3.xml`
- **Purpose:** Raw CPUID capture for E5-2609 v3.
- **Important symbols/config:** Haswell-era leaves, topology (`0x0b`), monitoring/RDT leaves (`0x0f`), XSAVE leaves.
- **Dependencies/integration:** Input for host model (`Haswell-v4`) and guest derivation fixtures.
- **Risks/study notes:** Leaf presence/absence (e.g., `0x10+`) affects inferred RDT/PT features.

### `x86_64-cpuid-Xeon-E5-2623-v4-disabled.xml`
- **Purpose:** QEMU-disabled feature bitmap for Broadwell-v3 class host.
- **Important symbols/config:** Leaves `0x1`, `0x7`, `0x0f:1`, `0x80000007`.
- **Dependencies/integration:** Compared with enabled mask to derive effective guest features.
- **Risks/study notes:** RDT leaf masking (`0x0f:1`) is subtle and easy to regress.

### `x86_64-cpuid-Xeon-E5-2623-v4-enabled.xml`
- **Purpose:** QEMU-enabled feature bitmap for this Broadwell dataset.
- **Important symbols/config:** Leaves `0x1`, `0x6`, `0x7`, `0xd:1`, `0x80000001`.
- **Dependencies/integration:** Feeds expected guest model `Broadwell-IBRS`.
- **Risks/study notes:** Security/microcode-era flags (`spec-ctrl` family) are highly version-dependent.

### `x86_64-cpuid-Xeon-E5-2623-v4-guest.xml`
- **Purpose:** Expected guest CPU config for E5-2623 v4.
- **Important symbols/config:** Model `Broadwell-IBRS`, includes `intel-pt`, `mbm_total`, `mbm_local`, `stibp`, `invtsc`.
- **Dependencies/integration:** Validates feature translation from raw CPUID + QEMU masks to libvirt XML.
- **Risks/study notes:** RDT/MBM features are frequent compatibility pain points across hosts.

### `x86_64-cpuid-Xeon-E5-2623-v4-host.xml`
- **Purpose:** Expected host decode output.
- **Important symbols/config:** `<model>Broadwell-v3</model>`, signature `6/79/1`, explicit advanced features.
- **Dependencies/integration:** Host baseline for guest model downgrade/selection.
- **Risks/study notes:** Minor model-version shifts (`v1/v3`) can invalidate strict fixture matching.

### `x86_64-cpuid-Xeon-E5-2623-v4-json.xml`
- **Purpose:** Expected JSON-path guest CPU XML.
- **Important symbols/config:** Model `Broadwell-IBRS`; focused required subset including `hypervisor`.
- **Dependencies/integration:** Ensures JSON parser produces stable minimal exact CPU request.
- **Risks/study notes:** Minimal set may miss nuanced host-only capabilities by design.

### `x86_64-cpuid-Xeon-E5-2623-v4.json`
- **Purpose:** JSON expansion/definitions for Broadwell E5-2623 v4.
- **Important symbols/config:** `model=79`, `rtm=true`, `hle=true`, security feature booleans, large definitions matrix.
- **Dependencies/integration:** Basis for `-json.xml` and compatibility-unavailable checks.
- **Risks/study notes:** Some unavailable-feature lists include duplicates; parsers should be idempotent.

### `x86_64-cpuid-Xeon-E5-2623-v4.sig`
- **Purpose:** Signature fixture.
- **Important symbols/config:** `0406f1`, family 6/model 79/stepping 1.
- **Dependencies/integration:** Confirms Broadwell generation mapping.
- **Risks/study notes:** Must stay consistent with `.xml` leaf `eax` signature bits.

### `x86_64-cpuid-Xeon-E5-2623-v4.xml`
- **Purpose:** Raw CPUID capture for E5-2623 v4.
- **Important symbols/config:** Includes RDT (`0x0f`, `0x10`) and PT (`0x14`) leaf presence details.
- **Dependencies/integration:** Source for host model/features and guest derivation.
- **Risks/study notes:** RDT/PT leaf handling differs across hypervisors and QEMU machine types.

### `x86_64-cpuid-Xeon-E5-2630-v3-disabled.xml`
- **Purpose:** Disabled mask fixture for Haswell-v2 class.
- **Important symbols/config:** Leaves `0x1`, `0x6`, `0x7`, `0x80000007`.
- **Dependencies/integration:** Paired with enabled data for feature delta tests.
- **Risks/study notes:** `0x6` presence here but not always in peers checks leaf-conditional logic.

### `x86_64-cpuid-Xeon-E5-2630-v3-enabled.xml`
- **Purpose:** Enabled feature mask for E5-2630 v3.
- **Important symbols/config:** Leaves `0x1`, `0x7`, `0xd:1`, `0x80000001`.
- **Dependencies/integration:** Supports expected guest `Haswell-noTSX`.
- **Risks/study notes:** XSAVE enable bits must map correctly to `xsaveopt` feature requirements.

### `x86_64-cpuid-Xeon-E5-2630-v3-guest.xml`
- **Purpose:** Guest CPU expectation for this v3 host.
- **Important symbols/config:** `Haswell-noTSX` + large `require` set including `invtsc`.
- **Dependencies/integration:** Verifies libvirt model fallback and feature requirement assembly.
- **Risks/study notes:** `noTSX` selection must remain stable when TSX bits are absent/masked.

### `x86_64-cpuid-Xeon-E5-2630-v3-host.xml`
- **Purpose:** Host decode expected output.
- **Important symbols/config:** `Haswell-v2`, signature `6/63/2`, explicit features list.
- **Dependencies/integration:** Compared with raw CPUID and used for guest derivation.
- **Risks/study notes:** Signature same as other v3 SKUs; differentiation relies on full features.

### `x86_64-cpuid-Xeon-E5-2630-v3-json.xml`
- **Purpose:** JSON-path expected guest XML.
- **Important symbols/config:** Minimal exact model `Haswell-noTSX` with key required features.
- **Dependencies/integration:** Checks JSON parser path against canonical expectation.
- **Risks/study notes:** Excludes some host.xml features intentionally; don’t treat as full superset.

### `x86_64-cpuid-Xeon-E5-2630-v3.json`
- **Purpose:** Model-expansion fixture for E5-2630 v3.
- **Important symbols/config:** Haswell-like booleans; notable `vmx=true` here, `xsaveopt=true`, `abm=true`.
- **Dependencies/integration:** Backing data for `-json.xml` generation checks.
- **Risks/study notes:** Inconsistencies vs sibling fixtures (e.g., `arat` false) are test-relevant edge cases.

### `x86_64-cpuid-Xeon-E5-2630-v3.sig`
- **Purpose:** Signature file.
- **Important symbols/config:** `0306f2`, family 6/model 63/stepping 2.
- **Dependencies/integration:** Used in quick CPU-ID sanity checks.
- **Risks/study notes:** Same signature shared by multiple E5 v3 fixtures; context matters.

### `x86_64-cpuid-Xeon-E5-2630-v3.xml`
- **Purpose:** Raw CPUID input snapshot for E5-2630 v3.
- **Important symbols/config:** Haswell leaf set incl. `0x0f` RDT monitoring values.
- **Dependencies/integration:** Feeds host/guest/json expectation fixtures.
- **Risks/study notes:** Topology leaves (`0x0b`) differ across SKUs; parser must not hardcode counts.

### `x86_64-cpuid-Xeon-E5-2630-v4-disabled.xml`
- **Purpose:** Disabled mask for Broadwell E5-2630 v4.
- **Important symbols/config:** Leaves `0x1`, `0x7`, `0x0f:1`, `0x80000007`.
- **Dependencies/integration:** Complements enabled mask for effective feature calculations.
- **Risks/study notes:** Disabled RDT bits can silently affect `mbm_*`/CMT exposure tests.

### `x86_64-cpuid-Xeon-E5-2630-v4-enabled.xml`
- **Purpose:** Enabled feature mask for Broadwell v4 path.
- **Important symbols/config:** Leaves `0x1`, `0x6`, `0x7`, `0xd:1`, `0x80000001`.
- **Dependencies/integration:** Supports expected model `Broadwell`.
- **Risks/study notes:** Security-feature defaults vary by QEMU build/microcode.

### `x86_64-cpuid-Xeon-E5-2630-v4-guest.xml`
- **Purpose:** Guest CPU expectation.
- **Important symbols/config:** `Broadwell` + required set including `intel-pt`, `mbm_total/local`, `invtsc`.
- **Dependencies/integration:** End-state assertion for translation pipeline.
- **Risks/study notes:** PT/RDT features are frequently conditional; brittle across environments.

### `x86_64-cpuid-Xeon-E5-2630-v4-host.xml`
- **Purpose:** Host CPU expected decode.
- **Important symbols/config:** `Broadwell-v1`, signature `6/79/1`.
- **Dependencies/integration:** Input to guest-model selection and feature pruning.
- **Risks/study notes:** Host model version differs from 2623-v4 (`v3`), useful for regression coverage.

### `x86_64-cpuid-Xeon-E5-2630-v4-json.xml`
- **Purpose:** JSON-path guest XML expectation.
- **Important symbols/config:** Minimal `Broadwell` feature requirements including `hypervisor`.
- **Dependencies/integration:** Validates JSON-to-libvirt conversion output.
- **Risks/study notes:** Absence of many host features is intentional minimal policy.

### `x86_64-cpuid-Xeon-E5-2630-v4.json`
- **Purpose:** JSON expansion fixture for E5-2630 v4.
- **Important symbols/config:** `model=79`, `rtm=true`, `spec-ctrl=false`, extensive definitions with `-IBRS` variants.
- **Dependencies/integration:** Feeds JSON-path expected XML and model definitions checks.
- **Risks/study notes:** Mixed naming (`arch-facilities`, `host-phys-bits`) and aliasing can break strict parsers.

### `x86_64-cpuid-Xeon-E5-2630-v4.sig`
- **Purpose:** Signature shorthand.
- **Important symbols/config:** `0406f1`, family 6/model 79/stepping 1.
- **Dependencies/integration:** Confirms Broadwell-v4 dataset identity.
- **Risks/study notes:** Ensure alignment with host.xml signature.

### `x86_64-cpuid-Xeon-E5-2630-v4.xml`
- **Purpose:** Raw CPUID snapshot for E5-2630 v4.
- **Important symbols/config:** Includes RDT leaves (`0x0f`,`0x10`) and topology-specific values.
- **Dependencies/integration:** Source input for all derived fixtures.
- **Risks/study notes:** Variable `0x04` cache descriptors across SKUs can expose decode assumptions.

### `x86_64-cpuid-Xeon-E5-2650-disabled.xml`
- **Purpose:** Disabled mask for older SandyBridge-IBRS mapping.
- **Important symbols/config:** Leaves `0x1`, `0x7`, `0x80000007`; notable `edx=0x10000000` in leaf `0x7`.
- **Dependencies/integration:** Paired with enabled mask for legacy E5-2650 coverage.
- **Risks/study notes:** Pre-Haswell feature baselines differ sharply; avoid reusing newer assumptions.

### `x86_64-cpuid-Xeon-E5-2650-enabled.xml`
- **Purpose:** Enabled feature mask for E5-2650 generation.
- **Important symbols/config:** Leaves `0x1`, `0x6`, `0x7`, `0xd:1`, `0x80000001`.
- **Dependencies/integration:** Supports guest model `SandyBridge-IBRS`.
- **Risks/study notes:** Security bits (`stibp`, `ssbd`) on old models are policy-driven and fragile.

### `x86_64-cpuid-Xeon-E5-2650-guest.xml`
- **Purpose:** Expected guest CPU config for Sandy Bridge class host.
- **Important symbols/config:** `SandyBridge-IBRS`, includes `pcid`, `stibp`, `flush-l1d`, `ssbd`, `invtsc`.
- **Dependencies/integration:** Verifies libvirt can synthesize hardened legacy-compatible profile.
- **Risks/study notes:** Hardening features may be unavailable on real silicon without microcode/QEMU emulation.

### `x86_64-cpuid-Xeon-E5-2650-host.xml`
- **Purpose:** Host decode expectation.
- **Important symbols/config:** `SandyBridge-v2`, signature `6/45/7`, includes hardening features.
- **Dependencies/integration:** Baseline for selecting `SandyBridge-IBRS` guest model.
- **Risks/study notes:** Model string + security features can drift with libvirt CPU map updates.

### `x86_64-cpuid-Xeon-E5-2650-json.xml`
- **Purpose:** JSON-path expected guest output.
- **Important symbols/config:** Minimal required set with `pcid`, `stibp`, `ssbd`, `hypervisor`.
- **Dependencies/integration:** Ensures JSON-derived policy matches expected exact model.
- **Risks/study notes:** Omits `flush-l1d`; highlights deliberate minimality of JSON test path.

### `x86_64-cpuid-Xeon-E5-2650-v3-disabled.xml`
- **Purpose:** Disabled mask for E5-2650 v3/Haswell-noTSX path.
- **Important symbols/config:** Leaves `0x1`, `0x6`, `0x7`, `0xd:1`, `0x80000007`.
- **Dependencies/integration:** Used with enabled file to validate v3 delta logic.
- **Risks/study notes:** Presence of `0xd:1` in disabled set tests overlap/merge handling.

### `x86_64-cpuid-Xeon-E5-2650-v3-enabled.xml`
- **Purpose:** Enabled mask for v3 fixture.
- **Important symbols/config:** Leaves `0x1`, `0x7`, `0x80000001`.
- **Dependencies/integration:** Drives expected `Haswell-noTSX` guest requirements.
- **Risks/study notes:** Missing `0x6`/`0xd` here vs peers stresses optional-leaf logic.

### `x86_64-cpuid-Xeon-E5-2650-v3-guest.xml`
- **Purpose:** Guest expectation for E5-2650 v3.
- **Important symbols/config:** `Haswell-noTSX` + broad required Haswell-era feature set.
- **Dependencies/integration:** Cross-validates with host and JSON fixtures.
- **Risks/study notes:** TSX-disabled model choice must stay consistent despite shared family/model.

### `x86_64-cpuid-Xeon-E5-2650-v3-host.xml`
- **Purpose:** Host decode expected result.
- **Important symbols/config:** `Haswell-v2`, signature `6/63/2`.
- **Dependencies/integration:** Baseline for guest model pruning.
- **Risks/study notes:** Same signature as other Haswell-v3 datasets; feature vectors must distinguish.

### `x86_64-cpuid-Xeon-E5-2650-v3-json.xml`
- **Purpose:** JSON-path expected guest XML.
- **Important symbols/config:** Requires `vmx`, `f16c`, `rdrand`, `hypervisor`, `abm`, `pdpe1gb`.
- **Dependencies/integration:** Tests JSON minimal-feature extraction.
- **Risks/study notes:** Short required list can miss host-specific deltas intentionally.

### `x86_64-cpuid-Xeon-E5-2650-v3.json`
- **Purpose:** JSON model-expansion fixture for E5-2650 v3.
- **Important symbols/config:** `model=63`, `vmx=true`, `xsaveopt=false`, `tsc_adjust=false` in this capture.
- **Dependencies/integration:** Inputs JSON-path expected output and internal feature normalization tests.
- **Risks/study notes:** Counterintuitive booleans (e.g., `xsave` true but `xsaveopt` false) are valuable edge cases.

### `x86_64-cpuid-Xeon-E5-2650-v3.sig`
- **Purpose:** Signature stub.
- **Important symbols/config:** `0306f2`, family 6/model 63/stepping 2.
- **Dependencies/integration:** Fast identity check against raw CPUID.
- **Risks/study notes:** Duplicate among several fixtures; avoid over-relying on signature only.

### `x86_64-cpuid-Xeon-E5-2650-v3.xml`
- **Purpose:** Raw CPUID snapshot for E5-2650 v3.
- **Important symbols/config:** Haswell leaves with RDT monitoring values and topology.
- **Dependencies/integration:** Source for host/guest/json derived fixtures.
- **Risks/study notes:** Subtle cache/topology value differences provide good parser robustness coverage.

### `x86_64-cpuid-Xeon-E5-2650-v4-disabled.xml`
- **Purpose:** Disabled bitmap for Broadwell E5-2650 v4.
- **Important symbols/config:** Leaves `0x1`, `0x7`, `0x0f:1`, `0x80000007`.
- **Dependencies/integration:** Combined with enabled file for effective feature derivation.
- **Risks/study notes:** Similar to other v4 fixtures; copy/paste drift is a practical risk.

### `x86_64-cpuid-Xeon-E5-2650-v4-enabled.xml`
- **Purpose:** Enabled mask for v4 fixture.
- **Important symbols/config:** Leaves `0x1`, `0x6`, `0x7`, `0xd:1`, `0x80000001`.
- **Dependencies/integration:** Supports expected `Broadwell` guest XML.
- **Risks/study notes:** Keep aligned with host model version assumptions (`Broadwell-v1` here).

### `x86_64-cpuid-Xeon-E5-2650-v4-guest.xml`
- **Purpose:** Expected guest CPU for v4 host.
- **Important symbols/config:** `Broadwell`, includes `intel-pt`, `mbm_*`, `invtsc`.
- **Dependencies/integration:** Output assertion for CPU translation pipeline.
- **Risks/study notes:** Feature set intersects RDT/PT and can vary with QEMU capabilities.

### `x86_64-cpuid-Xeon-E5-2650-v4-host.xml`
- **Purpose:** Host decode expected output.
- **Important symbols/config:** `Broadwell-v1`, signature `6/79/1`.
- **Dependencies/integration:** Host basis for guest model and feature requirements.
- **Risks/study notes:** Versioned model naming (`v1`) is fragile across CPU map updates.

### `x86_64-cpuid-Xeon-E5-2650-v4-json.xml`
- **Purpose:** JSON-path guest expectation.
- **Important symbols/config:** Minimal `Broadwell` required features (`f16c`, `rdrand`, `tsc_adjust`, etc.).
- **Dependencies/integration:** Validates JSON parsing/output normalization.
- **Risks/study notes:** This path intentionally does not mirror full host feature list.

### `x86_64-cpuid-Xeon-E5-2650-v4.json`
- **Purpose:** JSON expansion fixture for E5-2650 v4.
- **Important symbols/config:** `model=79`, `rtm=true`, `rdseed=true`, broad `definitions` matrix.
- **Dependencies/integration:** Used to build/verify JSON-derived guest CPU and compatibility lists.
- **Risks/study notes:** Large definitions payload may change between QEMU versions, causing noisy fixture churn.

### `x86_64-cpuid-Xeon-E5-2650-v4.sig`
- **Purpose:** Signature fixture for v4.
- **Important symbols/config:** `0406f1`, family 6/model 79/stepping 1.
- **Dependencies/integration:** Consistency check for Broadwell dataset grouping.
- **Risks/study notes:** Must align with host.xml and raw leaf `eax`.

### `x86_64-cpuid-Xeon-E5-2650-v4.xml`
- **Purpose:** Raw CPUID data for E5-2650 v4.
- **Important symbols/config:** Rich leaf coverage including RDT (`0x0f`,`0x10`) and extended leaves.
- **Dependencies/integration:** Ground truth for all companion fixtures.
- **Risks/study notes:** RDT counters (`ebx/ecx/edx`) can vary per platform; fixture locks expected decode.

### `x86_64-cpuid-Xeon-E5-2650.json`
- **Purpose:** Legacy Sandy Bridge E5-2650 JSON expansion + model definitions fixture.
- **Important symbols/config:** `model=45`, many older-feature booleans (`avx2=false`, `f16c=false`, `invpcid=false`) plus long `definitions` with extensive unavailable lists.
- **Dependencies/integration:** Backs `SandyBridge-IBRS` JSON-path expectations and old-model compatibility checks.
- **Risks/study notes:** Older baseline amplifies parser assumptions about absent modern leaves/features.

### `x86_64-cpuid-Xeon-E5-2650.sig`
- **Purpose:** Signature shorthand for legacy E5-2650.
- **Important symbols/config:** `0206d7`, family 6/model 45/stepping 7.
- **Dependencies/integration:** Confirms Sandy Bridge generation in tests.
- **Risks/study notes:** Distinguishes from Haswell/Broadwell E5 families in same suite.

### `x86_64-cpuid-Xeon-E5-2650.xml`
- **Purpose:** Raw CPUID capture for legacy E5-2650.
- **Important symbols/config:** Lower max standard leaf (`0x0d`), no modern feature leaves beyond basics.
- **Dependencies/integration:** Input for host/guest/json fixtures around SandyBridge-IBRS behavior.
- **Risks/study notes:** Old microarchitecture traits (no AVX2/BMI/F16C) are key negative-test coverage.

### `x86_64-cpuid-Xeon-E7-4820-disabled.xml`
- **Purpose:** Disabled bitmap fixture for Westmere E7-4820.
- **Important symbols/config:** Leaves `0x1`, `0x6`, `0x80000007`.
- **Dependencies/integration:** Paired with enabled mask in Westmere translation tests.
- **Risks/study notes:** Older platform with fewer leaves; parser must tolerate sparse masks.

### `x86_64-cpuid-Xeon-E7-4820-enabled.xml`
- **Purpose:** Enabled mask for E7-4820 dataset.
- **Important symbols/config:** Leaves `0x1`, `0x7`, `0x80000001`.
- **Dependencies/integration:** Drives expected `Westmere` guest requirements.
- **Risks/study notes:** Leaf `0x7` presence despite old model is emulation/policy-dependent.

### `x86_64-cpuid-Xeon-E7-4820-guest.xml`
- **Purpose:** Expected guest CPU for Westmere-class host.
- **Important symbols/config:** `Westmere` model; requires `pclmuldq`, `pcid`, `x2apic`, `rdtscp`, `invtsc`.
- **Dependencies/integration:** Tests legacy model mapping with selected modernized flags.
- **Risks/study notes:** Some required features may depend on virtualization exposure, not bare hardware.

### `x86_64-cpuid-Xeon-E7-4820-host.xml`
- **Purpose:** Host decode expected output.
- **Important symbols/config:** `Westmere-v1`, signature `6/47/2`.
- **Dependencies/integration:** Baseline for deriving matching guest config.
- **Risks/study notes:** Westmere model aliases (`v1`, `IBRS`) can shift across CPU maps.

### `x86_64-cpuid-Xeon-E7-4820-json.xml`
- **Purpose:** JSON-path expected guest XML.
- **Important symbols/config:** Minimal set includes `pclmuldq`, `pcid`, `x2apic`, `tsc-deadline`, `rdtscp`.
- **Dependencies/integration:** Verifies JSON parser path for Westmere fixtures.
- **Risks/study notes:** `tsc-deadline` + `tsc_adjust` expectations are sensitive to policy decisions.

### `x86_64-cpuid-Xeon-E7-4820.json`
- **Purpose:** JSON expansion fixture for E7-4820.
- **Important symbols/config:** `model=47`, many modern flags false (`avx*`, `f16c`, `rdrand`), `pcid=true`, `x2apic=true`.
- **Dependencies/integration:** Supports Westmere JSON-path expected outputs.
- **Risks/study notes:** Good negative-control dataset for modern feature gating.

### `x86_64-cpuid-Xeon-E7-4820.sig`
- **Purpose:** Signature file.
- **Important symbols/config:** `0206f2`, family 6/model 47/stepping 2.
- **Dependencies/integration:** Aligns with Westmere host classification.
- **Risks/study notes:** Shared with E7-4830; feature matrix distinguishes SKUs.

### `x86_64-cpuid-Xeon-E7-4820.xml`
- **Purpose:** Raw CPUID snapshot for E7-4820.
- **Important symbols/config:** Westmere-era leaf set, topology leaves present, extended brand string fields.
- **Dependencies/integration:** Source input for host/guest/json companions.
- **Risks/study notes:** Brand string spacing/format quirks can affect string-based tests.

### `x86_64-cpuid-Xeon-E7-4830-disabled.xml`
- **Purpose:** Disabled mask for E7-4830 fixture.
- **Important symbols/config:** Leaves `0x1` and `0x80000007` only.
- **Dependencies/integration:** Paired with enabled mask to test effective feature synthesis.
- **Risks/study notes:** Sparse mask intentionally stresses defaults for missing leaves.

### `x86_64-cpuid-Xeon-E7-4830-enabled.xml`
- **Purpose:** Enabled mask for E7-4830.
- **Important symbols/config:** Leaves `0x1`, `0x6`, `0x7`, `0x80000001`.
- **Dependencies/integration:** Used to derive expected Westmere guest config.
- **Risks/study notes:** Similarity to E7-4820 can hide accidental fixture mix-ups.

### `x86_64-cpuid-Xeon-E7-4830-guest.xml`
- **Purpose:** Expected guest definition.
- **Important symbols/config:** `Westmere` with required legacy enterprise features (`pcid`, `x2apic`, `rdtscp`, `invtsc`).
- **Dependencies/integration:** Output assertion from host+mask translation.
- **Risks/study notes:** Broad required list means strict failure on small decode differences.

### `x86_64-cpuid-Xeon-E7-4830-host.xml`
- **Purpose:** Host CPU decode expectation.
- **Important symbols/config:** `Westmere-v1`, signature `6/47/2`, same core feature list style as E7-4820.
- **Dependencies/integration:** Baseline for guest model rendering.
- **Risks/study notes:** Signature overlap increases reliance on detailed cpuid bits.

### `x86_64-cpuid-Xeon-E7-4830-json.xml`
- **Purpose:** JSON-path expected guest XML.
- **Important symbols/config:** Requires `pclmuldq`, `pcid`, `x2apic`, `tsc_adjust`, `pdpe1gb`, `rdtscp`.
- **Dependencies/integration:** Validates JSON feature extraction for Westmere set.
- **Risks/study notes:** Missing `invtsc` here (vs guest.xml) is intentional path difference to watch.

### `x86_64-cpuid-Xeon-E7-4830.json`
- **Purpose:** JSON expansion + definitions fixture for E7-4830.
- **Important symbols/config:** `model=47`, mostly pre-AVX feature baseline, large definitions with unavailable-feature catalogs.
- **Dependencies/integration:** Drives `-json.xml` expectation and CPU model compatibility tests.
- **Risks/study notes:** Definitions include many repeated/multi-era gaps; parser de-dup behavior matters.

### `x86_64-cpuid-Xeon-E7-4830.sig`
- **Purpose:** Signature shorthand.
- **Important symbols/config:** `0206f2`, family 6/model 47/stepping 2.
- **Dependencies/integration:** Consistency check for Westmere fixture cluster.
- **Risks/study notes:** Must be interpreted alongside CPUID leaves to separate sibling SKUs.

### `x86_64-cpuid-Xeon-E7-4830.xml`
- **Purpose:** Raw CPUID capture for E7-4830.
- **Important symbols/config:** Westmere leaf coverage; topology and cache descriptors differ from 4820.
- **Dependencies/integration:** Ground-truth input for host/guest/json fixtures.
- **Risks/study notes:** Core-count/topology leaf differences are key regression targets.

### `x86_64-cpuid-Xeon-E7-8890-v3-disabled.xml`
- **Purpose:** Disabled feature mask for Haswell-class E7 v3.
- **Important symbols/config:** Leaves `0x1`, `0x7`, `0x80000007`.
- **Dependencies/integration:** Combined with enabled mask for effective features.
- **Risks/study notes:** Similar shape to E5-v3 masks; ensure test case routing by filename not pattern only.

### `x86_64-cpuid-Xeon-E7-8890-v3-enabled.xml`
- **Purpose:** Enabled mask for E7-8890 v3.
- **Important symbols/config:** Leaves `0x1`, `0x6`, `0x7`, `0xd:1`, `0x80000001`.
- **Dependencies/integration:** Supports expected `Haswell` guest model.
- **Risks/study notes:** Presence of `0xd:1` should align with `xsave`/`osxsave` behavior downstream.

### `x86_64-cpuid-Xeon-E7-8890-v3-guest.xml`
- **Purpose:** Guest CPU expectation for E7-8890 v3.
- **Important symbols/config:** Model `Haswell` with large required set (`cmt`, `xsaveopt`, `invtsc`, etc.).
- **Dependencies/integration:** Output validation for host/mask decode path.
- **Risks/study notes:** Uses full `Haswell` (not `noTSX`) so TSX-related bits are implicitly important.

### `x86_64-cpuid-Xeon-E7-8890-v3-host.xml`
- **Purpose:** Expected host decode.
- **Important symbols/config:** `Haswell-v1`, signature `6/63/4`.
- **Dependencies/integration:** Host baseline for guest rendering.
- **Risks/study notes:** Stepping differs from common `63/2` fixtures; catches over-generalized mapping.

### `x86_64-cpuid-Xeon-E7-8890-v3-json.xml`
- **Purpose:** JSON-path guest XML expectation.
- **Important symbols/config:** Minimal required set around `Haswell` (`f16c`, `rdrand`, `hypervisor`, `tsc_adjust`, `abm`).
- **Dependencies/integration:** Ensures JSON model-expansion path produces stable exact config.
- **Risks/study notes:** No companion `.json/.sig/.xml` in this provided slice, so cross-file validation context is partial here.

