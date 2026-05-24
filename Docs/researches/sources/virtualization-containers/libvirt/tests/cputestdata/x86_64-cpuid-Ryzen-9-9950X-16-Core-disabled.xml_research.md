# Research: sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-9-9950X-16-Core-disabled.xml

Source group: `group-029696-943357ab9fe9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-9-3900X-12-Core.json`
- **Purpose:** Golden QEMU JSON outputs for a Ryzen 9 3900X test case.
- **Important symbols/configuration:** Two concatenated payloads: `id: "model-expansion"` (`model.props` feature bitmap) and `id: "definitions"` (CPU model catalog with `alias-of`, `unavailable-features`, `migration-safe`).
- **Dependencies:** QEMU CPU model expansion/definition schema; libvirt x86 feature-name mapping.
- **Integration role:** Baseline for libvirt CPU parsing/comparison tests against QEMU-reported capabilities.
- **Risks:** Duplicate feature spellings (`sse4_1`/`sse4-1`/`sse4.1`) and repeated unavailable entries can hide normalization bugs.
- **Study notes:** 3900X case is pre-AVX512 AMD (`family 23`, `model 113`), with many Intel-centric flags absent and `pcid`/`invpcid` false.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-9-3900X-12-Core.sig`
- **Purpose:** Compact CPU signature fixture.
- **Important symbols/configuration:** Raw sig `870f10`; decoded `family 23`, `model 113`, `stepping 0`.
- **Dependencies:** Signature decoder logic in test tooling.
- **Integration role:** Quick assertion target for identity matching.
- **Risks:** Drifts if upstream parsing changes hex/decimal formatting.
- **Study notes:** Should correspond exactly to EAX leaf `0x1`/`0x80000001` in paired XML.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-9-3900X-12-Core.xml`
- **Purpose:** Raw CPUID/MSR dump fixture for Ryzen 3900X.
- **Important symbols/configuration:** `cpudata arch='x86'`; detailed leaves including extended AMD range up to `0x80000020`; MSR `0x10a`.
- **Dependencies:** CPUID leaf semantics and libvirt parser for `<cpuid>`/`<msr>`.
- **Integration role:** Source-of-truth input for generating/validating host/guest model outcomes.
- **Risks:** Leaf ordering and sparse leaves (zeros) are significant; reformatting can break strict tests.
- **Study notes:** Includes topology/cache leaves and AMD SVM/security leaves used to derive feature policies.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-9-9950X-16-Core-disabled.xml`
- **Purpose:** Features QEMU masks out for this Ryzen 9950X scenario.
- **Important symbols/configuration:** Minimal delta-style CPUID/MSR entries; comment explicitly says disabled set.
- **Dependencies:** QEMU “filtered CPUID/MSR” behavior under selected machine/CPU mode.
- **Integration role:** Negative side of enabled/disabled diff testing.
- **Risks:** Easy to misread as full CPUID dump; it is only a mask subset.
- **Study notes:** Track alongside `enabled.xml` to understand effective guest-visible surface.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-9-9950X-16-Core-enabled.xml`
- **Purpose:** Features QEMU enables/exposes for Ryzen 9950X test profile.
- **Important symbols/configuration:** CPUID leaves show AVX512-family, extended AMD leaves, and feature bits now visible.
- **Dependencies:** QEMU CPU model policy and feature gating.
- **Integration role:** Positive side of enabled/disabled reconciliation tests.
- **Risks:** Bit-level regressions are hard to spot without automated diffing.
- **Study notes:** Compare with host.xml/guest.xml to verify intended policy translation.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-9-9950X-16-Core-guest.xml`
- **Purpose:** Expected libvirt guest CPU XML for this Ryzen case.
- **Important symbols/configuration:** `mode='custom' match='exact'`, model `EPYC-Turin`, many `policy='require'` AMD/security features, explicit `disable` for `pcid` and `la57`.
- **Dependencies:** libvirt CPU model resolver and feature policy serializer.
- **Integration role:** Canonical expected guest definition emitted/validated by tests.
- **Risks:** Over-constrained `match='exact'` can fail across QEMU/version changes.
- **Study notes:** Shows intentional cross-vendor abstractions (EPYC-Turin model used for Ryzen host).

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-9-9950X-16-Core-host.xml`
- **Purpose:** Expected normalized host CPU XML.
- **Important symbols/configuration:** Host model `EPYC-Rome-v5`; signature `family 26 model 68`; extensive modern AMD features incl. AVX512 and mitigation flags.
- **Dependencies:** libvirt host-model selection rules and CPU map database.
- **Integration role:** Intermediate/expected host representation before guest policy shaping.
- **Risks:** Model naming may lag architecture reality; mismatch can cause confusing diffs.
- **Study notes:** Useful for tracing which host features are later dropped/required in guest.xml.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-9-9950X-16-Core-json.xml`
- **Purpose:** Guest CPU XML derived specifically from JSON path tests.
- **Important symbols/configuration:** Smaller required set (`x2apic`, `spec-ctrl`, `virt-ssbd`, etc.) plus `disable` `pcid`/`la57`.
- **Dependencies:** JSON-to-libvirt feature translation path.
- **Integration role:** Verifies JSON-driven generation differs (intentionally) from full host/guest pipeline.
- **Risks:** Divergence from `*-guest.xml` can be mistaken for regression if test intent is unclear.
- **Study notes:** This file is a reduced assertion surface for targeted JSON checks.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-9-9950X-16-Core.json`
- **Purpose:** Full QEMU JSON fixture for Ryzen 9950X.
- **Important symbols/configuration:** `model-expansion` with very large `props`; `definitions` includes newer models (e.g., `EPYC-Turin`, `GraniteRapids`, `SierraForest`) and `deprecated` field.
- **Dependencies:** Updated QEMU CPU model schema (new feature keys and model generations).
- **Integration role:** Regression anchor for newer x86 feature taxonomy and model availability.
- **Risks:** Schema evolution (`deprecated`, new flags) can break older parsers; duplicate aliases need normalization.
- **Study notes:** Compared to 3900X JSON, this captures modern AVX512/Hyper-V/KVM exposure complexity.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-9-9950X-16-Core.sig`
- **Purpose:** Signature fixture for Ryzen 9950X.
- **Important symbols/configuration:** `b40f40`; `family 26`, `model 68`, `stepping 0`.
- **Dependencies:** Signature extraction from CPUID EAX.
- **Integration role:** Fast identity check in test pipeline.
- **Risks:** Any mismatch with paired XML implies fixture inconsistency.
- **Study notes:** Confirms Zen5-era family/model used in the other 9950X artifacts.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Ryzen-9-9950X-16-Core.xml`
- **Purpose:** Raw CPUID/MSR capture for Ryzen 9950X host.
- **Important symbols/configuration:** Broad leaf coverage (`0x0`..`0x80000028`), multiple XSAVE subleaves, MSRs `0xcf` and `0x10a`.
- **Dependencies:** Accurate CPUID dump tooling and libvirt parser.
- **Integration role:** Ground truth for deriving disabled/enabled/host/guest fixtures.
- **Risks:** High-density leaves are fragile to transcription errors.
- **Study notes:** New AMD extended leaves (`0x80000021+`) drive many modern feature flags.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-5110-guest.xml`
- **Purpose:** Expected guest CPU definition for legacy Xeon 5110.
- **Important symbols/configuration:** Model `Conroe`, Intel vendor, small classic feature set (`vmx`, `tm2`, `dca`, `pbe`).
- **Dependencies:** Legacy x86 CPU map in libvirt.
- **Integration role:** Backward-compatibility test for old Intel generations.
- **Risks:** Legacy feature names may be removed/renamed in modern code paths.
- **Study notes:** Good contrast against modern SierraForest/Granite fixtures.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-5110-host.xml`
- **Purpose:** Expected host XML normalization for Xeon 5110.
- **Important symbols/configuration:** Model `Conroe-v1`; signature `6/15/6`; same feature list as guest.
- **Dependencies:** Host detection and model mapping logic.
- **Integration role:** Verifies host and guest exact-match behavior for simple legacy CPUs.
- **Risks:** Minor alias/model-version changes (`Conroe` vs `Conroe-v1`) can fail strict tests.
- **Study notes:** Minimal example of deterministic mapping.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-5110.sig`
- **Purpose:** Signature fixture for Xeon 5110.
- **Important symbols/configuration:** `0006f6`; `family 6`, `model 15`, `stepping 6`.
- **Dependencies:** Signature parsing.
- **Integration role:** Identity checkpoint for legacy Intel case.
- **Risks:** Low; mostly format sensitivity.
- **Study notes:** Matches CPUID leaf `0x1` EAX in the XML dump.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-5110.xml`
- **Purpose:** Raw CPUID dump for Xeon 5110.
- **Important symbols/configuration:** Limited leaves (`0x0`..`0xa`, `0x80000008`) and no advanced modern features.
- **Dependencies:** CPUID parser and legacy leaf handling.
- **Integration role:** Baseline legacy hardware fixture ensuring old paths remain functional.
- **Risks:** Older leaf semantics can be mishandled if code assumes modern leaves exist.
- **Study notes:** Vendor string and brand string decoding are straightforward sanity checks.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-6731E-disabled.xml`
- **Purpose:** QEMU-disabled feature/MSR subset for Xeon 6731E scenario.
- **Important symbols/configuration:** Includes CPUID leaves and MSRs (`0xcf`, `0x10a`) reduced by policy.
- **Dependencies:** QEMU filtering policy for selected model/machine.
- **Integration role:** Negative delta in feature exposure tests.
- **Risks:** Partial datasets can be misapplied as complete host state.
- **Study notes:** Pair with `enabled.xml` for net feature set derivation.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-6731E-enabled.xml`
- **Purpose:** QEMU-enabled feature/MSR subset for Xeon 6731E.
- **Important symbols/configuration:** Feature-rich CPUID bits plus many PT/LBR-related MSRs (`0x480+` series).
- **Dependencies:** QEMU MSR exposure and CPUID bit synthesis.
- **Integration role:** Positive delta for JSON/XML consistency checks.
- **Risks:** MSR semantics are platform-specific and easy to misinterpret.
- **Study notes:** Presence of many security/trace controls reflects modern Intel virtualization stack.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-6731E-guest.xml`
- **Purpose:** Expected guest XML for SierraForest profile.
- **Important symbols/configuration:** Model `SierraForest`, many `require` features and a very large `disable` list for VMX sub-capabilities.
- **Dependencies:** libvirt feature policy engine and Intel VMX subfeature naming.
- **Integration role:** Stress test for large policy sets and VMX granular toggles.
- **Risks:** Long manual lists are brittle; omission/typo causes subtle mismatches.
- **Study notes:** Demonstrates explicit disabling of nested-virtualization-related controls.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-6731E-host.xml`
- **Purpose:** Expected host XML for Xeon 6731E.
- **Important symbols/configuration:** Model `Snowridge-v1`; signature `6/175/3`; includes AVX/AVX2 and many security mitigations.
- **Dependencies:** CPU map classification and feature normalization.
- **Integration role:** Host-side reference before guest shaping.
- **Risks:** Host model label (`Snowridge-v1`) may not intuitively match marketing name, causing confusion.
- **Study notes:** Useful for tracing which host features are filtered out in guest policies.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-6731E-json.xml`
- **Purpose:** JSON-path expected guest XML for Xeon 6731E.
- **Important symbols/configuration:** Requires mixed vendor-neutral + mitigation + VMX capability flags.
- **Dependencies:** JSON parser path for feature extraction.
- **Integration role:** Ensures JSON-derived CPU config matches expected policy subset.
- **Risks:** Includes AMD-named mitigations (`amd-stibp`, `amd-ssbd`) in Intel case; requires clear normalization rules.
- **Study notes:** Indicates feature taxonomy is capability-oriented, not strictly vendor-labeled.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-6731E.json`
- **Purpose:** Full QEMU JSON fixture for Xeon 6731E.
- **Important symbols/configuration:** `model-expansion` with extensive VMX and mitigation flags; `definitions` catalog includes modern families and `deprecated` metadata.
- **Dependencies:** Current QEMU schema and libvirt feature alias handling.
- **Integration role:** High-coverage regression source for Intel + hypervisor-visible feature interactions.
- **Risks:** Massive surface area increases chance of parser drift and alias mismatch.
- **Study notes:** Compare unavailable-feature sets across models to understand libvirt model compatibility logic.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-6731E.sig`
- **Purpose:** Signature fixture for Xeon 6731E.
- **Important symbols/configuration:** `0a06f3`; `family 6`, `model 175`, `stepping 3`.
- **Dependencies:** CPUID signature extraction.
- **Integration role:** Quick signature assertion in tests.
- **Risks:** Low; mostly formatting consistency.
- **Study notes:** Confirms mapping basis for `Snowridge` classification.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-6731E.xml`
- **Purpose:** Raw CPUID/MSR dump for Xeon 6731E.
- **Important symbols/configuration:** Very broad leaf coverage (`0x0`..`0x23`, `0x1f`, `0x80000008`) plus key MSRs `0xcf`, `0x10a`.
- **Dependencies:** Dump fidelity and parser support for many modern leaves.
- **Integration role:** Primary source backing host/guest/enabled/disabled/json artifacts.
- **Risks:** Complex topology/perf leaves are easy to parse incorrectly.
- **Study notes:** Includes modern deterministic topology (`0x1f`) and extended feature leaves critical for virtualization policy.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-6788P-disabled.xml`
- **Purpose:** QEMU-disabled subset for Xeon 6788P.
- **Important symbols/configuration:** Disabled CPUID leaves and MSRs including PT/LBR control registers.
- **Dependencies:** QEMU feature filtering policy.
- **Integration role:** Negative delta counterpart for 6788P tests.
- **Risks:** MSR deltas can be platform/microcode sensitive.
- **Study notes:** Similar structure to 6731E disabled fixture, with extra MSR gating.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-6788P-enabled.xml`
- **Purpose:** QEMU-enabled subset for Xeon 6788P.
- **Important symbols/configuration:** Enables AVX10-related CPUID visibility and PT/LBR MSRs.
- **Dependencies:** QEMU model exposure for GraniteRapids-era features.
- **Integration role:** Positive delta used to validate enabled mask correctness.
- **Risks:** Rapidly evolving AVX10 flags may change across QEMU revisions.
- **Study notes:** Presence of `0x24` leaf and AVX10 bits marks newer Intel generation behavior.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-6788P-guest.xml`
- **Purpose:** Expected guest XML for GraniteRapids profile.
- **Important symbols/configuration:** Requires AVX10 (`avx10-128/256/512`), security flags, and selected VMX features; disables TSX/HLE/RTM and many VMX subfeatures.
- **Dependencies:** libvirt exact-match CPU policy + Intel advanced feature namespace.
- **Integration role:** End-state guest policy assertion for very new Intel CPU class.
- **Risks:** Large require/disable matrix is fragile and difficult to maintain manually.
- **Study notes:** Encodes deliberate tradeoff: expose new ISA while suppressing risky/unsupported VMX details.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-6788P-host.xml`
- **Purpose:** Expected host XML normalization for Xeon 6788P.
- **Important symbols/configuration:** Model `Icelake-Server-v2`; signature `6/173/1`; extensive AVX10/AMX/mitigation and selected VMX capabilities listed.
- **Dependencies:** CPU model mapping database and feature resolver.
- **Integration role:** Host reference used to derive guest constraints.
- **Risks:** Model label may appear older than feature set, so mapping intent must be understood as compatibility-oriented.
- **Study notes:** Good example of host model abstraction not equal to marketing generation.

## FILE: `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-6788P-json.xml`
- **Purpose:** JSON-path expected guest XML for 6788P.
- **Important symbols/configuration:** Requires AVX10/security/mitigation features; disables `hle`, `rtm`, `taa-no`.
- **Dependencies:** JSON-to-CPU-XML conversion path.
- **Integration role:** Focused assertion set for JSON-derived policy output.
- **Risks:** Differences vs full `*-guest.xml` may be mistaken for inconsistency without test-scope awareness.
- **Study notes:** Concise subset emphasizes migration/security-relevant capability flags.

