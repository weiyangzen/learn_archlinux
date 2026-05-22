# Research: sources/arch-packaging/mkinitcpio/install/microcode

- Purpose: Adds early CPU microcode payloads (Intel/AMD) into prepended uncompressed initramfs data.
- Important symbols/config: `get_host_vendor()` and `get_host_ucode()` derive vendor-specific file names from `/proc/cpuinfo`; x86-only gate (`i?86|x86_64`); autodetect mode adds only host microcode and returns; full mode concatenates firmware blobs per vendor or extracts `/boot/*-ucode.img` via `bsdtar` fallback into `/kernel/x86/microcode/{GenuineIntel,AuthenticAMD}.bin`.
- Dependencies: `/proc/cpuinfo`, `_d_fwpath` firmware search paths, `find`, `cat`, `bsdtar`, readable firmware or precompiled images.
- Integration role: Early boot safety/performance update path; influenced by prior `autodetect` hook.
- Risks: Non-x86 systems silently skip; host-only autodetect can under-serve cross-host images; malformed or stale microcode files can produce boot regressions.
- Study notes: Strong illustration of early CPIO usage plus host-vs-generic policy split.
