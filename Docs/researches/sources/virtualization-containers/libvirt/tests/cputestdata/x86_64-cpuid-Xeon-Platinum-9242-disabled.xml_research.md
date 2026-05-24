# Research: sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Platinum-9242-disabled.xml

Source group: `group-029700-9724185f0f15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6530.json`
- **Purpose/role:** QEMU `query-cpu-model-expansion` + `query-cpu-definitions` fixture for a modern Xeon Gold 6530; used to validate libvirt CPU feature parsing/model matching against a high-feature Intel host.
- **Key symbols/config:** Huge `props` map (`model-id`, `family=6`, `model=207`, `stepping=2`) with dense VMX, AVX-512, AMX, mitigation, KVM, and Hyper-V flags; second object enumerates model catalog, migration-safety, deprecation, and `unavailable-features`.
- **Deps/risks/study notes:** Depends on QEMU CPU property naming stability; risk from duplicated aliases (`sse4.1/sse4-1/sse4_1`, `kvm_asyncpf` variants) and two top-level JSON objects in one file (reader must expect stream-style records).

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6530.sig`
- **Purpose/role:** Compact CPU signature fixture for quick model identity checks.
- **Key symbols/config:** Signature `0c06f2`, `family 6`, `model 207`, `stepping 2`.
- **Deps/risks/study notes:** Must stay consistent with the paired raw CPUID XML and JSON-expanded model fields.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Gold-6530.xml`
- **Purpose/role:** Ground-truth CPUID/MSR dump for Xeon Gold 6530 used as source input for feature derivation tests.
- **Key symbols/config:** Broad leaf coverage (`0x0..0x20`, `0x80000000+`, vendor-specific ranges) plus MSRs `0xcf` and `0x10a`.
- **Deps/risks/study notes:** Decoder logic depends on precise per-leaf bit mapping; high-leaf coverage makes this file useful for regression testing new CPU flag decoders.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Platinum-8268-disabled.xml`
- **Purpose/role:** Encodes feature bits QEMU intentionally masks/turns off for this CPU scenario.
- **Key symbols/config:** Limited CPUID leaves (`0x1`, `0x7`, `0xf:1`, `0x80000007`) and `MSR 0x10a`.
- **Deps/risks/study notes:** Must be interpreted together with `-enabled.xml`; drift here breaks “enabled vs disabled delta” assertions.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Platinum-8268-enabled.xml`
- **Purpose/role:** Complementary fixture listing features QEMU enables.
- **Key symbols/config:** CPUID leaves `0x1`, `0x6`, `0x7`, `0xd:1`, `0x80000001`, and `MSR 0x10a`.
- **Deps/risks/study notes:** Semantic pairing with `-disabled.xml`; risk if masks overlap unexpectedly or if QEMU default policy changes.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Platinum-8268-guest.xml`
- **Purpose/role:** Expected libvirt guest CPU XML (`mode=custom`, `match=exact`) for this host.
- **Key symbols/config:** Base model `Cascadelake-Server`, vendor `Intel`, many `policy='require'` flags (MPX, Intel PT, mitigations, cache-monitoring features).
- **Deps/risks/study notes:** Depends on libvirt CPU map naming; strict `exact` match makes this sensitive to any feature rename/removal.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Platinum-8268-host.xml`
- **Purpose/role:** Canonical host capability output fixture.
- **Key symbols/config:** `model=Cascadelake-Server-v1`, signature `(6,85,6)`, feature list largely mirroring guest required set.
- **Deps/risks/study notes:** Host/guest parity here validates baseline mapping for Cascade Lake v1.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Platinum-8268-json.xml`
- **Purpose/role:** Expected CPU XML generated from JSON-derived expansion path.
- **Key symbols/config:** Reduced required set (`hypervisor`, `ss`, `tsc_adjust`, `mpx`, `umip`, `pku`, `xsaves`, mitigations).
- **Deps/risks/study notes:** Cross-checks that JSON path and CPUID path stay coherent but not identical in verbosity.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Platinum-8268.json`
- **Purpose/role:** QEMU model-expansion + definitions fixture for Xeon 8268 generation.
- **Key symbols/config:** `model-id` set to Xeon Platinum 8268; broad feature props plus model-definition list.
- **Deps/risks/study notes:** Contains `unavailable-features` entries with empty strings in some models, useful for robustness testing parser sanitization.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Platinum-8268.sig`
- **Purpose/role:** Signature checksum fixture.
- **Key symbols/config:** `050656`, `family 6`, `model 85`, `stepping 6`.
- **Deps/risks/study notes:** Should match `cpuid eax=0x00050656` in raw XML.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Platinum-8268.xml`
- **Purpose/role:** Raw CPUID/MSR capture for 8268.
- **Key symbols/config:** Leaves through `0x16` and extended leaves; includes `MSR 0x10a=0x2b`.
- **Deps/risks/study notes:** Baseline for deriving `Cascadelake-Server-v1` identity and feature matrix.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Platinum-9242-disabled.xml`
- **Purpose/role:** QEMU-disabled feature snapshot for 9242 tests.
- **Key symbols/config:** Similar disabled-leaf pattern as other Cascade Lake fixtures; no extra MSR block besides CPUID set.
- **Deps/risks/study notes:** Designed to diff against `-enabled.xml`; missing or extra leafs can hide policy regressions.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Platinum-9242-enabled.xml`
- **Purpose/role:** QEMU-enabled feature snapshot for 9242.
- **Key symbols/config:** CPUID plus extensive MSR set (`0x10a`, `0x480`, `0x485`, `0x48b..0x491`) for capability controls.
- **Deps/risks/study notes:** MSR-heavy fixture stresses non-CPUID feature plumbing and mitigation/control-state handling.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Platinum-9242-guest.xml`
- **Purpose/role:** Expected exact guest model XML for 9242.
- **Key symbols/config:** `Cascadelake-Server` with same core mitigation/perf set as 8268 plus `tsx-ctrl` required.
- **Deps/risks/study notes:** Tracks stepping-level security/control differences versus 8268 fixture set.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Platinum-9242-host.xml`
- **Purpose/role:** Host capability fixture for 9242.
- **Key symbols/config:** `Cascadelake-Server-v1`, signature `(6,85,7)`, includes `tsx-ctrl`.
- **Deps/risks/study notes:** Stepping bump from 8268 is important for mitigation feature expectations.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Platinum-9242-json.xml`
- **Purpose/role:** JSON-derived expected guest feature set, emphasizing virtualization capability bits.
- **Key symbols/config:** Large VMX subfeature block (EPT/VPID/INVEPT/INVVPID/exit controls/etc.) plus mitigation flags.
- **Deps/risks/study notes:** High cardinality makes this a key regression guard for VMX property name mapping.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Platinum-9242.json`
- **Purpose/role:** Expanded model + definitions for 9242 scenario.
- **Key symbols/config:** `model-id` 9242, `model=85/stepping=7`, many VMX and mitigation flags enabled.
- **Deps/risks/study notes:** Like other modern fixtures, dual-object JSON stream and alias-like duplicate keys require tolerant consumers.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Platinum-9242.sig`
- **Purpose/role:** Signature identity fixture.
- **Key symbols/config:** `050657`, `family 6`, `model 85`, `stepping 7`.
- **Deps/risks/study notes:** Used to separate closely related Cascade Lake stepping behavior in tests.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Platinum-9242.xml`
- **Purpose/role:** Full raw CPUID/MSR source data for 9242.
- **Key symbols/config:** Wider topology leaves (`0x1f` levels) and `MSR 0x10a=0xab`.
- **Deps/risks/study notes:** Critical for validating topology parsing and mitigation extraction.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Silver-4214R-disabled.xml`
- **Purpose/role:** QEMU-disabled features for 4214R path.
- **Key symbols/config:** Disabled CPUID subset similar to Cascade Lake family.
- **Deps/risks/study notes:** Pair with enabled file to verify policy deltas for a lower-tier SKU.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Silver-4214R-enabled.xml`
- **Purpose/role:** QEMU-enabled features for 4214R.
- **Key symbols/config:** Enabled CPUID set plus MSRs `0x10a` and `0x480..0x491`.
- **Deps/risks/study notes:** Includes control-state MSRs that can differ by microcode/security profile; sensitive fixture.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Silver-4214R-guest.xml`
- **Purpose/role:** Expected exact guest CPU for 4214R.
- **Key symbols/config:** `Cascadelake-Server` requires mitigations (`pschange-mc-no`, `rfds-no`) and explicitly disables `hle`/`rtm`.
- **Deps/risks/study notes:** Disable directives are as important as require directives; tests TSX-off policy.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Silver-4214R-host.xml`
- **Purpose/role:** Host capability fixture for 4214R.
- **Key symbols/config:** `Cascadelake-Server-v3`, signature `(6,85,7)`, includes `rfds-no`/`pschange-mc-no`/`tsx-ctrl`.
- **Deps/risks/study notes:** Model v3 reflects newer mitigation baseline than v1 fixtures.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Silver-4214R-json.xml`
- **Purpose/role:** JSON-path expected XML with extensive VMX and mitigation feature requirements.
- **Key symbols/config:** Requires VMX control granularity (`vmx-entry/exit-*`, EPT, VPID, scaling) and disables `hle`/`rtm`.
- **Deps/risks/study notes:** One of the densest VMX assertions; ideal for catching CPU-map/key rename regressions.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Silver-4214R.json`
- **Purpose/role:** Model expansion/definitions fixture for 4214R.
- **Key symbols/config:** Very large `props`, modern mitigation flags (`rfds-no`, `pschange-mc-no`), Hyper-V/KVM knobs, VMX control booleans.
- **Deps/risks/study notes:** Mixed vendor-named mitigation flags (`amd-*` on Intel context) highlight that fields represent generic CPUID vocabulary, not strict vendor provenance.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Silver-4214R.sig`
- **Purpose/role:** Signature identity fixture.
- **Key symbols/config:** `050657` with family/model/stepping `(6,85,7)`.
- **Deps/risks/study notes:** Same signature class as 9242; differentiation comes from broader feature set/model mapping.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-Silver-4214R.xml`
- **Purpose/role:** Raw CPUID/MSR snapshot for Xeon Silver 4214R.
- **Key symbols/config:** Includes `MSR 0xcf` and `0x10a`; CPUID leaves through `0x16` and extended blocks.
- **Deps/risks/study notes:** Supports validation of TSX/mitigation and topology differences versus Platinum siblings.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-W3520-disabled.xml`
- **Purpose/role:** Legacy Nehalem-era disabled-feature mask fixture.
- **Key symbols/config:** Minimal leaves (`0x1`, `0x80000007`) only.
- **Deps/risks/study notes:** Small surface area, but useful for backward-compat policy checks.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-W3520-enabled.xml`
- **Purpose/role:** Legacy enabled-feature mask fixture.
- **Key symbols/config:** CPUID leaves `0x1`, `0x7`, `0x80000001`; very limited modern flags.
- **Deps/risks/study notes:** Captures pre-AVX generation behavior; good contrast against modern fixtures.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-W3520-guest.xml`
- **Purpose/role:** Expected guest CPU XML for W3520.
- **Key symbols/config:** Base model `Nehalem`, requires classic features plus `rdtscp`/`invtsc`.
- **Deps/risks/study notes:** Explicitly old model family ensures legacy compatibility in CPU mapping code.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-W3520-host.xml`
- **Purpose/role:** Host capability fixture for W3520.
- **Key symbols/config:** `Nehalem-v1`, signature `(6,26,5)` with concise feature set.
- **Deps/risks/study notes:** Host/guest lists are tightly aligned; easy sanity target for parser changes.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-W3520-json.xml`
- **Purpose/role:** JSON-derived expected XML (short form) for W3520.
- **Key symbols/config:** Requires `x2apic`, `hypervisor`, `vme`, `ss`, `tsc_adjust`, `rdtscp`.
- **Deps/risks/study notes:** Not a full host mirror; tests targeted translation subset from JSON props.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-W3520.json`
- **Purpose/role:** Legacy model-expansion JSON fixture.
- **Key symbols/config:** `model-id` W3520, many modern fields false, basic x86 feature baseline and `hypervisor=true`.
- **Deps/risks/study notes:** Good canary for default/absent-feature handling in old CPUs; feature absence should not mis-map model class.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-W3520.sig`
- **Purpose/role:** Signature fixture for W3520.
- **Key symbols/config:** `0106a5`, `family 6`, `model 26`, `stepping 5`.
- **Deps/risks/study notes:** Must correspond to `cpuid(1).eax` in raw dump.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-W3520.xml`
- **Purpose/role:** Full CPUID capture for Nehalem-era Xeon.
- **Key symbols/config:** Limited leaves (up to `0xb` plus extended) and no MSR section.
- **Deps/risks/study notes:** Useful baseline for testing parser behavior when modern leaves are absent.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-X5460-guest.xml`
- **Purpose/role:** Expected guest CPU XML for older Penryn-class Xeon X5460.
- **Key symbols/config:** `model=Penryn`, Intel vendor, classic feature list (no modern mitigation flags).
- **Deps/risks/study notes:** Ensures legacy CPU map entries are still resolvable in exact mode.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-X5460-host.xml`
- **Purpose/role:** Host capability fixture for X5460.
- **Key symbols/config:** `Penryn-v1`, signature `(6,23,6)`, features mirror guest requirements.
- **Deps/risks/study notes:** Minimal host/guest delta indicates stable old-model mapping expectation.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-X5460.sig`
- **Purpose/role:** Signature identity file.
- **Key symbols/config:** `010676`, `family 6`, `model 23`, `stepping 6`.
- **Deps/risks/study notes:** Simple integrity link between raw CPUID and mapped model.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-X5460.xml`
- **Purpose/role:** Raw CPUID dump for X5460.
- **Key symbols/config:** Pre-Nehalem era leaf profile; no advanced VMX subfeature leaves or MSRs.
- **Deps/risks/study notes:** Critical for long-tail regression coverage on older Intel generations.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-w7-3465X-disabled.xml`
- **Purpose/role:** QEMU-disabled features fixture for a very modern Xeon w7 platform.
- **Key symbols/config:** Includes CPUID leaves `0x7` subleaf `2`, plus MSRs `0xcf` and `0x10a`.
- **Deps/risks/study notes:** Advanced mitigation/feature bits disabled here must align with explicit guest `disable` policies.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-w7-3465X-enabled.xml`
- **Purpose/role:** Enabled-feature counterpart for w7-3465X.
- **Key symbols/config:** Rich CPUID feature blocks (`0x7` with high bits), `0x7:1`, extended leaves, and many MSRs (`0x480..0x491`).
- **Deps/risks/study notes:** High complexity makes this fixture sensitive to microcode/QEMU default updates.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-w7-3465X-guest.xml`
- **Purpose/role:** Expected exact guest CPU model for workstation/server-class modern Intel.
- **Key symbols/config:** Base model `SapphireRapids`; large required mitigation/CET/AMX-adjacent control set; explicit disable of `hle`, `rtm`, `taa-no`.
- **Deps/risks/study notes:** Combines feature enables and explicit disables to assert hardened policy, not merely capability presence.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-w7-3465X-host.xml`
- **Purpose/role:** Host capability fixture for w7-3465X sample.
- **Key symbols/config:** Host mapped as `Icelake-Server-v2`, signature `(6,143,6)`, very large modern feature list (AMX, CET, serialize/fsr* family, mitigations).
- **Deps/risks/study notes:** Notably host model label vs guest base model (`SapphireRapids`) shows libvirt compatibility-baseline behavior rather than literal marketing name mapping.

## `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Xeon-w7-3465X-json.xml`
- **Purpose/role:** JSON-derived expected XML for w7-3465X with strong VMX assertion coverage.
- **Key symbols/config:** Requires extensive VMX control matrix, modern mitigations, and disables TSX-related flags.
- **Deps/risks/study notes:** Acts as a stress test for CPU-feature canonicalization and VMX subfeature exposure policy in JSON translation path.

