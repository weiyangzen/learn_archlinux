# Folder Research: sources/base-system/btrfs-progs/Documentation

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 96
- Recursive files: 113
- Direct child folders: 3

## Direct Child Folders

- `sources/base-system/btrfs-progs/Documentation/_static`
- `sources/base-system/btrfs-progs/Documentation/_templates`
- `sources/base-system/btrfs-progs/Documentation/dev`

## Direct File Signals

### `sources/base-system/btrfs-progs/Documentation/Administration.rst`

- Status: `OK`
- Admin landing page for Btrfs operations.
- - References btrfs and btrfs-man5 pages

### `sources/base-system/btrfs-progs/Documentation/Auto-repair.rst`

- Status: `OK`
- Explains read-time auto repair behavior with redundant profiles.
- - Profiles mentioned: DUP, RAID1-like, RAID5/6

### `sources/base-system/btrfs-progs/Documentation/Balance.rst`

- Status: `OK`
- Balance overview wrapper page.
- - Includes ch-balance-intro, ch-balance-filters, ch-balance-examples

### `sources/base-system/btrfs-progs/Documentation/CHANGES.rst`

- Status: `OK`
- Entry point for btrfs-progs changelog publication.
- - Links signed release tarball location

### `sources/base-system/btrfs-progs/Documentation/Checksumming.rst`

- Status: `OK`
- Checksumming topic wrapper.
- - Includes ch-checksumming fragment.

### `sources/base-system/btrfs-progs/Documentation/CodingConventions`

- Status: `OK`
- Contributor coding style notes for C code and error messages.
- - References Linux kernel coding style

### `sources/base-system/btrfs-progs/Documentation/Common-features.rst`

- Status: `OK`
- Summarizes common Linux features relevant to filesystem users.
- - Mentions statx, fallocate modes, FIEMAP, O_TMPFILE, xattr and ACL, cross-rename

### `sources/base-system/btrfs-progs/Documentation/Compression.rst`

- Status: `OK`
- Compression topic wrapper.
- - Includes ch-compression fragment.

### `sources/base-system/btrfs-progs/Documentation/Contributors.rst`

- Status: `OK`
- Project contribution statistics and history summary.
- - Large CSV tables for versions 2.6.x through 7.x

### `sources/base-system/btrfs-progs/Documentation/Convert.rst`

- Status: `OK`
- Conversion concept wrapper page.
- - Includes ch-convert-intro fragment.

### `sources/base-system/btrfs-progs/Documentation/Custom-ioctls.rst`

- Status: `OK`
- High-level overview of Btrfs-specific ioctl capabilities.
- - Mentions logical-resolve and inode-resolve inspect-internal commands

### `sources/base-system/btrfs-progs/Documentation/Deduplication.rst`

- Status: `OK`
- Defines deduplication model, tool classes, and safety constraints.
- - Only out-of-band dedupe is implemented

### `sources/base-system/btrfs-progs/Documentation/Defragmentation.rst`

- Status: `OK`
- Explains fragmentation causes under COW and defrag behavior.
- - Describes page-cache mediated defrag path

### `sources/base-system/btrfs-progs/Documentation/DocConventions.rst`

- Status: `OK`
- Style guide for Btrfs documentation authoring.
- - Defines manual page structure and ordering rules

### `sources/base-system/btrfs-progs/Documentation/Feature-by-version.rst`

- Status: `OK`
- Compact feature timeline keyed by kernel versions.
- - Covers major additions/removals, mount options, ioctls, sysfs exports

### `sources/base-system/btrfs-progs/Documentation/Glossary.rst`

- Status: `OK`
- Glossary wrapper page.
- - Includes ch-glossary fragment.

### `sources/base-system/btrfs-progs/Documentation/Hardware.rst`

- Status: `OK`
- Hardware considerations wrapper page.
- - Includes ch-hardware-considerations fragment.

### `sources/base-system/btrfs-progs/Documentation/INSTALL.rst`

- Status: `OK`
- Build and installation instructions for btrfs-progs.
- - Core library requirements listed (uuid, blkid, lzo2, zlib, zstd)

### `sources/base-system/btrfs-progs/Documentation/Inline-files.rst`

- Status: `OK`
- Explains inline-file storage in metadata blocks and boundaries.
- - Default max_inline threshold 2048 bytes

### `sources/base-system/btrfs-progs/Documentation/Interoperability.rst`

- Status: `OK`
- Maps Btrfs interactions with major Linux subsystems and services.
- - Covers cgroups, fsverity, idmapped mounts, DM/MD, overlayfs, SELinux, io_uring, NFS, Samba

