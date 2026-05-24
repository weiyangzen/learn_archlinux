# Research: sources/base-system/systemd/src/repart/definitions/confext.repart.d/30-root-verity-sig.conf

Source group: `group-008783-fcd082ee9ac6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `10-root.conf` (`sources/base-system/systemd/src/repart/definitions/confext.repart.d/10-root.conf`)
- **Purpose**: Defines the primary `root` partition template for this repart definition set, packaging `/etc/` into an immutable filesystem image.
- **Important symbols/config**:
  - `Type=root`: GPT partition role is root filesystem payload.
  - `Format=erofs`: Uses EROFS (read-only compressed FS), consistent with immutable content.
  - `CopyFiles=/etc/`: Source content for this partition is `/etc/`.
  - `Verity=data` + `VerityMatchKey=root`: Marks this as the data side of a dm-verity pair keyed by `root`.
  - `Minimize=best`: Requests aggressive size minimization.
- **Dependencies**:
  - Requires systemd-repart support for EROFS and verity metadata generation.
  - Logically depends on matching `root-verity` and optional signature partition definitions in sibling files.
- **Integration role**: Serves as the data partition that later verity/hash/signature partitions authenticate.
- **Risks / constraints**:
  - Hard-coding `/etc/` assumes build/runtime context provides expected tree.
  - Read-only format means post-build mutation is not expected.
  - `Minimize=best` may make sizing/debugging less predictable if content changes frequently.
- **Study notes**:
  - This file is the anchor of the set; other files reference it via `VerityMatchKey=root`.
  - Good candidate to compare with other repart definitions (e.g., rootfs or sysext layouts) to understand shared verity patterns.

---

### `20-root-verity.conf` (`sources/base-system/systemd/src/repart/definitions/confext.repart.d/20-root-verity.conf`)
- **Purpose**: Defines the hash-tree partition corresponding to the `root` data partition.
- **Important symbols/config**:
  - `Type=root-verity`: Partition type for dm-verity hash data.
  - `Verity=hash`: Declares this partition stores the verity hash tree.
  - `VerityMatchKey=root`: Binds to the `root` partition defined in `10-root.conf`.
  - `Minimize=best`: Minimizes partition size to required content.
- **Dependencies**:
  - Depends on a matching partition with `Verity=data` and same match key (`root`).
  - Consumed by boot/runtime stack that activates dm-verity for root content.
- **Integration role**: Supplies integrity metadata that verifies blocks of the EROFS root partition.
- **Risks / constraints**:
  - Match-key mismatch would break pairing and integrity setup.
  - Any root content change requires regenerating corresponding hash partition.
- **Study notes**:
  - This is the “hash companion” to `10-root.conf`; ordering/name (`20-...`) suggests staged construction after data partition definition.

---

### `30-root-verity-sig.conf` (`sources/base-system/systemd/src/repart/definitions/confext.repart.d/30-root-verity-sig.conf`)
- **Purpose**: Defines the signature partition for the verity root setup.
- **Important symbols/config**:
  - `Type=root-verity-sig`: Partition type for verity signature material.
  - `Verity=signature`: Marks partition as storing signature data.
  - `VerityMatchKey=root`: Associates signature with the same `root` data/hash set.
- **Dependencies**:
  - Depends on the `root`/`root-verity` pair and signing workflow that emits verity signatures.
  - Requires consumers that validate signature in boot/verification path.
- **Integration role**: Adds authenticity on top of integrity (hash tree), completing a signed verity chain.
- **Risks / constraints**:
  - Missing/invalid signature handling depends on downstream policy (not visible here).
  - No `Minimize` explicitly set; behavior falls back to tool defaults.
- **Study notes**:
  - This is optional in many verity designs; presence here indicates intent for signed verity artifacts, not just unsigned hash verification.

