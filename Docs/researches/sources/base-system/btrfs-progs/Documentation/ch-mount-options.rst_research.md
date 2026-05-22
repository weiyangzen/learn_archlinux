# Research: sources/base-system/btrfs-progs/Documentation/ch-mount-options.rst

## Purpose
Reference chapter for Btrfs-specific and relevant generic mount options, including defaults, kernel-version notes, and deprecations.

## Important symbols/config
- Core option families: `compress*`, `datacow/nodatacow`, `datasum/nodatasum`, `space_cache=*`, `discard=*`, `subvol/subvolid`, `rescue=*`.
- Safety-sensitive switches: `nobarrier`, `nologreplay`/`norecovery`, `fatal_errors=*`, `usebackuproot`.
- Performance tunables: `autodefrag`, `thread_pool`, `metadata_ratio`, `commit=<seconds>`, `max_inline`.
- Deprecated/removed options are explicitly tracked (`inode_cache`, `check_int*`, old `recovery`).

## Dependencies
- Cross-references to `mount(8)`, `btrfs-man5`, `btrfs-check`, `btrfs rescue` commands, kernel config flags (e.g., `CONFIG_BTRFS_DEBUG`).
- Behavior depends heavily on kernel version gates documented inline.

## Integration role
- Canonical source for operational mount policy in this docs set.
- Linked by man-page and topical docs via custom roles (`:manref:`, `:docref:`) and section labels (`duplabel`).

## Risks
- Several options are globally applied from first mounted subvolume only; users may assume per-subvolume isolation.
- Some options trade integrity for speed (`nobarrier`) or can hide damage (`rescue=ignore*csums`).
- Version drift can produce stale operational assumptions (notably discard defaults, rescue modes, deprecated knobs).

## Study notes
- Keep a compatibility matrix by kernel version for production playbooks.
- Treat `rescue` and recovery-related options as incident-only, not baseline config.
- Pay attention to option precedence (last occurrence wins) and mutual exclusions.
