# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx-twocaches/system/cpu/cpu0/cache/index0/shared_cpu_list

Source group: `group-030875-558ba877db6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx-twocaches/system/cpu/cpu0/cache/index0/id`
- **Purpose:** Fixture value for cache identifier under a mocked Linux sysfs CPU cache tree used by libvirt `vircaps2xmldata` tests.
- **Important symbols/configuration:** `0` (cache ID).
- **Dependencies:** Interpreted together with sibling `index0/*` files (`level`, `type`, `size`, sharing fields).
- **Integration role:** Helps test logic distinguish/cache-group entries when converting host capabilities to XML.
- **Risks:** If ID numbering in fixture and expected XML diverge, tests may fail on cache topology matching.
- **Study notes:** Treat as data-only input; meaning comes from path + sibling fields, not from this file alone.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx-twocaches/system/cpu/cpu0/cache/index0/level`
- **Purpose:** Encodes cache hierarchy level for this cache entry in the test fixture.
- **Important symbols/configuration:** `3` (L3).
- **Dependencies:** Must stay consistent with `size=33M`, `type=Unified`, and sharing metadata for realistic L3 behavior.
- **Integration role:** Drives capability parsing that emits cache-level attributes in generated XML.
- **Risks:** Incorrect level can cause misclassification (e.g., L2 vs L3) and break resctrl/topology expectations.
- **Study notes:** In sysfs-style cache descriptions, level is a key discriminator for scheduler/resource control interpretation.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx-twocaches/system/cpu/cpu0/cache/index0/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache in fixture data.
- **Important symbols/configuration:** `0` (only CPU0 shares this cache entry in this mocked view).
- **Dependencies:** Should align with `shared_cpu_map=001` and CPU/cell topology modeled by the test dataset.
- **Integration role:** Used by parser paths that consume list-form sharing information.
- **Risks:** List/map inconsistency can produce ambiguous sharing groups or parser precedence edge cases.
- **Study notes:** Useful for validating whether code prefers list vs bitmap when both are present.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx-twocaches/system/cpu/cpu0/cache/index0/shared_cpu_map`
- **Purpose:** Bitmap-form CPU sharing mask for the same cache entry.
- **Important symbols/configuration:** `001` (bitmask indicating CPU0 only, in this fixture’s formatting).
- **Dependencies:** Must match `shared_cpu_list` and overall CPU count assumptions in test harness.
- **Integration role:** Exercises bitmap parsing path for cache-sharing topology generation.
- **Risks:** Bit-order/width interpretation bugs are common; malformed masks can silently mis-map CPUs.
- **Study notes:** Compare parser behavior against both map and list inputs to catch endian/format assumptions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx-twocaches/system/cpu/cpu0/cache/index0/size`
- **Purpose:** Cache capacity string for this fixture cache node.
- **Important symbols/configuration:** `33M`.
- **Dependencies:** Interacts with `level=3` and `type=Unified`; parser must normalize units correctly.
- **Integration role:** Feeds XML cache size fields and may influence validation of expected host capabilities.
- **Risks:** Unit parsing/rounding issues (`M` suffix, non-power-of-two value) can cause subtle expectation mismatches.
- **Study notes:** `33M` is a good edge-like value for checking nontrivial conversion handling.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx-twocaches/system/cpu/cpu0/cache/index0/type`
- **Purpose:** Declares cache type for this test cache entry.
- **Important symbols/configuration:** `Unified`.
- **Dependencies:** Should be coherent with L3-level semantics and capacity/sharing fields in `index0`.
- **Integration role:** Supports XML emission of cache type and downstream capability consumers expecting unified cache metadata.
- **Risks:** Type mismatches (`Data`/`Instruction`/`Unified`) can alter generated topology semantics.
- **Study notes:** Keep aligned with expected XML golden files; type labels are often strict string matches in tests.

