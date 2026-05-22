# Group Research Trace: `group-000090-dac891adf7cf`

## Scope summary
- Worker slot: `67`
- Manifest file count: `1`
- Domain focus: Archiso build orchestration script internals.

## Group findings
- The group consists of one high-centrality shell entrypoint (`mkarchiso`) that coordinates profile ingestion, dependency validation, rootfs staging, bootloader setup (BIOS/UEFI variants), artifact signing, and final output creation.
- The script emphasizes reproducibility (`SOURCE_DATE_EPOCH`, deterministic identifiers), flexible build composition (`iso`, `netboot`, `bootstrap`), and compatibility shims for deprecated bootmode names.
- Operational risk is concentrated in host-tool availability and root-executed filesystem operations, partially mitigated by layered validation and path-safety checks.

## Per-file research docs written
1. `Docs/researches/sources/arch-packaging/archiso/archiso/mkarchiso_research.md`
