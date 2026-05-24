# Research: sources/virtualization-containers/qemu/tests/data/vmstate-static-checker/dump2.json

Source group: `group-036814-f769c5005575`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/qemu/tests/data/vmstate-static-checker/dump1.json](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/data/vmstate-static-checker/dump1.json)

- **Purpose:** Baseline-style vmstate fixture for machine `pc-i440fx-2.1`, with rich nested `Description/Fields/Subsections` data across many device models for static migration-schema checking.
- **Important symbols/config:** Top-level schema pattern is `Name`, `version_id`, `minimum_version_id`, nested `Description`, `Fields`, optional `Subsections`, plus per-field `field_exists` and `size`. Device keys include `fw_cfg`, `fusbh200-ehci-usb`, `pci-serial-4x`, `intel-hda-generic`, `megasas`, `PIIX3-xen`, `sun-fdtwo`, `usb-kbd`.
- **Notable structure details:** Heavy reuse of embedded `PCIDevice` and `USBDevice` descriptions; deep nesting in EHCI, HDA stream state, floppy `fdrive` subsections, and keyboard state inline under `usb-kbd` (not a separate `hid` block here).
- **Dependencies:** Coupled to QEMU vmstate naming/version conventions and to the checker’s JSON parser assumptions (ordering, presence/absence markers, and exact byte sizes).
- **Integration role:** Acts as one side of a comparison pair for `vmstate-static-checker` tests; likely represents a “more complete/older” snapshot to diff against another machine/version dump.
- **Risks/study notes:** Contains intentionally tricky patterns (same field name repeated across versions, mixed `field_exists`, subsection presence) that can expose false positives/negatives if checker logic is simplistic; size/version assertions are brittle when upstream structs evolve.

## [sources/virtualization-containers/qemu/tests/data/vmstate-static-checker/dump2.json](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/data/vmstate-static-checker/dump2.json)

- **Purpose:** Comparator fixture for `pc-i440fx-2.2`, shaped to differ from `dump1.json` and exercise compatibility/static-diff detection paths.
- **Important symbols/config:** Same core schema keys, but with selective omission/simplification: some `Description` blocks are removed or reduced (`pci-serial-4x`, `cfi.pflash01`), and some names/versions differ (`fw_cfg2` key label, `tpci200` description name `tpci2002`, `PIIX3` description `version_id`).
- **Notable delta patterns:** Missing fields/subsections relative to dump1 (`ehci-core` lacks `usbsts`; `sun-fdtwo` loses `media_rate` subsection), partial nested type truncation (`megasas` `PCIDevice` missing `irq_state`), and `usb-kbd` remodeled with explicit nested `hid` state plus different `dev` size.
- **Dependencies:** Same parser/fixture contract as dump1, plus implicit dependency on checker behavior for semantic vs syntactic differences (renamed top-level keys vs internal `Name`).
- **Integration role:** Serves as the second operand in regression tests that validate detection of vmstate drift across machine/device versions.
- **Risks/study notes:** Mixes structural change, version change, and byte-size change in one file; good for broad coverage but harder to isolate root cause when a single test fails. Focus review on whether checker distinguishes incompatible migration changes from harmless representation changes.

