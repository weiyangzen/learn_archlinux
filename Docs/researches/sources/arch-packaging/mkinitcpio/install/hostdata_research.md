# Research: sources/arch-packaging/mkinitcpio/install/hostdata

- Purpose: Copies host identity files into initramfs.
- Important symbols/config: `build()` unconditionally adds `/etc/machine-id` and `/etc/hostname`.
- Dependencies: Presence/readability of those host files.
- Integration role: Provides consistent host metadata for early userspace consumers.
- Risks: Embeds host-identifying data into artifact; can become stale if hostname changes without image rebuild.
- Study notes: Very small hook with straightforward provenance impact.