### `sources/base-system/btrfs-progs/Documentation/Introduction.rst`

- Status: `OK`
- Top-level Btrfs overview and quick-start.
- - Lists feature families: snapshots, checksums, compression, volume mgmt, scrub, send/receive, quotas, swapfile, zoned mode

### `sources/base-system/btrfs-progs/Documentation/Kernel-by-version.rst`

- Status: `OK`
- Long-form kernel change log for Btrfs across releases.
- - Per-release sections with pull links, features, fixes, performance notes

### `sources/base-system/btrfs-progs/Documentation/Makefile.in`

- Status: `OK`
- Sphinx build/install makefile for documentation and man pages.
- - Defines SPHINXBUILD/SPHINXOPTS and man install dirs

### `sources/base-system/btrfs-progs/Documentation/Qgroups.rst`

- Status: `OK`
- Quota groups wrapper page.
- - Includes ch-quota-intro fragment.

### `sources/base-system/btrfs-progs/Documentation/Reflink.rst`

- Status: `OK`
- Describes reflink shallow-copy behavior and constraints.
- - Example cp --reflink=always usage

### `sources/base-system/btrfs-progs/Documentation/Resize.rst`

- Status: `OK`
- Conceptual notes on online grow/shrink behavior.
- - Highlights shrink relocation cost and grow cheapness

### `sources/base-system/btrfs-progs/Documentation/Scrub.rst`

- Status: `OK`
- Scrub wrapper page.
- - Includes ch-scrub-intro fragment.

### `sources/base-system/btrfs-progs/Documentation/Seeding-device.rst`

- Status: `OK`
- Seeding-device wrapper page.
- - Includes ch-seeding-device fragment.

### `sources/base-system/btrfs-progs/Documentation/Send-receive.rst`

- Status: `OK`
- Conceptual specification of send/receive replication model.
- - Full vs incremental send modes

### `sources/base-system/btrfs-progs/Documentation/Source-repositories.rst`

- Status: `OK`
- Documents canonical repos and contribution workflow.
- - Kernel and btrfs-progs repo/branch roles listed

### `sources/base-system/btrfs-progs/Documentation/Status.rst`

- Status: `OK`
- Stability/performance matrix for features and profile combinations.
- - Defines legend for OK, mostly OK, unstable

### `sources/base-system/btrfs-progs/Documentation/Subpage.rst`

- Status: `OK`
- Explains subpage support and sectorsize/page-size portability.
- - Notes default 4KiB sectorsize since btrfs-progs 6.7

### `sources/base-system/btrfs-progs/Documentation/Subvolumes.rst`

- Status: `OK`
- Subvolumes wrapper page.
- - Includes ch-subvolume-intro fragment.

### `sources/base-system/btrfs-progs/Documentation/Swapfile.rst`

- Status: `OK`
- Swapfile wrapper page.
- - Includes ch-swapfile fragment.

### `sources/base-system/btrfs-progs/Documentation/Tree-checker.rst`

- Status: `OK`
- Describes tree-checker metadata validation logic and failure behavior.
- - Pre-write and post-read verification stages

### `sources/base-system/btrfs-progs/Documentation/Trim.rst`

- Status: `OK`
- Explains discard and trim modes, defaults, and tradeoffs.
- - Modes: discard sync, discard async, manual fstrim

### `sources/base-system/btrfs-progs/Documentation/Volume-management.rst`

- Status: `OK`
- Volume management wrapper page.
- - Includes ch-volume-management-intro fragment.

### `sources/base-system/btrfs-progs/Documentation/Zoned-mode.rst`

- Status: `OK`
- Zoned mode wrapper page.
- - Includes ch-zoned-intro fragment.

### `sources/base-system/btrfs-progs/Documentation/btrfs-balance.rst`

- Status: `OK`
- Manual page for btrfs balance operations and filter semantics.
- - Subcommands: start, status, pause, resume, cancel

### `sources/base-system/btrfs-progs/Documentation/btrfs-check.rst`

- Status: `OK`
- Manual page for integrity checking and guarded repair workflows.
- - Safe options: readonly, mode, backup root, super copy, qgroup report

### `sources/base-system/btrfs-progs/Documentation/btrfs-convert.rst`

- Status: `OK`
- Manual page for converting existing filesystems into Btrfs.
- - Options for checksum type, no-datasum, no-inline, nodesize, features, UUID policy, rollback, labels

### `sources/base-system/btrfs-progs/Documentation/btrfs-device.rst`

