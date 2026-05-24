# Research: sources/base-system/systemd/src/repart/definitions/portable.repart.d/30-root-verity-sig.conf

Source group: `group-008784-93d95b9525ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `10-root.conf` (`sources/base-system/systemd/src/repart/definitions/portable.repart.d/10-root.conf`)

- Purpose: Defines the primary `root` partition recipe for a portable image in `systemd-repart`, including filesystem creation and verity source data generation.
- Important symbols/config:
  - `Type=root`: marks this as the root payload partition.
  - `Format=erofs`: uses EROFS (read-only filesystem), consistent with immutable root images.
  - `CopyFiles=/`: copies the source tree into the partition image.
  - `Verity=data` + `VerityMatchKey=root`: this partition is the data side for dm-verity and is paired by key `root`.
  - `Minimize=best`: requests aggressive size minimization.
- Dependencies:
  - Requires `systemd-repart` support for EROFS and verity metadata workflows.
  - Assumes source file tree (`/` in repart build context) is prepared correctly.
- Integration role: Base layer of a 3-part verity chain (`root`, `root-verity`, `root-verity-sig`) used together to produce a verifiable portable root image.
- Risks:
  - `CopyFiles=/` can unintentionally include unexpected content if build root is not tightly controlled.
  - EROFS/read-only root may break workloads expecting writable root paths.
  - Over-minimization can expose size-estimation edge cases if late-added files exceed expected footprint.
- Study notes:
  - Track how repart defines copy source root for portable definitions.
  - Verify when EROFS image content hashing happens relative to minimize/compression.

### `20-root-verity.conf` (`sources/base-system/systemd/src/repart/definitions/portable.repart.d/20-root-verity.conf`)

- Purpose: Defines the hash partition that stores dm-verity hash tree data corresponding to the `root` partition.
- Important symbols/config:
  - `Type=root-verity`: partition type dedicated to root verity hashes.
  - `Verity=hash`: marks content as hash-tree output.
  - `VerityMatchKey=root`: binds this hash partition to the root partition with the same key.
  - `Minimize=best`: reduces partition size to needed minimum.
- Dependencies:
  - Depends on `10-root.conf` producing verity data for the same `VerityMatchKey`.
  - Requires kernel/userspace support for dm-verity consumption at boot/runtime.
- Integration role: Provides integrity verification material for the root partition; consumed with root data partition during verified mount.
- Risks:
  - Key mismatch (`VerityMatchKey`) would break root/hash pairing.
  - Any build nondeterminism in root content invalidates expected hash outputs.
- Study notes:
  - Check how repart orders generation of `Verity=data` and `Verity=hash` partitions.
  - Review partition GUID/type mapping for `root-verity` on target platforms.

### `30-root-verity-sig.conf` (`sources/base-system/systemd/src/repart/definitions/portable.repart.d/30-root-verity-sig.conf`)

- Purpose: Defines a signature partition for the verity root hash, enabling authenticated integrity (not just raw hash verification).
- Important symbols/config:
  - `Type=root-verity-sig`: signature partition for root verity.
  - `Verity=signature`: indicates signature material rather than hash tree.
  - `VerityMatchKey=root`: ties signature to the same root/hash set.
- Dependencies:
  - Depends on hash/root artifacts keyed as `root`.
  - Requires signing key/material configuration elsewhere (not present in this snippet).
- Integration role: Final trust anchor in the chain: `root` data -> `root-verity` hashes -> `root-verity-sig` signature.
- Risks:
  - Missing/invalid signing setup causes unusable signature partition.
  - If signature verification policy is strict, boot/mount failures occur on mismatch or key-rotation mistakes.
- Study notes:
  - Locate where signing keys and verification policy are configured in this repository.
  - Confirm runtime consumer path (systemd-stub/kernel/initrd flow) for `root-verity-sig` partitions.

