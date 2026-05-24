# Research: sources/base-system/systemd/src/repart/definitions/sysext.repart.d/30-root-verity-sig.conf

Source group: `group-008785-73ed7ec131a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/repart/definitions/sysext.repart.d/10-root.conf`

- **Purpose**: Defines the primary `root` partition content for a system extension image, with filesystem formatting and verity-data generation enabled.
- **Important configuration**
  - `Type=root`: GPT/root role partition.
  - `Format=erofs`: uses EROFS (read-only compressed filesystem), fitting immutable extension payloads.
  - `CopyFiles=/usr/` and `CopyFiles=/opt/`: includes these trees in the image payload.
  - `Verity=data`: this partition is the *data* side of a dm-verity set.
  - `VerityMatchKey=root`: logical key used to bind this partition to matching hash/signature partitions.
  - `Minimize=best`: requests aggressive size minimization.
- **Dependencies**
  - Requires `systemd-repart` partition-definition handling.
  - Depends on follow-up verity partitions using the same `VerityMatchKey=root`.
  - Implies tooling/runtime support for `erofs` and verity metadata flow.
- **Integration role**
  - Acts as the anchor payload partition; later files complete integrity metadata (`hash`, then `signature`) for this same root dataset.
- **Risks / caveats**
  - `CopyFiles` scope can unintentionally pull extra files if source trees are not curated.
  - `Minimize=best` may complicate reproducibility/debugging if content/layout changes across builds.
  - Any mismatch with paired verity partitions breaks integrity chain usability.
- **Study notes**
  - This file is the only one that defines filesystem format and file population; the next two are integrity companions.

## FILE: `sources/base-system/systemd/src/repart/definitions/sysext.repart.d/20-root-verity.conf`

- **Purpose**: Defines the `root-verity` hash partition corresponding to the root data partition.
- **Important configuration**
  - `Type=root-verity`: declares hash-tree partition role.
  - `Verity=hash`: marks it as dm-verity hash metadata.
  - `VerityMatchKey=root`: links to `10-root.conf` root partition.
  - `Minimize=best`: minimize partition size.
- **Dependencies**
  - Requires a matching `Verity=data` partition with the same key (`root`).
  - Depends on systemd-repart’s verity pairing logic.
- **Integration role**
  - Supplies hash tree used to verify the root payload at runtime or attach-time.
- **Risks / caveats**
  - Key mismatch (`VerityMatchKey`) would orphan this partition.
  - Omitting or misbuilding this partition would make verity enforcement impossible/incomplete.
- **Study notes**
  - Numeric prefix (`20-`) suggests ordered composition after root payload definition.

## FILE: `sources/base-system/systemd/src/repart/definitions/sysext.repart.d/30-root-verity-sig.conf`

- **Purpose**: Defines the signature partition for the root verity metadata.
- **Important configuration**
  - `Type=root-verity-sig`: signature-partition role.
  - `Verity=signature`: indicates signature material (not data/hash tree).
  - `VerityMatchKey=root`: ties signature to the same root verity set.
- **Dependencies**
  - Depends on the existence of the `root` data and `root-verity` hash partitions keyed as `root`.
  - Requires signature generation/validation support in the broader build/boot flow.
- **Integration role**
  - Final trust layer in the chain: payload (`data`) -> hash tree (`hash`) -> authenticity proof (`signature`).
- **Risks / caveats**
  - Missing/invalid signature breaks authenticated-verification workflows even if hash data exists.
  - No `Minimize` here (unlike previous files), so behavior may differ from data/hash entries.
- **Study notes**
  - Completes a three-part verity set coordinated solely through `VerityMatchKey=root` and partition `Type` roles.

