# Research: sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Bronze-3408U-disabled.xml

Source group: `group-029697-cf3e5a3a743d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-6788P.json`
- **Purpose:** QMP-style CPU model expansion + model definition snapshot for `Intel(R) Xeon(R) 6788P`.
- **Important symbols/config:** `model-id`, `family=6`, `model=173`, `stepping=1`; very broad feature map (VMX controls, AVX-512, AMX, AVX10 flags, mitigation bits like `gds-no`, `rfds-no`, `ibrs-all`); second JSON block lists CPU model catalog and `unavailable-features` by model.
- **Dependencies/integration role:** Consumed by libvirt CPU test tooling that validates JSON-to-libvirt feature translation and model compatibility/migration safety metadata.
- **Risks/study notes:** Extremely version-sensitive to QEMU CPU model tables; deprecation flags and `unavailable-features` lists can drift between QEMU releases and cause noisy test diffs.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-6788P.sig`
- **Purpose:** Compact signature fixture for quick CPU identity checks.
- **Important symbols/config:** Signature `0a06d1`; `family 6`, `model 173`, `stepping 1`.
- **Dependencies/integration role:** Cross-check anchor against `.xml`/`.json` fixtures for this CPU.
- **Risks/study notes:** Any mismatch with CPUID leaf `0x1` EAX in related files indicates broken fixture regeneration.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-6788P.xml`
- **Purpose:** Raw CPUID/MSR dump fixture for Xeon 6788P.
- **Important symbols/config:** CPUID leaves through `0x24` plus extended leaves; includes topology leaves (`0x0b`, `0x1f`), XSAVE leaves (`0x0d` subleaves), and MSRs (`0x480..0x491`, `0xcf`, `0x10a`).
- **Dependencies/integration role:** Source-of-truth hardware vector used for libvirt CPU decode/baseline/compare tests.
- **Risks/study notes:** MSR-dependent security/VMX capability tests are brittle if host microcode or QEMU decoding semantics change.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Bronze-3408U-disabled.xml`
- **Purpose:** Delta fixture of features QEMU masks out.
- **Important symbols/config:** Sparse CPUID/MSR entries showing disabled bits in leaves `0x1`, `0x7`, `0xf`, `0x80000007`, and MSRs `0xcf`, `0x10a`.
- **Dependencies/integration role:** Paired with `-enabled.xml` to validate libvirt’s feature policy handling.
- **Risks/study notes:** Easy to misread without enabled counterpart; intended as bitmask delta, not full CPU state.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Bronze-3408U-enabled.xml`
- **Purpose:** Delta fixture of features QEMU exposes.
- **Important symbols/config:** Enabled flags across `0x1/0x6/0x7/0xd/0x80000001/0x80000008` and VMX/security-related MSRs.
- **Dependencies/integration role:** Complements disabled file for expected guest-visible CPU contract.
- **Risks/study notes:** CPUID/MSR bit transitions are architecture- and machine-type-sensitive; regeneration must use matching QEMU config.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Bronze-3408U-guest.xml`
- **Purpose:** Expected libvirt guest CPU XML (`custom`, `match='exact'`).
- **Important symbols/config:** Base model `SapphireRapids`; many `require` features (VMX/security/RDT/etc.); explicit `disable` for `hle`, `rtm`, `amx-*`, `xfd`, `taa-no`.
- **Dependencies/integration role:** Golden output for host-to-guest CPU translation tests.
- **Risks/study notes:** Policy conflicts (`require` vs `disable`) are intentional and test-sensitive; small feature-map changes can break exact-match tests.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Bronze-3408U-host.xml`
- **Purpose:** Canonical host CPU description used by libvirt tests.
- **Important symbols/config:** Host model `Icelake-Server-v2`, signature `family 6/model 143/stepping 7`, long feature list including modern mitigation bits.
- **Dependencies/integration role:** Input to baseline/model-selection logic before generating guest XML.
- **Risks/study notes:** Naming can be non-intuitive (physical Bronze SKU mapped to model class `Icelake-Server-v2`).

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Bronze-3408U-json.xml`
- **Purpose:** Guest CPU XML expectation specifically from JSON model-expansion path.
- **Important symbols/config:** `SapphireRapids` base + required hypervisor/mitigation/VMX subfeatures; same major disabled set as guest file (`hle`, `rtm`, `amx-*`, `xfd`, `taa-no`).
- **Dependencies/integration role:** Verifies JSON parser/mapper path yields stable XML feature policies.
- **Risks/study notes:** JSON-path outputs may diverge from CPUID-path outputs when QEMU feature aliases change.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Bronze-3408U.json`
- **Purpose:** QMP expansion + CPU definition catalog for Bronze 3408U test context.
- **Important symbols/config:** `model-id` Bronze 3408U, `family=6/model=143/stepping=7`; feature booleans show AMX/AVX10 disabled; large definitions table includes aliases, migration flags, unavailable-feature matrices.
- **Dependencies/integration role:** Drives JSON-based compatibility and feature-filter tests.
- **Risks/study notes:** Definition list size and release-to-release churn make this a common rebaseline hotspot.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Bronze-3408U.sig`
- **Purpose:** Short signature fixture.
- **Important symbols/config:** `0806f7`, `family 6`, `model 143`, `stepping 7`.
- **Dependencies/integration role:** Identity checksum for related Bronze fixture group.
- **Risks/study notes:** Keep synchronized with CPUID EAX from corresponding raw XML.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Bronze-3408U.xml`
- **Purpose:** Full raw CPUID/MSR capture for Xeon Bronze 3408U.
- **Important symbols/config:** CPUID max leaf `0x20`, extended leaves, topology/XSAVE/perf leaves, and key MSRs (`0xcf`, `0x10a`).
- **Dependencies/integration role:** Baseline raw hardware description for decode and compare tests.
- **Risks/study notes:** Leaf availability and bit values may vary with firmware/microcode; this is a fixed snapshot, not universal Bronze behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E3-1225-v5-disabled.xml`
- **Purpose:** Bits QEMU suppresses for E3-1225 v5 scenario.
- **Important symbols/config:** Disabled masks on leaves `0x1`, `0x7`, `0x0d:1`, `0x80000007`.
- **Dependencies/integration role:** Compared with enabled map to test feature policy and masking.
- **Risks/study notes:** Sparse representation requires contextual reading with enabled/host files.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E3-1225-v5-enabled.xml`
- **Purpose:** Bits QEMU enables for E3-1225 v5 scenario.
- **Important symbols/config:** Enabled masks for base feature leaves and XSAVE/extended leaves.
- **Dependencies/integration role:** Together with disabled file, defines expected virtual CPU exposure.
- **Risks/study notes:** Small leaf bit shifts can indicate substantial semantic changes (e.g., mitigations, XSAVE behavior).

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E3-1225-v5-guest.xml`
- **Purpose:** Expected guest CPU XML for E3-1225 v5 path.
- **Important symbols/config:** `Skylake-Client-IBRS` model; required legacy/virtualization features plus mitigations (`md-clear`, `stibp`, `flush-l1d`, `ssbd`) and `invtsc`.
- **Dependencies/integration role:** Golden output for libvirt model resolution under IBRS profile.
- **Risks/study notes:** Strongly tied to CPU model naming and mitigation policy defaults.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E3-1225-v5-host.xml`
- **Purpose:** Host CPU XML baseline for this case.
- **Important symbols/config:** `Skylake-Client-v2`, signature `6/94/3`, feature set mirrors guest required capabilities.
- **Dependencies/integration role:** Input for constructing exact guest model.
- **Risks/study notes:** `v2` model selection matters for IBRS-related expectations.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E3-1225-v5-json.xml`
- **Purpose:** JSON-derived guest expectation for E3-1225 v5.
- **Important symbols/config:** Reduced required set (`hypervisor`, `ss`, `tsc_adjust`, `mpx`, `clflushopt`, mitigation bits, `pdpe1gb`) on `Skylake-Client-IBRS`.
- **Dependencies/integration role:** Validates JSON pipeline emits minimal but sufficient feature contract.
- **Risks/study notes:** Feature minimality can differ from host/guest XML derived from raw CPUID path.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E3-1225-v5.json`
- **Purpose:** Model-expansion/definition snapshot for E3-1225 v5.
- **Important symbols/config:** `model=94`, `stepping=3`, `model-id` string; lower feature era (no AVX-512/AMX), includes compatibility table with many legacy model names.
- **Dependencies/integration role:** Feeds JSON-to-XML test expectations and CPU model availability checks.
- **Risks/study notes:** Older fixture schema lacks some newer metadata (`deprecated` flags appear inconsistently), so parser behavior across versions is relevant.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E3-1225-v5.sig`
- **Purpose:** Signature identity file.
- **Important symbols/config:** `0506e3`; `family 6`, `model 94`, `stepping 3`.
- **Dependencies/integration role:** Sanity link between host model and raw CPUID dump.
- **Risks/study notes:** Shared signature with other Skylake E3 SKUs means differentiation depends on brand string and other leaves.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E3-1225-v5.xml`
- **Purpose:** Full CPUID dump for Xeon E3-1225 v5.
- **Important symbols/config:** Max basic leaf `0x16`; includes SGX/MPX-era Skylake data, XSAVE subleaves, and classic extended leaves.
- **Dependencies/integration role:** Base raw fixture for decoding and host capability inference.
- **Risks/study notes:** No MSR block here, so some mitigation behavior is represented only via CPUID bits.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E3-1245-v5-disabled.xml`
- **Purpose:** Disabled-by-QEMU mask fixture for E3-1245 v5.
- **Important symbols/config:** Disabled bits in leaves `0x1`, `0x7`, `0x80000007`.
- **Dependencies/integration role:** Differential verification against enabled counterpart.
- **Risks/study notes:** Similar to 1225 variant; subtle bit deltas distinguish SKU/test intent.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E3-1245-v5-enabled.xml`
- **Purpose:** Enabled-by-QEMU mask fixture for E3-1245 v5.
- **Important symbols/config:** Enabled bits in `0x1`, `0x6`, `0x7`, `0x0d:1`, `0x80000001`.
- **Dependencies/integration role:** Used to assert QEMU-exposed virtual feature set.
- **Risks/study notes:** Only delta data; not interpretable as standalone full CPU map.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E3-1245-v5-guest.xml`
- **Purpose:** Expected guest CPU definition for E3-1245 v5.
- **Important symbols/config:** `Skylake-Client` (non-IBRS alias) with required virtualization/legacy set plus `xsaves`, `pdpe1gb`, `invtsc`.
- **Dependencies/integration role:** Confirms libvirt picks non-IBRS profile for this fixture.
- **Risks/study notes:** Diff from 1225 case highlights model versioning impact on security feature expectations.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E3-1245-v5-host.xml`
- **Purpose:** Host baseline for 1245 scenario.
- **Important symbols/config:** `Skylake-Client-v1`, signature `6/94/3`, required feature list aligned to guest expectation.
- **Dependencies/integration role:** Source input to exact guest model construction.
- **Risks/study notes:** v1/v2 model differences are central; incorrect mapping can shift IBRS/mitigation semantics.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E3-1245-v5-json.xml`
- **Purpose:** JSON-path guest expectation for 1245 fixture.
- **Important symbols/config:** Compact required set (`vmx`, `hypervisor`, `tsc_adjust`, `mpx`, `clflushopt`, `xsaves`, `pdpe1gb`) on `Skylake-Client`.
- **Dependencies/integration role:** Validates JSON parser emits expected minimal policy set for this host profile.
- **Risks/study notes:** Minimal sets can hide missing optional features unless compared with full host/guest XML.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E3-1245-v5.json`
- **Purpose:** QMP expansion + model definitions snapshot for E3-1245 v5.
- **Important symbols/config:** `model-id` E3-1245 v5, `model=94`, `stepping=3`; indicates `vmx=true`, `xsaves=true`, no AVX-512; includes compatibility matrix of available CPU models.
- **Dependencies/integration role:** Core input for JSON-based model-resolution tests.
- **Risks/study notes:** Definition sets here are older-format and can diverge from newer fixture families.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E3-1245-v5.sig`
- **Purpose:** CPU signature checksum.
- **Important symbols/config:** `0506e3`, `family 6/model 94/stepping 3`.
- **Dependencies/integration role:** Quick identity guard for paired 1245 fixtures.
- **Risks/study notes:** Same signature as other Skylake E3 variants; rely on additional files for disambiguation.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E3-1245-v5.xml`
- **Purpose:** Raw CPUID snapshot for Xeon E3-1245 v5.
- **Important symbols/config:** Skylake-class leaves, XSAVE layout, brand-string leaves with `E3-1245 v5 @ 3.50GHz`.
- **Dependencies/integration role:** Ground-truth for decoding and matching against JSON/host/guest fixtures.
- **Risks/study notes:** Frequency/topology fields are platform-dependent and should be treated as fixture constants, not generic CPU truths.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E3-1270-v5-disabled.xml`
- **Purpose:** Disabled feature delta for E3-1270 v5 virtualization path.
- **Important symbols/config:** Disabled masks on `0x1`, `0x7`, `0x80000007`.
- **Dependencies/integration role:** Paired with enabled file to verify QEMU masking behavior.
- **Risks/study notes:** Security-related bits here may vary with mitigation defaults and machine type.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E3-1270-v5-enabled.xml`
- **Purpose:** Enabled feature delta for E3-1270 v5.
- **Important symbols/config:** Enabled CPUID leaves plus explicit mitigation/VMX-related MSRs (`0x10a`, `0x480..0x491`), unlike simpler 1225/1245 enabled files.
- **Dependencies/integration role:** Exercises libvirt handling of MSR-backed capability exposure.
- **Risks/study notes:** MSR values are highly environment-sensitive; this fixture is tightly bound to capture context.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E3-1270-v5-guest.xml`
- **Purpose:** Expected guest CPU XML for E3-1270 v5.
- **Important symbols/config:** `Skylake-Client` plus required mitigation flags `skip-l1dfl-vmentry`, `pschange-mc-no`, `rfds-no` in addition to standard Skylake requirements.
- **Dependencies/integration role:** Tests propagation of newer security bits into guest definition.
- **Risks/study notes:** These mitigation features are microcode/QEMU-version dependent and frequent regression points.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E3-1270-v5-host.xml`
- **Purpose:** Host baseline for 1270 scenario.
- **Important symbols/config:** `Skylake-Client-v1`, signature `6/94/3`, includes extra mitigation features (`skip-l1dfl-vmentry`, `pschange-mc-no`, `rfds-no`).
- **Dependencies/integration role:** Input state used to produce exact guest requirements.
- **Risks/study notes:** Host feature superset vs previous E3 fixtures is intentional and should be preserved in comparisons.

### FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E3-1270-v5-json.xml`
- **Purpose:** JSON-derived exact guest CPU contract for 1270 case.
- **Important symbols/config:** Large `require` set including hypervisor/security bits and an extensive VMX control surface (`vmx-*` capabilities, EPT/VPID/exit-entry controls).
- **Dependencies/integration role:** Stress-tests libvirt’s JSON feature normalization and VMX subfeature mapping.
- **Risks/study notes:** Most fragile file in this subset due to deep VMX granularity; alias/name churn in QEMU can break exact feature-name matching quickly.

