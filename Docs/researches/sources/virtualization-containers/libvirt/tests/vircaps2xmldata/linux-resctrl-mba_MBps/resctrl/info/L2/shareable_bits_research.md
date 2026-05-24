# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/info/L2/shareable_bits

Source group: `group-030521-a4839bddff77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/info/L2/bit_usage](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/info/L2/bit_usage)
- **Purpose:** Test fixture input emulating Linux `resctrl` L2 `bit_usage` metadata for `vircaps2xml` capability parsing.
- **Important symbols/config:** Semicolon-separated `id=SSSS...` entries for IDs `0-11` and `64-75`; each value is 16 chars, matching a 16-way mask shape implied by `cbm_mask=ffff`.
- **Dependencies:** Interpreted together with sibling L2 files (`cbm_mask`, `min_cbm_bits`, `num_closids`, `shareable_bits`, `sparse_masks`) and libvirt test parser logic.
- **Integration role:** Provides per-index usage strings so the test can validate XML capability generation when MBA-in-MBps scenario includes L2 resctrl info.
- **Risks:** Meaning of `S` is kernel-format specific and opaque in this isolated file; sparse/non-contiguous IDs (jump to `64`) may break naive parsers if they assume contiguous ranges.
- **Study notes:** Verify parser behavior for gaps in IDs and for fixed-length usage tokens; compare with other `vircaps2xmldata/linux-resctrl-*` fixtures to infer expected XML fields.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/info/L2/cbm_mask](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/info/L2/cbm_mask)
- **Purpose:** Defines the L2 Cache Bit Mask capability exposed by the fixture.
- **Important symbols/config:** `ffff` (hex), implying 16 available cache-way bits.
- **Dependencies:** Must align with `bit_usage` token width and `min_cbm_bits` constraints.
- **Integration role:** Used by libvirt capability code to compute/emit cache allocation mask limits.
- **Risks:** If parser assumes wider/narrower masks, this fixture can expose width-handling bugs.
- **Study notes:** Confirm whether XML output preserves this as raw hex or converts to bit count/range.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/info/L2/min_cbm_bits](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/info/L2/min_cbm_bits)
- **Purpose:** Encodes minimum number of set bits required in an L2 CBM.
- **Important symbols/config:** `1` means single-bit masks are permitted.
- **Dependencies:** Interacts with `cbm_mask` and any validation logic for generated cache masks.
- **Integration role:** Influences capability constraints exported into XML and mask-validity checks.
- **Risks:** Low minimum can hide validation defects that only appear when minimum >1.
- **Study notes:** Cross-check against other fixtures with stricter minima to ensure constraint handling is covered.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/info/L2/num_closids](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/info/L2/num_closids)
- **Purpose:** Supplies count of Class-of-Service IDs for L2 resource control.
- **Important symbols/config:** `8` CLOS IDs available.
- **Dependencies:** Relevant to scheduling/allocation capability limits and any per-CLOS loops in parser/tests.
- **Integration role:** Helps form capacity limits in the generated capabilities XML.
- **Risks:** Off-by-one handling (`0..7` vs count value) is a common parser bug surface.
- **Study notes:** Validate test expectations around count semantics rather than ID max value.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/info/L2/shareable_bits](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/info/L2/shareable_bits)
- **Purpose:** Fixture for shareable cache-way bits metadata.
- **Important symbols/config:** `0` indicates no explicitly shareable bits reported.
- **Dependencies:** Interpreted with `bit_usage`; parser must tolerate potential semantic tension across files.
- **Integration role:** Affects whether XML advertises shareable cache portions.
- **Risks:** Could be misread as “feature absent” vs “present but zero”; parser must distinguish.
- **Study notes:** Check how libvirt maps `0` into XML (omitted node, zero value, or boolean false).

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/info/L2/sparse_masks](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/resctrl/info/L2/sparse_masks)
- **Purpose:** Indicates whether non-contiguous CBM masks are supported.
- **Important symbols/config:** `0` means sparse masks are not supported (contiguous masks expected).
- **Dependencies:** Works with `cbm_mask` and mask-validation logic in capability parsing.
- **Integration role:** Constrains legal mask topology represented in XML/test expectations.
- **Risks:** If code ignores this flag, it may over-advertise mask flexibility.
- **Study notes:** Useful regression point for validating contiguous-mask enforcement paths.

