# Research: bko-199833-reloc-recovery-crash.txt

## Purpose
Capture a crafted-image mount crash report from kernel bug 199833. The file documents a NULL pointer dereference during relocation recovery.

## Important Symbols / Config
- Repro path: `mount -t btrfs 82.img mnt` on Linux `4.17-rc5`.
- Crash site: `__del_reloc_root()` in `fs/btrfs/relocation.c`.
- Key condition: `rc = fs_info->reloc_ctl` can be `NULL` before `spin_lock(&rc->reloc_root_tree.lock)`.
- Fault signature: `BUG: unable to handle kernel NULL pointer dereference` at address `0x570`.
- Call chain highlights: `__del_reloc_root -> free_reloc_roots -> btrfs_recover_relocation -> open_ctree`.

## Dependencies
- Depends on Linux Btrfs relocation path (`fs/btrfs/relocation.c`).
- Uses crafted image companion: `bko-199833-reloc-recovery-crash.raw.xz`.
- References external bug tracker and bootlin source links.

## Integration Role
- Serves as provenance for a fuzz regression image in `tests/fuzz-tests/images`.
- Provides expected failure mode for kernel-side fuzz regression triage and for btrfs-progs robustness validation.

## Risks
- Demonstrates mount-time kernel crash potential from malformed relocation state.
- Indicates insufficient NULL-guarding in relocation cleanup paths can become a denial-of-service vector.

## Study Notes
- Report credits Wen Xu and Po-Ning Tseng (SSLab, Gatech).
- The trace is detailed enough to map directly to guard conditions in relocation teardown.
- Useful cross-check target when auditing recovery/cleanup code paths after relocation init failures.