- Status: `OK`
- Manual page for Btrfs device lifecycle and device-health commands.
- - Subcommands add/remove/delete/replace alias/ready/scan/stats/usage

### `sources/base-system/btrfs-progs/Documentation/btrfs-filesystem.rst`

- Status: `OK`
- - Purpose: Reference for the `btrfs filesystem` command family used for filesystem-level inspection and maintenance (capacity, usage, label, resize, sync, defrag-related workflows).
- - Important symbols/config: Subcommands like `df`, `du`, `show`, `usage`, `label`, `resize`, `sync`, and UUID display semantics; options controlling raw vs human-readable units and scope by mountpoint/device.

### `sources/base-system/btrfs-progs/Documentation/btrfs-find-root.rst`

- Status: `OK`
- - Purpose: Documents `btrfs-find-root`, a low-level recovery helper to locate historical/alternative tree roots from damaged metadata.
- - Important symbols/config: Focus on root bytenr, generation values, and candidate root listings used to guide forensic recovery steps.

### `sources/base-system/btrfs-progs/Documentation/btrfs-image.rst`

- Status: `OK`
- - Purpose: Describes `btrfs-image` for creating/restoring metadata-focused filesystem images, mainly for debugging, support, and offline analysis.
- - Important symbols/config: Metadump behavior, sanitization options, compression controls, and restore mode semantics for reproducing metadata state.

### `sources/base-system/btrfs-progs/Documentation/btrfs-inspect-internal.rst`

- Status: `OK`
- - Purpose: Low-level reference for `btrfs inspect-internal` subcommands that expose internal trees, superblocks, mappings, and object-ID resolution.
- - Important symbols/config: Key actions include tree/super dumps, inode/logical resolution, min device size checks, root/subvolume ID resolution, and swapfile mapping helpers.

### `sources/base-system/btrfs-progs/Documentation/btrfs-ioctl.rst`

- Status: `OK`
- - Purpose: API documentation for Btrfs ioctl interfaces used by userspace tools to query/modify filesystem state via kernel UAPI.
- - Important symbols/config: Covers `BTRFS_IOC_*` operations and associated structs (filesystem info, device info, search keys/results, subvolume/snapshot, clone/dedupe, quota/feature controls).

### `sources/base-system/btrfs-progs/Documentation/btrfs-man5.rst`

- Status: `OK`
- - Purpose: Format/mount reference for `btrfs(5)` covering conceptual model, mount options, feature flags, and operational caveats.
- - Important symbols/config: Mount toggles like compression, autodefrag, atime/data-cow/checksum interactions, subvolume selection, device profiles, and compatibility notes.

### `sources/base-system/btrfs-progs/Documentation/btrfs-map-logical.rst`

- Status: `OK`
- - Purpose: Documents `btrfs-map-logical`, mapping logical addresses to physical device extents.
- - Important symbols/config: Inputs are logical bytenr ranges; output identifies backing device IDs/offsets and mirror-related mapping details.

### `sources/base-system/btrfs-progs/Documentation/btrfs-property.rst`

- Status: `OK`
- - Purpose: Reference for querying and changing Btrfs object properties across supported object types.
- - Important symbols/config: `get`, `set`, and `list` flows; common properties include subvolume read-only state and per-file compression property semantics.

### `sources/base-system/btrfs-progs/Documentation/btrfs-qgroup.rst`

- Status: `OK`
- - Purpose: Detailed command guide for quota groups (`qgroup`) including creation, hierarchy, limits, and usage reporting.
- - Important symbols/config: `create`, `destroy`, `assign`, `remove`, `show`, `limit`; referenced/exclusive accounting and parent-child qgroup relationships.

### `sources/base-system/btrfs-progs/Documentation/btrfs-quota.rst`

- Status: `OK`
- - Purpose: Top-level quota control entrypoint (`enable`, `disable`, `rescan`, `status`) for Btrfs filesystems.
- - Important symbols/config: Quota state transitions, rescan lifecycle, and status interpretation for qgroup accounting readiness.

### `sources/base-system/btrfs-progs/Documentation/btrfs-receive.rst`

- Status: `OK`
- - Purpose: Documents receive-side ingestion of Btrfs send streams into target subvolumes/filesystems.
- - Important symbols/config: Stream input handling (`stdin`/file), destination scoping, optional dump/debug modes, and end-command handling.

### `sources/base-system/btrfs-progs/Documentation/btrfs-replace.rst`

- Status: `OK`
- - Purpose: Command reference for online/offline device replacement in a Btrfs filesystem.
- - Important symbols/config: `start`, `status`, `cancel`; source/target device specification, foreground/background behavior, and read-error handling modes.

