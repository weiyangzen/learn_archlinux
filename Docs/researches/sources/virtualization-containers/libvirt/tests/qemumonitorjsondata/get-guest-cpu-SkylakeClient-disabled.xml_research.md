# Research: sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/get-guest-cpu-SkylakeClient-disabled.xml

Source group: `group-029789-5bad3c1323f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/get-guest-cpu-SierraForest-disabled.xml`
- **Purpose:** Fixture for the “disabled/filtered” CPU view in guest CPU monitor tests (x86 SierraForest case).
- **Important symbols/config:** Minimal `<cpudata>` with selected CPUID leaves (`0x7` subleaves, `0x80000008`) plus `MSR 0x10a`; values are mostly zeroed or constrained, representing masked capabilities.
- **Dependencies:** Consumed by libvirt QEMU monitor test code that parses XML CPUID/MSR snapshots.
- **Integration role:** Paired with the enabled snapshot to validate feature filtering/diff logic.
- **Risks:** Easy to break semantic meaning when updating bitfields; leaf/subleaf mismatches can silently invalidate assertions.
- **Study notes:** Compare directly with `...SierraForest-enabled.xml` and `filtered-features` in `...SierraForest.json`.

### FILE: `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/get-guest-cpu-SierraForest-enabled.xml`
- **Purpose:** Fixture for full/active SierraForest guest CPU exposure.
- **Important symbols/config:** CPUID leaves `0x1`, `0x6`, `0x7` (with subleaf 1), `0xD:1`, `0x80000001`; `MSR 0x10a` carries nontrivial value (`0x0000e06b`).
- **Dependencies:** Same XML parser/test harness as other `get-guest-cpu-*enabled.xml` fixtures.
- **Integration role:** Ground truth for “enabled features” path; baseline for comparison against disabled/filtered output.
- **Risks:** Bitfield drift vs QEMU/libvirt CPU model updates can produce brittle failures.
- **Study notes:** CPUID content maps to many booleans exposed in JSON fixtures (`avx2`, `fma`, `spec-ctrl`, etc.).

### FILE: `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/get-guest-cpu-SierraForest-legacy.json`
- **Purpose:** Legacy QMP interaction fixture using `qom-list` + many `qom-get` calls (one property per call).
- **Important symbols/config:**  
  - Request path: `/machine/unattached/device[0]`  
  - Extensive property catalog (`type`, feature booleans, topology IDs, Hyper-V/KVM flags, `feature-words`, `filtered-features`)  
  - Final `unavailable-features` list: `bus-lock-detect`, `cmpccxadd`, `avx-ifma`, `wbnoinvd`, `pbrsb-no`, `avx-vnni-int8`, `avx-ne-convert`, `mcdt-no`.
- **Dependencies:** Legacy monitor code path in libvirt tests where batched `qom-list-get` is unavailable.
- **Integration role:** Regression coverage for backward-compatible QMP probing behavior and property normalization.
- **Risks:** Very large fixture is maintenance-heavy; duplicated alias properties (`sse4.2`, `sse4_2`, `sse4-2`, etc.) can hide inconsistencies.
- **Study notes:** Use this to understand property-level fallback behavior and ordering assumptions in older monitor flows.

### FILE: `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/get-guest-cpu-SierraForest.json`
- **Purpose:** Modern QMP fixture using single `qom-list-get` response for SierraForest CPU properties.
- **Important symbols/config:**  
  - CPU type: `SierraForest-v1-x86_64-cpu`  
  - Vendor/model identity (`GenuineIntel`, `Intel Xeon Processor (SierraForest)`, family/model/stepping)  
  - Structured `feature-words` and `filtered-features` bitmaps  
  - Same `unavailable-features` list as legacy fixture.
- **Dependencies:** libvirt monitor code path supporting `qom-list-get` batching.
- **Integration role:** Preferred fast-path coverage; should be semantically equivalent to legacy multi-call fixture.
- **Risks:** Any mismatch with legacy semantics can cause subtle behavior divergence across QEMU versions.
- **Study notes:** Best file for end-to-end feature-state interpretation; compare against `...legacy.json` for parity validation.

### FILE: `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/get-guest-cpu-SkylakeClient-disabled.xml`
- **Purpose:** Disabled/filtered fixture for SkylakeClient case.
- **Important symbols/config:** Empty `<cpudata arch='x86'>` (no CPUID/MSR entries).
- **Dependencies:** Same XML fixture loader.
- **Integration role:** Edge-case coverage for “no disabled entries” or fully absent filtered data.
- **Risks:** Empty payload handling bugs (parser assumptions about at least one leaf).
- **Study notes:** Contrast with non-empty SierraForest disabled fixture to understand model-specific disabled output behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/qemumonitorjsondata/get-guest-cpu-SkylakeClient-enabled.xml`
- **Purpose:** Enabled CPU fixture for SkylakeClient model.
- **Important symbols/config:** CPUID leaves `0x1`, `0x6`, `0x7`, `0xD:1`, `0x80000001`; no MSR entry in this fixture.
- **Dependencies:** Consumed by same test path as other enabled XML snapshots.
- **Integration role:** Cross-model comparison coverage (SkylakeClient vs SierraForest) for feature extraction logic.
- **Risks:** Smaller leaf set may hide assumptions that were only valid for SierraForest fixture shape.
- **Study notes:** Useful minimal “enabled” profile for validating generic CPUID parsing independent of SierraForest-specific extras.

