# Research: sources/base-system/kmod/testsuite/rootfs-pristine/test-depmod/modules-outdir/lib/modules/4.4.4/modules.builtin

Source group: `group-003498-c57f57efcdfc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [modules.builtin](/home/sansha/Github/learn_archlinux/sources/base-system/kmod/testsuite/rootfs-pristine/test-depmod/modules-outdir/lib/modules/4.4.4/modules.builtin)
- **Purpose:** Fixture input for `depmod` in the `modules-outdir` test case; represents the built-in module list for kernel release `4.4.4`.
- **Important symbols/config:** File is intentionally empty in this fixture (no built-in module paths).
- **Dependencies:** Consumed with sibling [`modules.order`](/home/sansha/Github/learn_archlinux/sources/base-system/kmod/testsuite/rootfs-pristine/test-depmod/modules-outdir/lib/modules/4.4.4/modules.order) and test harness config in `test-depmod.c` (`--outdir /outdir/`, `TC_UNAME_R=4.4.4`, rootfs `test-depmod/modules-outdir`).
- **Integration role:** Helps validate that `depmod` can generate expected `modules.dep`/`modules.alias` into outdir even when builtin metadata contributes nothing.
- **Risks:** Empty file can hide regressions around builtin handling; if parser behavior changes for empty files, this test may fail noisily or miss semantic edge cases.
- **Study notes:** In this fixture directory, only `modules.builtin` and `modules.order` are inputs under `lib/modules/4.4.4`; expected outputs are stored as `correct-modules.dep` and `correct-modules.alias`.

### FILE: [modules.order](/home/sansha/Github/learn_archlinux/sources/base-system/kmod/testsuite/rootfs-pristine/test-depmod/modules-outdir/lib/modules/4.4.4/modules.order)
- **Purpose:** Defines module processing order for the fixture’s module set.
- **Important symbols/config:** Contains three module paths plus inline `#` markers:
  - `kernel/drivers/block/cciss.ko`
  - `kernel/drivers/scsi/scsi_mod.ko`
  - `kernel/drivers/scsi/hpsa.ko`
- **Dependencies:** Interacts with module metadata embedded in those `.ko` objects (not present in this partial view) to produce dependency and alias indexes.
- **Integration role:** Drives deterministic dep resolution in outdir test; expected output confirms `hpsa.ko` depends on `scsi_mod.ko` and both `cciss`/`hpsa` aliases are emitted into generated indexes.
- **Risks:** Ordering-sensitive behavior can regress if `depmod` changes precedence rules; nonstandard `#` lines in this fixture may also exercise parser tolerance and could become brittle across parser refactors.
- **Study notes:** This file is part of `depmod_modules_outdir` coverage in [`test-depmod.c`](/home/sansha/Github/learn_archlinux/sources/base-system/kmod/testsuite/test-depmod.c), where outputs are validated against fixture goldens after running `depmod --outdir /outdir/`.

