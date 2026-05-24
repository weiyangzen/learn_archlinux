# Research: sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6530-disabled.xml

Source group: `group-029699-c8f85c0905d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E7-8890-v3.json`
- **Purpose:** Golden QEMU `model-expansion` + `definitions` snapshot for Xeon E7-8890 v3 class CPU in libvirt CPU tests.
- **Important symbols/config:** `model-id` (E7-8890 v3), signature-like fields (`family:6/model:63/stepping:4`), broad `props` map (feature aliases like `sse4_1`/`sse4.1`/`sse4-1`), and CPU model list with `unavailable-features`.
- **Dependencies:** QEMU CPU model expansion output, libvirt x86 feature-name normalization, expected model catalog for that QEMU era.
- **Integration role:** Acts as expected output when libvirt converts CPUID into guest CPU models and checks compatibility/migration-safety flags.
- **Risks / study notes:** Highly version-sensitive; duplicated/alias feature names and evolving model lists can cause false regressions across QEMU updates.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E7-8890-v3.sig`
- **Purpose:** Compact CPU signature fixture used for quick identity checks.
- **Important symbols/config:** Hex signature `0306f4`, decoded as `family 6`, `model 63`, `stepping 4`.
- **Dependencies:** Must match CPUID leaf `0x1 EAX` from paired XML/JSON fixtures.
- **Integration role:** Sanity anchor for model selection tests.
- **Risks / study notes:** If signature drifts from XML/JSON, tests may fail in confusing ways (mismatch looks like feature bug).

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E7-8890-v3.xml`
- **Purpose:** Raw CPUID leaf dump for E7-8890 v3.
- **Important symbols/config:** Leaves `0x0..0xf`, `0x80000000..0x80000008`, plus vendor-specific leaves; includes topology (`0xb`) and xsave (`0xd`) structure.
- **Dependencies:** CPUID parser in libvirt test harness and mapping tables from leaf bits to feature names.
- **Integration role:** Source-of-truth input that libvirt translates into host/guest CPU capabilities.
- **Risks / study notes:** Large leaf surface means parser regressions can hide in rarely-used leaves (e.g., `0xf` RDT monitoring fields).

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E7540-disabled.xml`
- **Purpose:** CPUID bits QEMU intentionally masks for this host profile.
- **Important symbols/config:** Minimal leaves (`0x1`, `0x7`, `0x80000007`) with disabled-feature bitmasks.
- **Dependencies:** Paired with `-enabled.xml` to validate bitwise split.
- **Integration role:** Regression check for libvirt/QEMU filtering logic.
- **Risks / study notes:** Easy to break when QEMU changes which mitigations/features are hidden by default.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E7540-enabled.xml`
- **Purpose:** Complementary CPUID bits QEMU exposes.
- **Important symbols/config:** Leaves show enabled features (`0x1`, `0x6`, `0x7`, `0x80000001`).
- **Dependencies:** Same CPUID decoding path as disabled fixture.
- **Integration role:** Together with disabled file, validates reconstruction of effective virtual CPU capabilities.
- **Risks / study notes:** Bit allocations are hard to review manually; maintainers should diff against known-good CPUID decoders.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E7540-guest.xml`
- **Purpose:** Expected libvirt guest CPU XML for E7540 scenario.
- **Important symbols/config:** `mode='custom'`, `match='exact'`, model `Nehalem-IBRS`, required features list (e.g., `stibp`, `flush-l1d`, `ssbd`, `invtsc`).
- **Dependencies:** Generated from host capabilities + libvirt model policy.
- **Integration role:** Golden output for `host->guest` CPU definition translation tests.
- **Risks / study notes:** Security mitigation feature lists are especially sensitive to libvirt/QEMU microcode policy changes.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E7540-host.xml`
- **Purpose:** Canonical parsed host CPU description.
- **Important symbols/config:** `<model>Nehalem-v2</model>`, signature `family 6 model 46 stepping 6`, feature list mirrored in guest fixture.
- **Dependencies:** Derived from raw CPUID fixture and model resolution logic.
- **Integration role:** Baseline input for compare/baseline/update operations in cputest suite.
- **Risks / study notes:** Host model naming (`-v2`) is QEMU-version dependent; can shift without hardware changes.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E7540-json.xml`
- **Purpose:** Expected minimal custom CPU XML produced from JSON expansion path.
- **Important symbols/config:** `Nehalem-IBRS` + selective required features (`x2apic`, `tsc-deadline`, `hypervisor`, etc.).
- **Dependencies:** Tied to `x86_64-cpuid-Xeon-E7540.json`.
- **Integration role:** Validates JSON-based conversion path yields stable XML.
- **Risks / study notes:** Minimal lists can become stale if feature canonicalization rules change.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E7540.json`
- **Purpose:** QEMU expansion snapshot for older Nehalem-class CPU.
- **Important symbols/config:** `model-id` E7540, sparse modern features (`avx=false`, `aes=false`, `xsave=false`), extensive `definitions` unavailable-feature matrices.
- **Dependencies:** QEMU CPU database of many named models (including IBRS variants).
- **Integration role:** Exercises compatibility logic where modern models must report many missing features.
- **Risks / study notes:** Long unavailable-feature arrays include duplicates/redundant entries; comparisons should normalize order/duplication if not strict-text tests.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E7540.sig`
- **Purpose:** Signature checksum for E7540 profile.
- **Important symbols/config:** `0206e6` (`family 6`, `model 46`, `stepping 6`).
- **Dependencies:** Must align with E7540 raw CPUID leaf 1.
- **Integration role:** Quick fixture identity verification.
- **Risks / study notes:** Tiny file but high leverage; accidental edit invalidates several coupled fixtures.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-E7540.xml`
- **Purpose:** Raw CPUID dump for Xeon E7540.
- **Important symbols/config:** Max basic leaf `0xb`, classic Nehalem-era feature footprint, topology via `0xb`.
- **Dependencies:** Parsed by libvirt CPUID import code.
- **Integration role:** Primary source to build host/guest/json expected artifacts.
- **Risks / study notes:** Older CPUs expose fewer leaves; parser must correctly handle absent modern leaves.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-5115-disabled.xml`
- **Purpose:** Features masked by QEMU for Skylake-Server 5115 sample.
- **Important symbols/config:** Includes disabled bits in `0x1`, `0x7`, `0xd.1`, `0xf.1`, `0x80000007`.
- **Dependencies:** Paired with enabled fixture for full feature split.
- **Integration role:** Checks filtering and mitigation defaults.
- **Risks / study notes:** `0xd.1` (xsave supervisor state flags) is easy to regress with XSAVE policy changes.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-5115-enabled.xml`
- **Purpose:** Enabled feature bitmap counterpart for 5115.
- **Important symbols/config:** Strong AVX/AVX2/AVX-512-era bitmasks in leaf `0x7`, enabled `0xd.1`.
- **Dependencies:** Same parser path as disabled CPUID.
- **Integration role:** Verifies virtual CPU exposure after QEMU masking.
- **Risks / study notes:** Leaf `0x7` subfeature bit meanings evolve; decoding tables must stay current.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-5115-guest.xml`
- **Purpose:** Expected exact guest CPU for host profile.
- **Important symbols/config:** Model `Skylake-Server-IBRS`, required features include `mpx`, `pku`, `xsaves`, `mbm_*`, `invtsc`.
- **Dependencies:** Depends on host profile and libvirt security model selection.
- **Integration role:** Golden for XML output comparison.
- **Risks / study notes:** `mpx` is deprecated in newer stacks; future model revisions may drop it.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-5115-host.xml`
- **Purpose:** Canonical host CPU description for 5115.
- **Important symbols/config:** `Skylake-Server-v2`, signature `family 6 model 85 stepping 4`.
- **Dependencies:** Derived from raw CPUID + libvirt model mapping.
- **Integration role:** Input baseline for guest-generation and comparison tests.
- **Risks / study notes:** `-v2` implies mitigation-aware variant; version bumps can change expected names.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-5115-json.xml`
- **Purpose:** Minimal expected XML from JSON expansion path.
- **Important symbols/config:** Requires only `hypervisor`, `ss`, `tsc_adjust`, `mpx`, `clflushopt`.
- **Dependencies:** Coupled to `5115.json` `props` interpretation.
- **Integration role:** Guards JSON->XML feature selection behavior.
- **Risks / study notes:** Minimal set may omit newly considered mandatory mitigations.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-5115.json`
- **Purpose:** Full QEMU expansion snapshot for Xeon Gold 5115.
- **Important symbols/config:** `model-id` 5115, model `85/4`, AVX-512 core bits true (`avx512f/dq/cd/bw/vl`), extensive `definitions` list incl. IBRS variants.
- **Dependencies:** QEMU model database and libvirt feature canonicalization.
- **Integration role:** Core expected-data fixture for CPU-model-expansion tests.
- **Risks / study notes:** Large boolean matrix is brittle across QEMU releases; alias keys increase diff noise.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-5115.sig`
- **Purpose:** Signature fixture for 5115 set.
- **Important symbols/config:** `050654` => `family 6 model 85 stepping 4`.
- **Dependencies:** Must match XML leaf `0x1`.
- **Integration role:** Identity checkpoint in tests.
- **Risks / study notes:** Same signature reused by multiple Skylake-SP CPUs, so signature alone is not unique.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-5115.xml`
- **Purpose:** Raw CPUID leaf dump for 5115.
- **Important symbols/config:** Rich leaves through `0x16`, structured `0xd` XSAVE subleaves, RDT (`0xf`,`0x10`), PT (`0x14`), frequency (`0x15`,`0x16`).
- **Dependencies:** CPUID leaf decoder and feature maps.
- **Integration role:** Feeds host-model extraction and JSON expectations.
- **Risks / study notes:** Multileaf state (especially `0xd`) requires strict index handling.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6130-disabled.xml`
- **Purpose:** QEMU-disabled feature subset for 6130 profile.
- **Important symbols/config:** Leaves `0x1`, `0x7`, `0xf.1`, `0x80000007`.
- **Dependencies:** Compared against enabled and guest expectations.
- **Integration role:** Confirms masking behavior for mitigation-aware profile.
- **Risks / study notes:** Slight bit differences vs 5115 indicate CPU/microcode-specific behavior; easy to overgeneralize.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6130-enabled.xml`
- **Purpose:** Enabled bitmask companion for 6130.
- **Important symbols/config:** Adds `msr index='0x10a'` (speculation control related), enabled `0xd.1`.
- **Dependencies:** Requires both CPUID and MSR parsing in tests.
- **Integration role:** Validates feature derivation that mixes CPUID + MSR state.
- **Risks / study notes:** MSR-dependent features are more environment-sensitive than pure CPUID bits.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6130-guest.xml`
- **Purpose:** Expected exact guest XML for 6130 host.
- **Important symbols/config:** `Skylake-Server-IBRS` plus required mitigations (`md-clear`, `flush-l1d`, `ssbd`, `ospke`).
- **Dependencies:** Host features + mitigation policy.
- **Integration role:** Asserts final guest contract for migration/compatibility.
- **Risks / study notes:** Mitigation feature naming changes are common source of churn.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6130-host.xml`
- **Purpose:** Parsed host CPU descriptor for 6130.
- **Important symbols/config:** `Skylake-Server-v2`, includes mitigation features in host list.
- **Dependencies:** Built from raw CPUID + MSR interpretation.
- **Integration role:** Ground truth for guest derivation tests.
- **Risks / study notes:** If libvirt model versioning rules change, host `<model>` string may differ while features stay same.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6130-json.xml`
- **Purpose:** JSON-path expected guest XML emphasizing selected advanced features.
- **Important symbols/config:** Requires `umip`, `pku`, `arch-capabilities`, `skip-l1dfl-vmentry`, VMX and mitigation flags.
- **Dependencies:** Coupled to `6130.json` prop set.
- **Integration role:** Tests richer JSON-derived requirement set than basic guest fixture.
- **Risks / study notes:** Mixes architectural and hypervisor-exposed bits; can fail if host passthrough policy changes.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6130.json`
- **Purpose:** Expansion snapshot for 6130 with modern mitigations and model catalog.
- **Important symbols/config:** `props` include `arch-capabilities=true`, `md-clear=true`, `skip-l1dfl-vmentry=true`, `vmx=true`; `definitions` adds many `-vN` CPU aliases.
- **Dependencies:** Newer QEMU CPU database semantics (aliases, versioned models).
- **Integration role:** Regression anchor for compatibility matrix generation.
- **Risks / study notes:** Versioned model explosion makes textual diffs noisy; semantic comparison tooling helps.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6130.sig`
- **Purpose:** Signature marker for 6130 dataset.
- **Important symbols/config:** `050654`, same family/model/stepping as other Skylake-SP entries.
- **Dependencies:** Must match raw CPUID fixture.
- **Integration role:** Quick cross-file consistency check.
- **Risks / study notes:** Not sufficient to distinguish 6130 vs 5115/6148/6152 without full CPUID/MSR.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6130.xml`
- **Purpose:** Full CPUID dump for 6130.
- **Important symbols/config:** Similar leaf breadth to 5115 with differing topology/cache/RDT counters and leaf `0x7` subfeature bits.
- **Dependencies:** CPUID leaf+subleaf parser.
- **Integration role:** Base capture from which host/guest/json expectations are derived.
- **Risks / study notes:** Small hex changes can reflect major feature toggles; avoid manual interpretation without bit maps.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6148-disabled.xml`
- **Purpose:** Disabled feature mask for 6148 test case.
- **Important symbols/config:** Leaves align with 5115 pattern; masked bits in `0x1`, `0x7`, `0xd.1`, `0xf.1`, `0x80000007`.
- **Dependencies:** Paired enabled file and host/guest expectations.
- **Integration role:** Validates deterministic masking for `Skylake-Server-v1` profile.
- **Risks / study notes:** Differences from `-v2` variants can be subtle but meaningful for mitigation features.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6148-enabled.xml`
- **Purpose:** Enabled CPUID subset for 6148.
- **Important symbols/config:** Feature-rich leaf `0x7`, enabled `0xd.1`, AMD-ext leaf `0x80000001` subset.
- **Dependencies:** Same x86 feature map as other Skylake-SP datasets.
- **Integration role:** Completes masked+enabled split validation.
- **Risks / study notes:** No MSR entries here, so some mitigation capability may be implicit/not represented.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6148-guest.xml`
- **Purpose:** Expected guest XML targeting non-IBRS `Skylake-Server`.
- **Important symbols/config:** Similar to 5115 guest list but model is `Skylake-Server` (not `-IBRS`).
- **Dependencies:** Host model resolution outcome (`Skylake-Server-v1`).
- **Integration role:** Ensures model choice follows fixture’s capability set.
- **Risks / study notes:** Easy confusion between model name and actual mitigation bits; tests should assert both.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6148-host.xml`
- **Purpose:** Parsed host descriptor for 6148.
- **Important symbols/config:** `<model>Skylake-Server-v1</model>`, expected core feature list including `mpx`, `clflushopt`, `xsaves`.
- **Dependencies:** Derived from raw CPUID 6148.
- **Integration role:** Baseline object for guest creation.
- **Risks / study notes:** Versioned model naming can drift across QEMU releases even with same feature content.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6148-json.xml`
- **Purpose:** Minimal JSON-path guest expectation.
- **Important symbols/config:** Requires `hypervisor`, `ss`, `tsc_adjust`, `mpx`, `clflushopt`.
- **Dependencies:** Coupled to `6148.json`.
- **Integration role:** Confirms JSON conversion emits stable small feature set.
- **Risks / study notes:** May under-specify mitigations compared with richer host/guest fixtures.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6148.json`
- **Purpose:** QEMU expansion for 6148 (`model 85 stepping 4`) with broad AVX-512-era flags.
- **Important symbols/config:** `model-id` 6148, `avx512f/dq/cd/bw/vl` true, `pku=false`, `vmx=false` in this expansion context.
- **Dependencies:** QEMU model-expansion output format.
- **Integration role:** Golden data for regression tests comparing expected feature map.
- **Risks / study notes:** Expansion context may differ from raw host capabilities (e.g., virtualization-disabled bits), so direct comparisons need caution.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6148.sig`
- **Purpose:** Signature file for 6148 fixtures.
- **Important symbols/config:** `050654` / family 6 model 85 stepping 4.
- **Dependencies:** Must stay in sync with `.xml` and `.json`.
- **Integration role:** Lightweight integrity check.
- **Risks / study notes:** Signature collisions across CPUs require paired fixture context.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6148.xml`
- **Purpose:** Raw CPUID capture for 6148.
- **Important symbols/config:** Full modern leaf set including `0x10` RDT and `0x14` PT; topology leaves show package/thread layout.
- **Dependencies:** CPUID parser + feature tables.
- **Integration role:** Primary raw input for derived host/guest/json expectations.
- **Risks / study notes:** Any parser bug on subleaf handling can silently corrupt multiple derived fixtures.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6152-disabled.xml`
- **Purpose:** Disabled feature and mitigation-state snapshot for 6152.
- **Important symbols/config:** Adds MSR-sensitive disabled context later complemented by enabled fixture; leaves include `0x1`, `0x7`, `0xf.1`, `0x80000007`.
- **Dependencies:** Used with enabled CPUID+MSR fixture.
- **Integration role:** Verifies QEMU’s selective masking for advanced security/VMX capabilities.
- **Risks / study notes:** Masking policy is highly QEMU-version/microcode dependent.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6152-enabled.xml`
- **Purpose:** Enabled CPUID+MSR data for 6152.
- **Important symbols/config:** Includes many MSRs (`0x10a`, `0x480`..`0x491`) used for VMX capability enumeration and mitigation traits.
- **Dependencies:** Test harness must parse MSRs in addition to CPUID leaves.
- **Integration role:** Drives rich JSON model expansion assertions, especially VMX subfeatures.
- **Risks / study notes:** MSR values are brittle and hard to hand-verify; parser correctness is critical.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6152-guest.xml`
- **Purpose:** Expected exact guest CPU with expanded mitigation set.
- **Important symbols/config:** `Skylake-Server-IBRS`, requires `skip-l1dfl-vmentry`, `pschange-mc-no`, `rfds-no` in addition to standard Skylake server features.
- **Dependencies:** Host+MSR interpretation and security policy.
- **Integration role:** Ensures libvirt exposes newer vulnerability flags in guest XML.
- **Risks / study notes:** New mitigation names may appear/disappear as kernel/QEMU evolve.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6152-host.xml`
- **Purpose:** Canonical host XML for 6152.
- **Important symbols/config:** `Skylake-Server-v2` plus extended mitigation features (`rfds-no`, `pschange-mc-no`, etc.).
- **Dependencies:** Derived from raw CPUID and MSR fixtures.
- **Integration role:** Baseline for guest generation and compatibility comparisons.
- **Risks / study notes:** Host model name may not fully convey advanced mitigation deltas; feature list is authoritative.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6152-json.xml`
- **Purpose:** JSON-path expected XML stressing VMX capability granularity.
- **Important symbols/config:** Very large required set including many `vmx-*` controls, mitigation bits, and explicit disables (`hle`, `rtm`, etc.).
- **Dependencies:** Heavily tied to `6152.json` expanded `props` map and VMX MSR decoding.
- **Integration role:** Regression guard for fine-grained VMX feature plumbing in libvirt.
- **Risks / study notes:** Largest fragility surface in this group; ordering/availability of `vmx-*` flags can change across QEMU versions.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6152.json`
- **Purpose:** Extremely rich expansion snapshot including CPUID, MSR-derived VMX controls, Hyper-V/KVM synthetic features, and huge model definitions table.
- **Important symbols/config:** `level:22`, many `vmx-*` booleans, mitigation flags (`ibrs`, `ibpb`, `arch-capabilities`, `rfds-no`, etc.), alias/versioned CPU models with `alias-of` and `deprecated`.
- **Dependencies:** Modern QEMU CPU model schema and libvirt feature normalization.
- **Integration role:** Stress-test fixture for parser breadth and compatibility matrix handling.
- **Risks / study notes:** Highest churn file; semantic drift likely with every QEMU generation, especially alias mappings and new feature keys.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6152.sig`
- **Purpose:** Signature anchor for 6152 profile.
- **Important symbols/config:** `050654` / family 6 model 85 stepping 4.
- **Dependencies:** Consistency with 6152 raw CPUID.
- **Integration role:** Fast identity check within fixture set.
- **Risks / study notes:** Non-unique signature across Skylake-SP; always pair with full CPUID/MSR fixtures.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6152.xml`
- **Purpose:** Raw CPUID + selected MSR capture for 6152.
- **Important symbols/config:** Expanded topology leaves (`0xb` subleaf 2), many `0xd` subleaves, extra leaves (`0x20000000`), and MSRs (`0xcf`, `0x10a`).
- **Dependencies:** Parser must support both CPUID and MSR nodes.
- **Integration role:** Upstream raw evidence feeding host/guest/json expectations.
- **Risks / study notes:** Mixed CPUID/MSR source increases chance of partial parse bugs.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6530-disabled.xml`
- **Purpose:** Disabled feature subset for newer Sapphire/Granite-era scenario.
- **Important symbols/config:** Includes `0x7` subleaf `0x2` plus MSRs (`0xcf`, `0x10a`) reflecting advanced mitigation/TSX state.
- **Dependencies:** Requires multi-subleaf CPUID and MSR decoding.
- **Integration role:** Baseline of what QEMU suppresses in this configuration.
- **Risks / study notes:** Newer subleaf and mitigation bits are especially volatile across firmware/QEMU revisions.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6530-enabled.xml`
- **Purpose:** Enabled feature and MSR snapshot for 6530 path.
- **Important symbols/config:** Rich `0x7` leaves (`subleaf 0/1`), `0xd.1=0x1f`, and many VMX capability MSRs (`0x480`..`0x491`).
- **Dependencies:** Same advanced parser path as 6152, but with newer feature coverage.
- **Integration role:** Input to deriving high-generation CPU model and mitigation exposure.
- **Risks / study notes:** Dense bitmaps mean bit-decoder correctness is mandatory; manual review is error-prone.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6530-guest.xml`
- **Purpose:** Expected guest XML for modern Intel server profile.
- **Important symbols/config:** Model `SapphireRapids`, extensive required security/ISA features (`sgx`, `cet-*`, `split-lock-detect`, `gds-no`, `rfds-no`) and explicit disables (`hle`, `rtm`, `taa-no`).
- **Dependencies:** Host capabilities, mitigation policy, and libvirt model fallback behavior.
- **Integration role:** Ensures libvirt emits a conservative, security-aware guest contract.
- **Risks / study notes:** Contains many late-generation mitigations; highest chance of churn as advisories evolve.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6530-host.xml`
- **Purpose:** Parsed host descriptor for 6530 fixture.
- **Important symbols/config:** `<model>Icelake-Server-v2</model>`, signature `family 6 model 207 stepping 2`, very broad feature list including AMX and advanced mitigation flags.
- **Dependencies:** Raw CPUID/MSR decode and model mapping logic.
- **Integration role:** Source host profile from which guest and json fixtures are validated.
- **Risks / study notes:** Notable model/feature tension (`Icelake-Server-v2` name with newer features) may reflect QEMU compatibility naming, not literal microarchitecture label.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6530-json.xml`
- **Purpose:** JSON-path expected custom guest XML for cutting-edge model selection.
- **Important symbols/config:** Targets `GraniteRapids`; requires modern features (`waitpkg`, `movdiri`, `md-clear`, `rfds-no`, VMX wait-pause/tsc-scaling) and disables select features (`hle`, `rtm`, `amx-fp16`, `taa-no`, some VMX perf-global-ctrl fields).
- **Dependencies:** Depends on `6530` expansion semantics and libvirt policy around feature allow/deny.
- **Integration role:** Verifies future-facing model translation and explicit feature suppression behavior.
- **Risks / study notes:** Most forward-leaning fixture in group; likely to break first when QEMU/libvirt change model baselines or VMX control exposure.

