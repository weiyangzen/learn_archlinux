# Research: sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7601-32-Core-ibpb-disabled.xml

Source group: `group-029694-2af8885a4672`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core2-E6850-host.xml`
- **Purpose:** Canonical libvirt “detected host CPU” fixture for Core2 E6850.
- **Key config:** `model=Conroe-v1`, Intel vendor, signature `family 6 / model 15 / stepping 11`, legacy feature set (`vmx`, `smx`, `ht`, `cx16`, etc.).
- **Dependencies/integration:** Consumed by libvirt CPU compare/baseline tests against raw CPUID and guest policy XML.
- **Risks/study notes:** Contains features that later JSON expansion may mask/disable (`vmx`, `monitor`, etc.); useful for host-vs-virtualized drift analysis.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core2-E6850-json.xml`
- **Purpose:** Expected CPU XML produced from QEMU JSON model expansion path.
- **Key config:** `mode='custom'`, `match='exact'`, `model=Conroe`, requires `x2apic`, `tsc-deadline`, `hypervisor`, `tsc_adjust`.
- **Dependencies/integration:** Validates libvirt’s JSON-to-CPU-XML translation, not raw bare-metal capability.
- **Risks/study notes:** Includes synthetic virtualization features absent from original Core2 hardware; easy to misread as physical CPU truth.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core2-E6850.json`
- **Purpose:** QEMU `model-expansion` response fixture for the E6850 test case.
- **Key config:** Large `props` map with alias keys (`sse4_1`, `sse4-1`, `sse4.1`), KVM/hypervisor bits enabled, many legacy bits false.
- **Dependencies/integration:** Input for libvirt JSON parsing and feature normalization logic.
- **Risks/study notes:** Mixed naming styles (`-`, `_`, `.`) and duplicated semantics are parser edge cases.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core2-E6850.sig`
- **Purpose:** Compact signature fixture extracted from CPUID(1).EAX.
- **Key config:** Hex signature `0006fb` and decoded family/model/stepping.
- **Dependencies/integration:** Cross-check file for `*.xml`/`*-host.xml` signature consistency.
- **Risks/study notes:** Fast sanity target when debugging model detection regressions.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core2-E6850.xml`
- **Purpose:** Raw CPUID dump fixture for E6850.
- **Key config:** Enumerates leaves `0x0..0xA`, extended leaves `0x80000000+`, brand string leaves, cache/topology values.
- **Dependencies/integration:** Ground truth for libvirt x86 decoder; compared with generated host/guest descriptors.
- **Risks/study notes:** Presence/absence of specific leaves affects inferred features; leaf coverage differs from modern CPUs.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core2-Q9500-guest.xml`
- **Purpose:** Expected guest CPU policy for Core2 Q9500 scenario.
- **Key config:** `model=Penryn`, requires virtualization-relevant features incl. `xsave`/`osxsave`.
- **Dependencies/integration:** Validates guest capability synthesis from host model.
- **Risks/study notes:** “Require” policy is strict; missing one bit should fail compatibility.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core2-Q9500-host.xml`
- **Purpose:** Host CPU descriptor fixture for Q9500.
- **Key config:** `model=Penryn-v1`, signature `6/23/10`, features aligned with guest fixture.
- **Dependencies/integration:** Reference host side for compare tests.
- **Risks/study notes:** Tight coupling with guest fixture; accidental feature drift breaks exact-match tests.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core2-Q9500.sig`
- **Purpose:** CPUID signature summary for Q9500.
- **Key config:** `01067a`, family/model/stepping decode.
- **Dependencies/integration:** Used for quick validation of parser decode.
- **Risks/study notes:** Should match CPUID EAX in raw dump exactly.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Core2-Q9500.xml`
- **Purpose:** Raw CPUID record for Q9500.
- **Key config:** Adds `0x0d` xsave-related leaves compared to older Core2 case.
- **Dependencies/integration:** Decoder fixture for Intel Penryn-era feature extraction.
- **Risks/study notes:** Good comparative sample vs E6850 to study xsave-era transition.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7502-32-Core-disabled.xml`
- **Purpose:** Delta fixture listing features QEMU masks/clears.
- **Key config:** Only disabled bits across selected leaves (`0x1`, `0x7`, `0x80000001`, etc.).
- **Dependencies/integration:** Applied with enabled set to reconstruct virtual CPU behavior.
- **Risks/study notes:** Interpreting in isolation is misleading; must pair with `*-enabled.xml`.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7502-32-Core-enabled.xml`
- **Purpose:** Delta fixture for features QEMU forces on.
- **Key config:** Enabled CPUID masks and MSR `0x10a` value.
- **Dependencies/integration:** Complements disabled delta for QEMU filtering tests.
- **Risks/study notes:** MSR inclusion means tests cover beyond CPUID bitmaps.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7502-32-Core-guest.xml`
- **Purpose:** Guest CPU policy for EPYC Rome.
- **Key config:** `model=EPYC-Rome`; long required list (virt/security/topology flags).
- **Dependencies/integration:** Validates libvirt’s guest model generation for Rome class.
- **Risks/study notes:** Includes features not present in host fixture (policy may reflect virtual model guarantees).

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7502-32-Core-host.xml`
- **Purpose:** Host descriptor for EPYC 7502.
- **Key config:** `EPYC-Rome-v5`, signature `23/49/0`, curated feature subset.
- **Dependencies/integration:** Source baseline for guest model derivation tests.
- **Risks/study notes:** Host list is intentionally smaller than guest+JSON universe.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7502-32-Core-json.xml`
- **Purpose:** Expected XML from JSON expansion path.
- **Key config:** Requires virtualization/security bits (`spec-ctrl`, `stibp`, `arch-capabilities`, `virt-ssbd`, etc.).
- **Dependencies/integration:** Asserts libvirt’s interpretation of expanded QEMU feature model.
- **Risks/study notes:** Security-feature expectations are version-sensitive across QEMU/libvirt.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7502-32-Core.json`
- **Purpose:** Massive QEMU fixture: model expansion + CPU definitions list.
- **Key config:** First JSON object is `model-expansion`; second is `definitions` (many CPU aliases/versions).
- **Dependencies/integration:** Exercises parser for large payloads and model catalog handling.
- **Risks/study notes:** File contains **two top-level JSON documents**; naive single-doc parsers fail.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7502-32-Core.sig`
- **Purpose:** Signature summary for EPYC 7502.
- **Key config:** `830f10` => family 23, model 49, stepping 0.
- **Dependencies/integration:** Checks consistency among host/raw/JSON-derived identity.
- **Risks/study notes:** Useful anchor when comparing Rome vs Milan/Genoa fixtures.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7502-32-Core.xml`
- **Purpose:** Full CPUID+MSR dump for EPYC 7502.
- **Key config:** Extensive standard+extended leaves (`0x80000020` range) and `msr 0x10a`.
- **Dependencies/integration:** Primary truth source for AMD Rome decoding tests.
- **Risks/study notes:** Rich topology/cache/security leaves; good reference for modern AMD parsing paths.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7601-32-Core-disabled.xml`
- **Purpose:** QEMU-disabled feature delta for EPYC 7601 baseline.
- **Key config:** Disabled masks include xsave subleaf and AMD extended leaves.
- **Dependencies/integration:** Used with enabled delta to verify virtualized EPYC-v1 behavior.
- **Risks/study notes:** Similar shape to other disabled fixtures; avoid copy/paste confusion across generations.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7601-32-Core-enabled.xml`
- **Purpose:** QEMU-enabled feature delta for EPYC 7601 baseline.
- **Key config:** Enables hypervisor-visible bits and xsave subleaf flags.
- **Dependencies/integration:** Paired delta for QEMU feature-masking unit tests.
- **Risks/study notes:** Feature masks differ subtly from IBPB variant fixtures.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7601-32-Core-guest.xml`
- **Purpose:** Guest policy for EPYC-v1 model.
- **Key config:** Requires virtualization stack features (`npt`, `nrip-save`, `avic`, etc.).
- **Dependencies/integration:** Asserts expected guest-facing capability set.
- **Risks/study notes:** Long required list makes regressions noisy but precise.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7601-32-Core-host.xml`
- **Purpose:** Host descriptor for EPYC 7601.
- **Key config:** `EPYC-v1`, signature `23/1/2`, broad AMD virtualization feature set.
- **Dependencies/integration:** Baseline for guest and JSON projections.
- **Risks/study notes:** Acts as “pre-IBPB” style comparison with `-ibpb-host.xml`.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7601-32-Core-ibpb-disabled.xml`
- **Purpose:** Disabled delta for IBPB-specific EPYC variant.
- **Key config:** Similar to non-IBPB but includes changed `0x80000001.edx` masking pattern.
- **Dependencies/integration:** Supports security-mitigation model variant testing.
- **Risks/study notes:** Small bit-level differences drive model identity changes.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7601-32-Core-ibpb-enabled.xml`
- **Purpose:** Enabled delta for IBPB variant.
- **Key config:** Modified extended-leaf values vs non-IBPB file; includes `0x80000008` change.
- **Dependencies/integration:** Confirms QEMU toggles for EPYC-IBPB model.
- **Risks/study notes:** Easy to overlook because structure mirrors non-IBPB enabled file.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7601-32-Core-ibpb-guest.xml`
- **Purpose:** Guest policy for `EPYC-IBPB`.
- **Key config:** Same core requirements plus explicit `policy='disable' name='rdtscp'`.
- **Dependencies/integration:** Tests negative policy handling in guest CPU XML generation.
- **Risks/study notes:** Disable directives are critical edge cases for compatibility logic.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7601-32-Core-ibpb-host.xml`
- **Purpose:** Host descriptor aligned to `EPYC-v5` mapping in this test context.
- **Key config:** Smaller feature list than non-IBPB host fixture.
- **Dependencies/integration:** Validates mapping to newer EPYC model alias/version.
- **Risks/study notes:** Apparent “missing” features are intentional for model versioning.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7601-32-Core-ibpb-json.xml`
- **Purpose:** JSON-expansion expected XML for EPYC-IBPB.
- **Key config:** Requires virtual bits; disables `svm`, `rdtscp`, and `monitor`.
- **Dependencies/integration:** Exercises mixed require/disable policy synthesis.
- **Risks/study notes:** Confirms libvirt can intentionally hide virtualization primitives from guest spec.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7601-32-Core-ibpb.json`
- **Purpose:** QEMU expansion+definitions fixture for EPYC-IBPB case.
- **Key config:** Two JSON docs; model props include `ibpb=true`, `rdtscp=false`, `svm=false`.
- **Dependencies/integration:** Parsing and policy materialization source.
- **Risks/study notes:** Dual-document layout + mixed alias keys remains parser hazard.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7601-32-Core-ibpb.sig`
- **Purpose:** Signature summary for EPYC IBPB raw fixture.
- **Key config:** `800f12`, family 23/model 1/stepping 2.
- **Dependencies/integration:** Identity check for IBPB variant.
- **Risks/study notes:** Signature matches non-IBPB CPU; distinction is feature policy, not family/model.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7601-32-Core-ibpb.xml`
- **Purpose:** Raw CPUID dump for EPYC 7601 IBPB scenario.
- **Key config:** Similar baseline leaves with targeted differences in extended features/topology.
- **Dependencies/integration:** Ground truth for EPYC-IBPB extraction tests.
- **Risks/study notes:** Compare against non-IBPB raw dump to isolate security-bit deltas.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7601-32-Core-json.xml`
- **Purpose:** Expected JSON-path CPU XML for EPYC-v1.
- **Key config:** Requires `x2apic/tsc-deadline/hypervisor/...`; disables `svm` and `monitor`.
- **Dependencies/integration:** Ensures translation from QEMU props to libvirt XML policy.
- **Risks/study notes:** Disable policies test that guest definition is not a direct host mirror.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7601-32-Core.json`
- **Purpose:** QEMU model-expansion response for EPYC 7601.
- **Key config:** Large props map with virtualization defaults and AMD feature aliases.
- **Dependencies/integration:** Feeds JSON parser and canonicalization tests.
- **Risks/study notes:** Some booleans may look contradictory unless aliasing rules are applied.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7601-32-Core.sig`
- **Purpose:** Signature summary for EPYC 7601.
- **Key config:** `800f12`, decode family/model/stepping.
- **Dependencies/integration:** Sanity linkage across `host/xml/json`.
- **Risks/study notes:** Same signature reused in IBPB variant; do not use signature alone for model variant.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7601-32-Core.xml`
- **Purpose:** Full CPUID dump for EPYC 7601 non-IBPB case.
- **Key config:** AMD extended leaves through `0x8000001f`; cache/topology details.
- **Dependencies/integration:** Main fixture for EPYC-v1 decode path.
- **Risks/study notes:** Differences vs IBPB fixture mostly feature bits, not structural leaf coverage.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7713-64-Core-disabled.xml`
- **Purpose:** QEMU-disabled features for EPYC Milan fixture.
- **Key config:** Disabled masks include newer leaves (`0x80000021`) and class-of-service related bits.
- **Dependencies/integration:** Delta used with enabled set in virtualization transform tests.
- **Risks/study notes:** Newer generation introduces more security/microcode-related bits.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7713-64-Core-enabled.xml`
- **Purpose:** QEMU-enabled feature delta for Milan.
- **Key config:** Enables modern feature masks and `msr 0x10a`.
- **Dependencies/integration:** Confirms what virtual CPU exposes beyond raw host.
- **Risks/study notes:** Small hex changes can represent major security capability shifts.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7713-64-Core-guest.xml`
- **Purpose:** Guest policy for `EPYC-Milan`.
- **Key config:** Requires modern security/mitigation flags (`amd-psfd`, `stibp-always-on`, `mds-no`, etc.).
- **Dependencies/integration:** Expected target for libvirt capability projection.
- **Risks/study notes:** Distinguishes Milan from Rome via extra mitigation and feature requirements.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7713-64-Core-host.xml`
- **Purpose:** Host descriptor for EPYC 7713.
- **Key config:** `EPYC-Milan-v3`, signature `25/1/1`, includes `x2apic`, `cet-ss`, `gmet`, mitigation flags.
- **Dependencies/integration:** Baseline for model matching and generation.
- **Risks/study notes:** Host list intentionally trimmed vs guest/json expectations.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7713-64-Core-json.xml`
- **Purpose:** Expected CPU XML from JSON expansion for Milan.
- **Key config:** Requires security/hypervisor features; disables `ibrs` and `svme-addr-chk`.
- **Dependencies/integration:** Tests nuanced negative policies in high-end AMD model.
- **Risks/study notes:** Disable of mitigation-related features checks policy precedence correctness.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7713-64-Core.json`
- **Purpose:** Large Milan fixture containing expansion + definitions catalog.
- **Key config:** Rich props include newer flags (`pcid`, `vaes`, `vpclmulqdq`, `deprecated` model metadata).
- **Dependencies/integration:** Stresses parser for evolving QEMU schema fields.
- **Risks/study notes:** Contains two JSON docs and evolving keys (`deprecated`), so strict schema parsers may break.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7713-64-Core.sig`
- **Purpose:** Signature summary for EPYC 7713.
- **Key config:** `a00f11` => family 25/model 1/stepping 1.
- **Dependencies/integration:** Quick identifier for Milan fixture set.
- **Risks/study notes:** Useful discriminator vs Genoa (`model 17`).

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-7713-64-Core.xml`
- **Purpose:** Full CPUID+MSR dump for Milan.
- **Key config:** Extensive leaves through `0x80000023`, plus `msr 0xcf` and `0x10a`.
- **Dependencies/integration:** Primary data source for Milan decode and mitigation-bit handling.
- **Risks/study notes:** Includes modern xsave subleaves and extended security surfaces.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-9334-32-Core-disabled.xml`
- **Purpose:** QEMU-disabled delta for Genoa.
- **Key config:** Includes disables in `0x80000021` and hypervisor-related leaves.
- **Dependencies/integration:** Paired with enabled for Genoa virtualization masking logic.
- **Risks/study notes:** Generation jump adds many new feature families; deltas are denser.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-9334-32-Core-enabled.xml`
- **Purpose:** QEMU-enabled delta for Genoa.
- **Key config:** Enables large feature masks (`0x7`, subleaf `0x7,1`, `0x80000022`) and MSR `0x10a`.
- **Dependencies/integration:** Validates virtual capability injection for latest AMD model in fixture set.
- **Risks/study notes:** New leaves/subleaves increase parser branch coverage demands.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-9334-32-Core-guest.xml`
- **Purpose:** Guest policy for `EPYC-Genoa`.
- **Key config:** Requires advanced flags (`flush-l1d`, `perfmon-v2`, `gds-no`, `rfds-no`, etc.).
- **Dependencies/integration:** Expected policy endpoint for Genoa model generation.
- **Risks/study notes:** Security requirement set is broad; likely to detect QEMU/libvirt feature naming drift.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-9334-32-Core-host.xml`
- **Purpose:** Host descriptor for EPYC 9334.
- **Key config:** `EPYC-Genoa-v2`, signature `25/17/1`, includes newer mitigation capabilities.
- **Dependencies/integration:** Baseline for host-model recognition in modern AMD path.
- **Risks/study notes:** Host list omits several flags that appear in guest/json policy projections.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-9334-32-Core-json.xml`
- **Purpose:** JSON-path expected CPU XML for Genoa.
- **Key config:** Requires many mitigation/virtualization flags including `sbpb`, `ibpb-brtype`, `perfmon-v2`.
- **Dependencies/integration:** Tests policy synthesis from expansive modern feature namespace.
- **Risks/study notes:** Name normalization (`ibpb-brtype`, `v-vmsave-vmload`) is a likely failure point.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-9334-32-Core.json`
- **Purpose:** Genoa expansion fixture plus very large definitions list.
- **Key config:** Adds many newest props (Hyper-V fields, AVX-512 variants, AMX placeholders, security flags).
- **Dependencies/integration:** Regression target for parser compatibility with expanding QEMU CPU schema.
- **Risks/study notes:** Two-document JSON; extremely broad key set can expose brittle enum/allowlist logic.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-9334-32-Core.sig`
- **Purpose:** Signature summary for EPYC 9334.
- **Key config:** `a10f11`, family 25 model 17 stepping 1.
- **Dependencies/integration:** Distinguishes Genoa from Milan in model-selection tests.
- **Risks/study notes:** Keep aligned with `host.xml` signature field.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-EPYC-9334-32-Core.xml`
- **Purpose:** Full raw CPUID+MSR dump for Genoa.
- **Key config:** Very wide leaf coverage up to `0x80000028`, many xsave subleaves, `msr 0xcf` and `0x10a`.
- **Dependencies/integration:** Ground truth for newest AMD decode path in this group.
- **Risks/study notes:** High-complexity fixture; ideal for catching leaf/subleaf parsing regressions.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-FX-8150-guest.xml`
- **Purpose:** Guest policy for legacy Bulldozer-era AMD mapped to `Opteron_G4`.
- **Key config:** Requires many classic AMD virtualization flags (`npt`, `nrip-save`, `vmcb-clean`, `lwp`, etc.).
- **Dependencies/integration:** Covers older-generation compatibility path.
- **Risks/study notes:** Important contrast against EPYC-era models for backward compatibility behavior.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-FX-8150-host.xml`
- **Purpose:** Host descriptor for FX-8150.
- **Key config:** `Opteron_G4-v1`, signature `21/1/2`, feature set mirrors guest requirements.
- **Dependencies/integration:** Used for old AMD model matching tests.
- **Risks/study notes:** Legacy-only flags (e.g., `lwp`) may be missing in newer toolchains.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-FX-8150.sig`
- **Purpose:** Signature summary for FX-8150.
- **Key config:** `600f12`, family 21 model 1 stepping 2.
- **Dependencies/integration:** Identity check for Bulldozer fixture cluster.
- **Risks/study notes:** Quick validation target for family/model decode logic.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-FX-8150.xml`
- **Purpose:** Raw CPUID dump for FX-8150.
- **Key config:** Extended leaves to `0x8000001e`, xsave-related entries, older AMD topology/cache formats.
- **Dependencies/integration:** Legacy decode fixture in libvirt CPU tests.
- **Risks/study notes:** Good regression sample for “old CPU, modern parser” compatibility.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Hygon-C86-7185-32-core-disabled.xml`
- **Purpose:** QEMU-disabled delta for Hygon Dhyana-class CPU.
- **Key config:** Similar masking pattern to EPYC-v1-era fixtures.
- **Dependencies/integration:** Ensures Hygon vendor path gets correct QEMU filtering behavior.
- **Risks/study notes:** Vendor differs (`Hygon`) while many feature semantics mirror AMD.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Hygon-C86-7185-32-core-enabled.xml`
- **Purpose:** QEMU-enabled delta for Hygon C86.
- **Key config:** Enables hypervisor/KVM-visible bits and selected extended-leaf values.
- **Dependencies/integration:** Complements disabled file for transformed virtual CPU expectation.
- **Risks/study notes:** Bitmasks are close to AMD EPYC fixtures; easy accidental cross-use.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Hygon-C86-7185-32-core-guest.xml`
- **Purpose:** Guest policy for `Dhyana` model.
- **Key config:** Requires AMD-like virtualization features with `vendor=Hygon`.
- **Dependencies/integration:** Validates vendor-specific model mapping and policy generation.
- **Risks/study notes:** Cross-vendor alias behavior (AMD-like features, Hygon vendor string) is a key edge case.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Hygon-C86-7185-32-core-host.xml`
- **Purpose:** Host descriptor for Hygon C86-7185.
- **Key config:** `Dhyana-v2`, signature `24/0/1`, curated feature set including `avic`/`vgif`.
- **Dependencies/integration:** Host baseline for Dhyana model matching.
- **Risks/study notes:** Missing some guest-required flags (e.g., `npt` absent here) may be intentional model-version behavior.

### `sources/virtualization-containers/libvirt/tests/cputestdata/x86_64-cpuid-Hygon-C86-7185-32-core-json.xml`
- **Purpose:** Expected JSON-expansion-derived XML for Dhyana.
- **Key config:** Requires `x2apic`, `tsc-deadline`, `virt-ssbd`, `npt`, `nrip-save`; disables `svm` and `monitor`.
- **Dependencies/integration:** Exercises Hygon path in JSON-to-policy transformation.
- **Risks/study notes:** Mixed require/disable plus vendor-specific model is a strong parser/inference regression probe.

