# Research: sources/base-system/btrfs-progs/Documentation/btrfs-select-super.rst
- Purpose: Legacy-style utility for selecting and writing an alternate superblock copy.
- Important symbols/config: Superblock mirror index selection and target device rewrite behavior.
- Dependencies: Direct block device access and confirmed knowledge of valid backup superblock generations.
- Integration role: Narrow recovery operation when primary superblock damage prevents normal identification/mount.
- Risks: Writing incorrect superblock copy can further reduce recoverability; should follow image capture and inspect evidence.
- Study notes: Prefer modern guided rescue workflows where available; use only with explicit generation/mirror validation.

