# Group Research Trace: group-000847-8b1c8058f991

## Scope summary
- Worker slot: `79`
- Repository area: `sources/base-system/btrfs-progs/Documentation`
- Manifest coverage: 20/20 files read and documented.
- Theme of group: Btrfs operational documentation (mounting, quota, scrub, subvolumes, swapfile, zoned mode), Sphinx build wiring, preview helper scripts, and static trend plots.

## Cross-file observations
- Operational docs are strongly kernel-version-sensitive and often include behavior changes and deprecations.
- `conf.py` custom roles/directives (`docref`, `manref`, `duplabel`) are central for cross-page coherence.
- Preview scripts (`html-preview.sh`, `man-preview.sh`) are convenience wrappers with intentionally quiet failure paths.
- SVG plots contain useful high-level trend context but weak data provenance within the file itself.

## Per-file research docs written
- `Docs/researches/sources/base-system/btrfs-progs/Documentation/ch-mount-options.rst_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/Documentation/ch-quota-intro.rst_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/Documentation/ch-scrub-intro.rst_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/Documentation/ch-seeding-device.rst_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/Documentation/ch-subvolume-intro.rst_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/Documentation/ch-swapfile.rst_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/Documentation/ch-sysfs.rst_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/Documentation/ch-volume-management-intro.rst_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/Documentation/ch-zoned-intro.rst_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/Documentation/conf.py_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/Documentation/fsck.btrfs.rst_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/Documentation/html-preview.sh_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/Documentation/index.rst_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/Documentation/man-index.rst_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/Documentation/man-preview.sh_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/Documentation/mkfs.btrfs.rst_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/Documentation/plot-contribs.svg_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/Documentation/plot-patches.svg_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/Documentation/plot-sloc-lines.svg_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/Documentation/requirements.txt_research.md`
