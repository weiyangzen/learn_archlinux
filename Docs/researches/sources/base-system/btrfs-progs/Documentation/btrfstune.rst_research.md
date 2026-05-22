# Research: sources/base-system/btrfs-progs/Documentation/btrfstune.rst
- Purpose: Documents offline/advanced filesystem tuning and flag mutations (`btrfstune`) for existing Btrfs volumes.
- Important symbols/config: UUID/metadata UUID handling, seeding toggles, feature-bit transitions, and other on-disk attribute changes requiring careful gating.
- Dependencies: Usually requires unmounted filesystem and strict compatibility awareness with kernel/progs feature support.
- Integration role: Specialized lifecycle tool for migrations, clone/seeding workflows, and controlled format-feature transitions.
- Risks: Misapplied tuning can render filesystems unmountable on expected kernels or break replication/identity assumptions.
- Study notes: Treat all tuning operations as change-managed events with pre/post validation and verified rollback strategy.