### `sources/base-system/btrfs-progs/Documentation/btrfs-rescue.rst`

- Status: `OK`
- - Purpose: Catalog of emergency repair utilities for severe mount/check failures.
- - Important symbols/config: Rescue subcommands for superblock/chunk/log/space-cache/UUID-tree style recovery tasks and other last-resort metadata interventions.

### `sources/base-system/btrfs-progs/Documentation/btrfs-restore.rst`

- Status: `OK`
- - Purpose: Read-mostly extraction tool to recover files from damaged/unmountable Btrfs filesystems to a separate destination.
- - Important symbols/config: Snapshot/root selection, path filters, overwrite controls, metadata preservation flags, and dry-run style validation behavior.

### `sources/base-system/btrfs-progs/Documentation/btrfs-scrub.rst`

- Status: `OK`
- - Purpose: Documentation for online data/metadata checksum verification and repair (`scrub`) across Btrfs devices.
- - Important symbols/config: `start`, `status`, `cancel`, `resume`; throttling/IO-priority controls, background mode, progress persistence, and per-device operation.

### `sources/base-system/btrfs-progs/Documentation/btrfs-select-super.rst`

- Status: `OK`
- - Purpose: Legacy-style utility for selecting and writing an alternate superblock copy.
- - Important symbols/config: Superblock mirror index selection and target device rewrite behavior.

### `sources/base-system/btrfs-progs/Documentation/btrfs-send.rst`

- Status: `OK`
- - Purpose: Snapshot stream export command for replication/backup (`btrfs send`).
- - Important symbols/config: Full/incremental send controls, parent/clone snapshot references, output file/stdout stream options, and readonly snapshot assumptions.

### `sources/base-system/btrfs-progs/Documentation/btrfs-subvolume.rst`

- Status: `OK`
- - Purpose: Comprehensive guide to subvolume lifecycle management: create/delete/list/snapshot/default/show/sync operations.
- - Important symbols/config: Read-only snapshots, default subvolume ID handling, generation-based listing, and subvolume path/ID resolution semantics.

### `sources/base-system/btrfs-progs/Documentation/btrfs.rst`

- Status: `OK`
- - Purpose: Top-level command manual describing global syntax, command families, and shared options for `btrfs`.
- - Important symbols/config: Command group taxonomy (`filesystem`, `subvolume`, `device`, `balance`, `scrub`, `send`, `receive`, `inspect-internal`, etc.) and global verbosity/help controls.

### `sources/base-system/btrfs-progs/Documentation/btrfsck.8`

- Status: `OK`
- - Purpose: Compatibility manpage stub for legacy `btrfsck` naming.
- - Metadata/provenance: Very small text file (manifest indicates 23 bytes) consistent with a redirect/include-style manpage shim to canonical `btrfs check` documentation.

### `sources/base-system/btrfs-progs/Documentation/btrfstune.rst`

- Status: `OK`
- - Purpose: Documents offline/advanced filesystem tuning and flag mutations (`btrfstune`) for existing Btrfs volumes.
- - Important symbols/config: UUID/metadata UUID handling, seeding toggles, feature-bit transitions, and other on-disk attribute changes requiring careful gating.

### `sources/base-system/btrfs-progs/Documentation/ch-balance-examples.rst`

- Status: `OK`
- - Purpose: Practical examples for composing `btrfs balance` commands using common filter combinations.
- - Important symbols/config: Example patterns for data/metadata/system profiles, usage-threshold relocation, selective device targeting, and convert workflows.

### `sources/base-system/btrfs-progs/Documentation/ch-balance-filters.rst`

- Status: `OK`
- - Purpose: Formal reference for `btrfs balance` filter grammar and semantics.
- - Important symbols/config: Filter families for `-d/-m/-s` (data/metadata/system), profile matching, usage ranges, devid, drange/vrange, convert, soft, stripes, and limit controls.

### `sources/base-system/btrfs-progs/Documentation/ch-balance-intro.rst`

- Status: `OK`
- - Purpose: Conceptual introduction to Btrfs balance, explaining why and when chunk relocation is necessary.
- - Important symbols/config: Distinguishes profile conversion, reclaim/rewrite behavior, and relation to allocation/fragmentation states.

### `sources/base-system/btrfs-progs/Documentation/ch-bootloaders.rst`

- Status: `OK`
- - Purpose: Brief compatibility guidance for using Btrfs with bootloaders.
- - Important symbols/config: Notes on bootloader feature support boundaries and recommended layout/feature choices for boot reliability.

