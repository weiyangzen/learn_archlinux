# Research: sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-5-5500U-with-Radeon-Graphics-disabled.xml

Source group: `group-029695-d92bcad3b907`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Hygon-C86-7185-32-core.json`
- **Purpose/role:** Captures QEMU `model-expansion` + `definitions` output for a Hygon host; used as a golden JSON fixture for CPU-model parsing and compatibility checks.
- **Key symbols/deps:** `vendor=HygonGenuine`, `family=24`, `model=0`, `stepping=1`, many `props` plus long `unavailable-features` matrices; depends on QEMU QMP CPU model schema stability.
- **Risks/study notes:** Duplicate aliases/feature spellings (`sse4_1`, `sse4.1`, `sse4-1`) and repeated unavailable entries can cause brittle diffs; treat as canonical expected output, not hand-normalized data.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Hygon-C86-7185-32-core.sig`
- **Purpose/role:** Minimal signature fixture for matching decoded family/model/stepping to the Hygon CPU test case.
- **Key symbols/deps:** Raw signature `900f01` and decoded `family 24 / model 0 / stepping 1`; depends on consistent CPUID signature decoding rules.
- **Risks/study notes:** Very compact but high-impact: any mismatch breaks host-model classification for this case.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Hygon-C86-7185-32-core.xml`
- **Purpose/role:** Raw CPUID/MSR snapshot for this Hygon processor, serving as input fixture for host CPU detection logic.
- **Key symbols/deps:** Vendor leaves identify `HygonGenuine`; includes standard and extended leaves (`0x0..0xd`, `0x80000000..0x8000001f`) and cache/topology leaves; depends on CPUID bit interpretation code.
- **Risks/study notes:** Dense bitfields are easy to misread; correlate with `.sig` and `.json` when investigating feature enable/disable differences.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ice-Lake-Server-disabled.xml`
- **Purpose/role:** Enumerates features QEMU suppresses for the Ice Lake Server test path.
- **Key symbols/deps:** Only a few leaves (`0x1`, `0x7`, `0xf`, `0x80000007`) with mask-style values; depends on QEMU feature filtering policy.
- **Risks/study notes:** Small fixture but semantically critical; disabled masks must stay aligned with corresponding `-enabled` and `-guest` expectations.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ice-Lake-Server-enabled.xml`
- **Purpose/role:** Enumerates features explicitly enabled by QEMU for this Intel model test.
- **Key symbols/deps:** Includes CPUID leaves plus `msr 0x10a` (speculation controls); depends on QEMU x86 CPU policy and MSR exposure behavior.
- **Risks/study notes:** Enabled/disabled split can drift across QEMU versions; this fixture is a regression guard for that drift.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ice-Lake-Server-guest.xml`
- **Purpose/role:** Expected libvirt guest CPU XML for exact-match custom Ice Lake Server CPU.
- **Key symbols/deps:** `model Icelake-Server`, `vendor Intel`, many `policy='require'` features (SGX, PT, mitigations, MBM, etc.); depends on libvirt CPU formatting/mapping logic.
- **Risks/study notes:** Long required-feature list is sensitive to naming and deprecation; useful reference for expected Intel server capability set in tests.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ice-Lake-Server-host.xml`
- **Purpose/role:** Expected normalized host CPU description derived from CPUID data.
- **Key symbols/deps:** `model Icelake-Server-v1`, signature `6/106/0`, feature list mirrors guest requirements; depends on libvirt CPU map resolution.
- **Risks/study notes:** Host vs guest divergence is intentional in some cases; compare both files when debugging model selection logic.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ice-Lake-Server-json.xml`
- **Purpose/role:** Expected XML generated from JSON/QMP-side expansion path for Ice Lake.
- **Key symbols/deps:** Requires hypervisor + mitigation features and explicitly disables `intel-pt`; depends on JSON->XML conversion behavior.
- **Risks/study notes:** Good canary for translation-path differences (raw CPUID path vs QMP path).

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ice-Lake-Server.json`
- **Purpose/role:** Full QMP expansion fixture for Ice Lake including per-model compatibility matrix.
- **Key symbols/deps:** `vendor=GenuineIntel`, `family=6`, `model=106`, many security/AVX512 props; large `definitions` list with unavailable features per named model.
- **Risks/study notes:** High churn risk due to QEMU model catalog evolution; duplicates in unavailable lists are expected fixture artifacts.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ice-Lake-Server.sig`
- **Purpose/role:** Signature anchor for Ice Lake Server case.
- **Key symbols/deps:** `0606a0`, decoded `family 6 / model 106 / stepping 0`.
- **Risks/study notes:** Tiny file but central for selecting the correct cpu-map baseline.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ice-Lake-Server.xml`
- **Purpose/role:** Raw full CPUID/MSR capture for Ice Lake Server.
- **Key symbols/deps:** Extensive modern Intel leaves (topology, PT, RDT, SGX-related spaces, XSAVE subleaves, `msr 0x10a`); depends on accurate CPUID leaf parser.
- **Risks/study notes:** Large leaf surface means parser regressions often show here first; use with `-enabled/-disabled` for differential debugging.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Opteron-1352-guest.xml`
- **Purpose/role:** Expected guest CPU XML for an AMD Opteron G3-era host mapped as `Opteron_G3`.
- **Key symbols/deps:** Requires legacy AMD virtualization/features (`cmp_legacy`, `cr8legacy`, `npt`, `lbrv`, `svm-lock`, `3dnow*`); depends on AMD feature-name mapping.
- **Risks/study notes:** Legacy feature flags (`3dnow`, `fxsr_opt`) are easy to mishandle in modern code paths.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Opteron-1352-host.xml`
- **Purpose/role:** Expected normalized host view for Opteron 1352 fixture.
- **Key symbols/deps:** `model Opteron_G3-v1`, signature `16/2/3`, same feature family as guest file.
- **Risks/study notes:** Acts as baseline for multiple near-identical Opteron fixtures; ensure consistent mapping reuse.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Opteron-1352.sig`
- **Purpose/role:** Signature mapping for Opteron 1352 case.
- **Key symbols/deps:** `100f23` => `family 16, model 2, stepping 3`.
- **Risks/study notes:** Shared signature with other Opteron variants means ancillary feature data is needed for full differentiation.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Opteron-1352.xml`
- **Purpose/role:** Raw CPUID capture for Quad-Core Opteron 1352.
- **Key symbols/deps:** `AuthenticAMD` vendor leaves, extended AMD leaves through `0x8000001a`, legacy cache/TLB descriptors.
- **Risks/study notes:** Similar to Opteron-2350 fixture; useful for checking CPU brand-string and small bitfield deltas.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Opteron-2350-disabled.xml`
- **Purpose/role:** Disabled-by-QEMU mask set for Opteron 2350 path.
- **Key symbols/deps:** Focused on leaf `0x1`, `0x80000001`, power leaf `0x80000007`, SVM leaf `0x8000000a`.
- **Risks/study notes:** Central to validating how much legacy AMD capability is intentionally hidden.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Opteron-2350-enabled.xml`
- **Purpose/role:** Enabled feature masks for Opteron 2350 QEMU-exposed guest CPU.
- **Key symbols/deps:** Hypervisor-visible feature bits in main and AMD extended leaves.
- **Risks/study notes:** Must be interpreted together with `-disabled`; alone it is incomplete by design.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Opteron-2350-guest.xml`
- **Purpose/role:** Expected guest XML mapped to `Opteron_G3` for this host class.
- **Key symbols/deps:** Requires AMD G3 capabilities including `invtsc`, `npt`, `svm-lock`, legacy multimedia flags.
- **Risks/study notes:** Feature naming variants (`fxsr_opt` vs `fxsr-opt`) can cause fragile comparisons.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Opteron-2350-host.xml`
- **Purpose/role:** Expected host model output for Opteron 2350 fixture.
- **Key symbols/deps:** `Opteron_G3-v1`, signature `16/2/3`; mirrors guest required set.
- **Risks/study notes:** This and 1352 host fixtures are nearly identical; differences mostly come from raw CPUID input and JSON translation tests.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Opteron-2350-json.xml`
- **Purpose/role:** JSON-path expected guest XML for this Opteron case.
- **Key symbols/deps:** Adds virtualized requirements (`x2apic`, `tsc-deadline`, `hypervisor`) and disables `rdtscp`/`monitor`.
- **Risks/study notes:** Demonstrates policy overrides independent of bare-metal capability.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Opteron-2350.json`
- **Purpose/role:** QMP model-expansion snapshot for Opteron 2350.
- **Key symbols/deps:** `vendor AuthenticAMD`, `family 16`, `model 2`; large boolean property map.
- **Risks/study notes:** Older CPU profile with many false modern flags is useful for backward-compat parser coverage.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Opteron-2350.sig`
- **Purpose/role:** Signature fixture for Opteron 2350.
- **Key symbols/deps:** `100f23` decoded to `16/2/3`.
- **Risks/study notes:** Same signature as Opteron 1352; must rely on full fixtures for nuanced behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Opteron-2350.xml`
- **Purpose/role:** Raw CPUID snapshot for Opteron 2350.
- **Key symbols/deps:** Similar AMD leaf coverage to 1352 with brand-string variation (`Processor 2350`).
- **Risks/study notes:** Good pairwise diff target with 1352 to isolate model-string and minor feature-bit differences.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Opteron-6234-disabled.xml`
- **Purpose/role:** Disabled feature masks for Opteron 6234 (Bulldozer-era G4) under QEMU.
- **Key symbols/deps:** Includes suppressed bits in standard + extended + SVM leaves.
- **Risks/study notes:** Important for validating virtualization feature gating (`vmcb`, `tsc-scale`, etc.).

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Opteron-6234-enabled.xml`
- **Purpose/role:** Enabled features for the same 6234 virtualization profile.
- **Key symbols/deps:** Includes `0x6/0x7` modern-enough bits and AMD extended masks.
- **Risks/study notes:** Combined with disabled fixture to reproduce exact exposed CPU contract.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Opteron-6234-guest.xml`
- **Purpose/role:** Expected guest XML for `Opteron_G4`, with a broad AMD virtualization feature set.
- **Key symbols/deps:** Requires `nrip-save`, `tsc-scale`, `vmcb-clean`, `flushbyasid`, `decodeassists`, `pause-filter`, `pfthreshold`.
- **Risks/study notes:** Dense AMD-V feature list is a regression hotspot when feature names change upstream.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Opteron-6234-host.xml`
- **Purpose/role:** Normalized host CPU output for Opteron 6234.
- **Key symbols/deps:** `Opteron_G4-v1`, signature `21/1/2`, feature list aligns with guest expectations.
- **Risks/study notes:** Host file asserts mapping to G4 baseline; mapping errors show here before guest XML diffs.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Opteron-6234-json.xml`
- **Purpose/role:** JSON-path expected guest XML with explicit policy tweaks.
- **Key symbols/deps:** Requires virtualized timer/hypervisor bits and disables `svm` + `rdtscp`.
- **Risks/study notes:** Shows that translated JSON model may intentionally differ from raw host-derived capability set.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Opteron-6234.json`
- **Purpose/role:** QMP expansion fixture for Opteron 6234.
- **Key symbols/deps:** `family 21 / model 1`, includes `xop`/`fma4` true, many modern bits false; reflects mid-generation AMD profile.
- **Risks/study notes:** Good for testing mixed-era feature decoding (SSE4.x + AMD-specific virtualization capabilities).

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Opteron-6234.sig`
- **Purpose/role:** Signature fixture for Opteron 6234.
- **Key symbols/deps:** `600f12` => `family 21, model 1, stepping 2`.
- **Risks/study notes:** Shared with Opteron 6282; full CPUID data distinguishes SKU/topology specifics.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Opteron-6234.xml`
- **Purpose/role:** Raw CPUID snapshot for Opteron 6234.
- **Key symbols/deps:** Broad AMD extended leaves up to `0x8000001e`, includes topology/cache and SVM capability leaf `0x8000000a`.
- **Risks/study notes:** Compare against 6282 raw file to understand intra-family differences without signature changes.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Opteron-6282-guest.xml`
- **Purpose/role:** Expected guest XML for another `Opteron_G4` sample.
- **Key symbols/deps:** Same required feature set as 6234 guest, emphasizing G4 baseline stability.
- **Risks/study notes:** Intentional near-duplication validates consistency across different SKUs of same family model.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Opteron-6282-host.xml`
- **Purpose/role:** Host normalization fixture for Opteron 6282.
- **Key symbols/deps:** `Opteron_G4-v1`, signature `21/1/2`, same named features as 6234 host.
- **Risks/study notes:** Pairwise diff with 6234 host should be minimal; large diffs indicate mapping regression.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Opteron-6282.sig`
- **Purpose/role:** Signature for Opteron 6282 case.
- **Key symbols/deps:** `600f12` (`21/1/2`).
- **Risks/study notes:** Non-unique signature reinforces need to use full fixtures for model determination tests.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Opteron-6282.xml`
- **Purpose/role:** Raw CPUID input for Opteron 6282 SE.
- **Key symbols/deps:** Similar structure to 6234 with different brand string and select topology/cache fields.
- **Risks/study notes:** Useful to ensure brand-string parsing does not affect feature-derived model mapping.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Pentium-P6100-guest.xml`
- **Purpose/role:** Guest XML expectation for a Pentium P6100, mapped with `Westmere` model but with explicit disables.
- **Key symbols/deps:** Requires legacy Intel flags; explicitly disables `sse4.1`, `sse4.2`, `aes`.
- **Risks/study notes:** Demonstrates model fallback plus feature subtraction; important for non-exact marketing/model-name mapping behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Pentium-P6100-host.xml`
- **Purpose/role:** Expected host normalization for P6100 to `core2duo-v1`.
- **Key symbols/deps:** Signature `6/37/5` and moderate Intel feature set (`cx16`, `pcid`, `rdtscp`, `invtsc`).
- **Risks/study notes:** Host model being older than guest requested baseline illustrates compatibility/up-level modeling logic.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Pentium-P6100.sig`
- **Purpose/role:** Signature fixture for Pentium P6100.
- **Key symbols/deps:** `020655` => `family 6, model 37, stepping 5`.
- **Risks/study notes:** Helps test Intel signature decoding across pre-AVX generations.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Pentium-P6100.xml`
- **Purpose/role:** Raw CPUID dump for Pentium P6100 host.
- **Key symbols/deps:** Intel vendor leaves, classic deterministic cache leaves, limited extended feature set.
- **Risks/study notes:** Valuable legacy Intel fixture for verifying behavior when many modern bits are absent.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Phenom-B95-disabled.xml`
- **Purpose/role:** QEMU-disabled bit masks for Phenom B95 scenario.
- **Key symbols/deps:** Suppressed bits in base/extended leaves and SVM leaf.
- **Risks/study notes:** Complements enabled fixture to enforce exact exposed-CPU contract.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Phenom-B95-enabled.xml`
- **Purpose/role:** QEMU-enabled feature masks for Phenom B95 path.
- **Key symbols/deps:** Main and extended feature masks plus SVM capability exposure.
- **Risks/study notes:** Small mask changes can shift selected CPU baseline in tests.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Phenom-B95-guest.xml`
- **Purpose/role:** Expected guest XML for Phenom B95 mapped to `Opteron_G3`, with one explicit disable.
- **Key symbols/deps:** Requires many AMD legacy/virt features and `policy='disable' name='nx'`.
- **Risks/study notes:** The forced NX disable is unusual and is a likely regression tripwire.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Phenom-B95-host.xml`
- **Purpose/role:** Host normalization for Phenom B95, mapped to `athlon-v1`.
- **Key symbols/deps:** Signature `16/4/2`, includes `svm`, `sse4a`, `misalignsse`, `npt`, `nrip-save`.
- **Risks/study notes:** Highlights that host mapping may choose older named model despite richer raw features.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Phenom-B95-json.xml`
- **Purpose/role:** JSON-path expected guest XML for this Phenom fixture.
- **Key symbols/deps:** `model athlon` plus required virtualized flags (`x2apic`, `hypervisor`) and AMD legacy set.
- **Risks/study notes:** Good check for alias handling (`athlon` vs `athlon-v1`) in translation paths.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Phenom-B95.json`
- **Purpose/role:** QMP expansion fixture for Phenom B95.
- **Key symbols/deps:** `family 16`, `model 4`, `nx=false`, `xd=false`, many modern features absent, legacy AMD flags present.
- **Risks/study notes:** Security-bit states (`nx`) are particularly sensitive in policy/migration checks.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Phenom-B95.sig`
- **Purpose/role:** Signature file for Phenom B95.
- **Key symbols/deps:** `100f42` => `family 16, model 4, stepping 2`.
- **Risks/study notes:** Distinguishes it from other family 16 samples with different model IDs.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Phenom-B95.xml`
- **Purpose/role:** Raw CPUID snapshot for AMD Phenom II X4 B95.
- **Key symbols/deps:** Extended AMD leaves to `0x8000001b`; includes brand string and virtualization capability leaf.
- **Risks/study notes:** Useful for tracing why host mapping lands on `athlon-v1` and why NX may be disabled in expected guest config.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-5-5500U-with-Radeon-Graphics-disabled.xml`
- **Purpose/role:** Disabled-by-QEMU mask fixture for Zen2-class mobile Ryzen profile.
- **Key symbols/deps:** Masks include base, leaf 7, RDT leaf, extended security/SVM leaves.
- **Risks/study notes:** Security/virtualization masks (`0x8000000a`, `0x80000007`) are high-value regression points.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-5-5500U-with-Radeon-Graphics-enabled.xml`
- **Purpose/role:** Enabled features for same Ryzen 5500U virtual CPU exposure.
- **Key symbols/deps:** Includes modern bits + `msr 0x10a=0x69` mitigation state.
- **Risks/study notes:** MSR expectations can break across hypervisor versions; keep aligned with guest/json fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-5-5500U-with-Radeon-Graphics-guest.xml`
- **Purpose/role:** Expected guest XML mapped to `EPYC-Rome` with broad AMD virtualization/security requirements.
- **Key symbols/deps:** Requires features like `ibrs`, `amd-ssbd`, `rdctl-no`, `skip-l1dfl-vmentry`, `mds-no`, `pschange-mc-no`, `avic`, `vgif`.
- **Risks/study notes:** Several required names are hypervisor-policy dependent; this fixture is a strong integration regression test.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-5-5500U-with-Radeon-Graphics-host.xml`
- **Purpose/role:** Host normalization output for Ryzen 5500U, mapped to `EPYC-Rome-v5`.
- **Key symbols/deps:** Signature `23/104/1`, includes a subset of the guest-required list.
- **Risks/study notes:** Host list is intentionally narrower than guest in places; avoid assuming strict one-to-one feature parity.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-5-5500U-with-Radeon-Graphics-json.xml`
- **Purpose/role:** JSON-path expected custom CPU XML for Ryzen 5500U.
- **Key symbols/deps:** Emphasizes virtualization/security features (`spec-ctrl`, `stibp`, `arch-capabilities`, `virt-ssbd`, `svme-addr-chk`).
- **Risks/study notes:** Clear example where JSON-derived policy requirements include mitigation knobs not obvious from plain host snapshot.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-5-5500U-with-Radeon-Graphics.json`
- **Purpose/role:** Large modern QMP expansion fixture plus full model definitions table.
- **Key symbols/deps:** `family 23/model 104`, many Hyper-V/KVM flags, mitigation bits, and huge definitions catalog with deprecation markers.
- **Risks/study notes:** Very high churn file; use targeted key checks (vendor/signature/security bits/model alias behavior) instead of whole-file mental diffing.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-5-5500U-with-Radeon-Graphics.sig`
- **Purpose/role:** Signature identifier for Ryzen 5500U fixture.
- **Key symbols/deps:** `860f81` => `family 23, model 104, stepping 1`.
- **Risks/study notes:** Signature ties this mobile CPU to server-like EPYC model mapping in tests, which is intentional.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-5-5500U-with-Radeon-Graphics.xml`
- **Purpose/role:** Raw CPUID/MSR snapshot for Ryzen 5500U.
- **Key symbols/deps:** Broad standard/extended leaf coverage up to `0x80000020`, includes `msr 0xcf` and `0x10a`.
- **Risks/study notes:** Rich leaf coverage makes this a strong parser stress fixture, especially for AMD SEV/SVM/security-related leaves.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-7-1800X-Eight-Core-disabled.xml`
- **Purpose/role:** Disabled feature masks for first-gen Ryzen 1800X scenario.
- **Key symbols/deps:** Suppresses selected base/extended/SVM bits, including `0x80000008` mask differences.
- **Risks/study notes:** Older Zen generation; mask expectations differ from Ryzen 3000/5000 fixtures and should not be conflated.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-7-1800X-Eight-Core-enabled.xml`
- **Purpose/role:** Enabled masks for Ryzen 1800X virtual CPU contract.
- **Key symbols/deps:** Enables baseline virtualization and ISA flags through key leaves.
- **Risks/study notes:** `xsave` subleaf mask differences are subtle but important for guest capability negotiation.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-7-1800X-Eight-Core-guest.xml`
- **Purpose/role:** Expected guest XML mapped to `EPYC`, requiring AMD virtualization block plus `xsaves`.
- **Key symbols/deps:** Requires `clzero`, `xsaveerptr`, `npt`, `nrip-save`, `tsc-scale`, `avic`, `vgif`.
- **Risks/study notes:** Good fixture for EPYC-v1-era mapping and virtualization capability requirements.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-7-1800X-Eight-Core-host.xml`
- **Purpose/role:** Host normalization fixture for Ryzen 1800X (`EPYC-v1`).
- **Key symbols/deps:** Signature `23/1/1` and feature set aligned with early Zen virtualization capabilities.
- **Risks/study notes:** Serves as generation baseline against newer EPYC-v5-style host fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-7-1800X-Eight-Core-json.xml`
- **Purpose/role:** JSON-path expected XML for this Ryzen sample with explicit policy overrides.
- **Key symbols/deps:** Requires `x2apic`, `tsc-deadline`, `hypervisor`, `cmp_legacy`, `npt`, `nrip-save`; disables `sha-ni` and `monitor`.
- **Risks/study notes:** Shows translation path can intentionally diverge from host raw capability (especially monitoring/security exposure).

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-7-1800X-Eight-Core.json`
- **Purpose/role:** QMP expansion fixture for Ryzen 1800X.
- **Key symbols/deps:** `family 23/model 1`, many modern Intel-only bits absent, AMD virtualization bits present, mitigation subset.
- **Risks/study notes:** Useful midpoint fixture between legacy Opteron and modern Ryzen/Rome profiles.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-7-1800X-Eight-Core.sig`
- **Purpose/role:** Signature file for Ryzen 1800X.
- **Key symbols/deps:** `800f11` => `family 23, model 1, stepping 1`.
- **Risks/study notes:** Core identifier for selecting EPYC-v1 mapping path in tests.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-7-1800X-Eight-Core.xml`
- **Purpose/role:** Raw CPUID dump for Ryzen 1800X.
- **Key symbols/deps:** Includes extended AMD leaves through `0x8000001f`, with brand string and SVM capability coverage.
- **Risks/study notes:** Use this to validate generation-specific differences from Zen2 fixtures (`model 1` vs `model 104/113`).

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-9-3900X-12-Core-disabled.xml`
- **Purpose/role:** Disabled masks for Ryzen 3900X virtualization profile.
- **Key symbols/deps:** Similar structure to Ryzen 5500U disabled file, including extended leaves and SVM mask.
- **Risks/study notes:** Slight leaf-mask differences (e.g., `0x80000008` EBX) matter for topology/address-size exposure.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-9-3900X-12-Core-enabled.xml`
- **Purpose/role:** Enabled feature mask fixture for Ryzen 3900X.
- **Key symbols/deps:** Includes leaf 7 mask with mitigation bits and `msr 0x10a=0x69`.
- **Risks/study notes:** Closely related to 5500U enabled fixture; compare to isolate desktop-vs-mobile capability deltas.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-9-3900X-12-Core-guest.xml`
- **Purpose/role:** Expected guest XML mapped to `EPYC-Rome` for Ryzen 3900X.
- **Key symbols/deps:** Requires modern AMD mitigation/virt features (`amd-ssbd`, `rdctl-no`, `mds-no`, `pschange-mc-no`, `gmet`).
- **Risks/study notes:** Long required list is policy-heavy; regressions may come from hypervisor defaults rather than hardware decode.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-9-3900X-12-Core-host.xml`
- **Purpose/role:** Host normalization for Ryzen 3900X mapped to `EPYC-v5`.
- **Key symbols/deps:** Signature `23/113/0`, includes `clwb`, `umip`, `rdpid`, `wbnoinvd`, `amd-stibp`, and mitigation-related flags.
- **Risks/study notes:** Demonstrates richer Zen2-era feature set than EPYC-v1/Ryzen-1800X fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-9-3900X-12-Core-json.xml`
- **Purpose/role:** JSON-path expected XML for Ryzen 3900X with targeted security-policy shaping.
- **Key symbols/deps:** Requires mitigation and virtualization flags (`stibp`, `arch-capabilities`, `ssbd`, `virt-ssbd`, `rdctl-no`) and disables `amd-stibp`.
- **Risks/study notes:** This is a concise fixture for checking policy override precedence in JSON-derived CPU definitions.