### `sources/base-system/btrfs-progs/Documentation/ch-checksumming.rst`

- Status: `OK`
- - Purpose: Explains Btrfs checksum model, algorithms, and data-integrity behavior.
- - Important symbols/config: Checksum algorithms and data/metadata verification pipeline; interaction with CoW/noCoW and compression choices.

### `sources/base-system/btrfs-progs/Documentation/ch-compression.rst`

- Status: `OK`
- - Purpose: Detailed reference for Btrfs compression behavior and operational tuning.
- - Important symbols/config: Algorithms (`zlib`, `lzo`, `zstd`), mount/property controls (`compress`, `compress-force`, levels), heuristics, and recompression/defrag interactions.

### `sources/base-system/btrfs-progs/Documentation/ch-convert-intro.rst`

- Status: `OK`
- - Purpose: Introduces filesystem conversion into Btrfs (notably ext-family conversion workflow) and rollback context.
- - Important symbols/config: Conversion staging artifacts, preserved original metadata areas, and constraints around post-convert modifications/rollback viability.

### `sources/base-system/btrfs-progs/Documentation/ch-file-attributes.rst`

- Status: `OK`
- - Purpose: Describes file-level attributes and flags relevant to Btrfs behavior control.
- - Important symbols/config: Attributes affecting CoW/compression semantics, attribute tooling (`chattr`/`lsattr`) interplay, and precedence constraints.

### `sources/base-system/btrfs-progs/Documentation/ch-flexibility.rst`

- Status: `OK`
- - Purpose: High-level explanation of Btrfs flexibility characteristics (online management, multi-device evolution, snapshotting).
- - Important symbols/config: Conceptual emphasis rather than command syntax; highlights dynamic reconfiguration capabilities.

### `sources/base-system/btrfs-progs/Documentation/ch-fs-limits.rst`

- Status: `OK`
- - Purpose: Enumerates implementation and practical limits of Btrfs (sizes, counts, structural ceilings).
- - Important symbols/config: Limits for filesystem/subvolume/object IDs, filename/path characteristics, device/chunk constraints, and feature-conditioned ceilings.

### `sources/base-system/btrfs-progs/Documentation/ch-glossary.rst`

- Status: `OK`
- - Purpose: Terminology reference defining core Btrfs concepts and internal vocabulary.
- - Important symbols/config: Terms for chunks, block groups, extents, trees, roots, generations, profiles, qgroups, and send/receive constructs.

### `sources/base-system/btrfs-progs/Documentation/ch-hardware-considerations.rst`

- Status: `OK`
- - Purpose: Hardware planning guidance for Btrfs reliability/performance across SSD/HDD/NVMe and mixed-device environments.
- - Important symbols/config: Sector/page alignment concerns, write-cache/barrier implications, RAID/media-failure characteristics, memory integrity concerns, and workload-fit recommendations.

### `sources/base-system/btrfs-progs/Documentation/ch-mount-options.rst`

- Status: `OK`
- Reference chapter for Btrfs-specific and relevant generic mount options, including defaults, kernel-version notes, and deprecations.
- - Core option families: `compress*`, `datacow/nodatacow`, `datasum/nodatasum`, `space_cache=*`, `discard=*`, `subvol/subvolid`, `rescue=*`.

### `sources/base-system/btrfs-progs/Documentation/ch-quota-intro.rst`

- Status: `OK`
- Conceptual introduction to Btrfs quota groups (qgroups) and simple quotas (squota), with accounting semantics and use-case patterns.
- - Core metrics: `referenced` vs `exclusive` space.

### `sources/base-system/btrfs-progs/Documentation/ch-scrub-intro.rst`

- Status: `OK`
- Describes scrub scope, repair behavior, limitations, interruption handling, and IO-limiting methods.
- - Entry points: `btrfs scrub start|resume|limit`.

### `sources/base-system/btrfs-progs/Documentation/ch-seeding-device.rst`

- Status: `OK`
- Explains seeding-device workflow: immutable seed filesystem plus writable sprout device(s), including lifecycle and caveats.
- - Seeding flag toggles: `btrfstune -S 1` and `btrfstune -f -S 0`.

### `sources/base-system/btrfs-progs/Documentation/ch-subvolume-intro.rst`

- Status: `OK`
- Introduces subvolumes/snapshots semantics, flags, nesting behavior, mount interactions, inode properties, and performance notes.
- - Structural constants: top-level subvolume ID `5`; subvolume root inode `256`; empty nested-snapshot stub inode `2`.

- ... 16 more direct files omitted from this compact folder note.

## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
