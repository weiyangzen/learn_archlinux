# Research: sources/virtualization-containers/libvirt/tests/storagepoolcapsschemadata/poolcaps-full.xml

Source group: `group-029826-d32e25bd318c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `poolcaps-fs.xml`

- **Purpose**: Test fixture for libvirt storage pool capability schema where only `fs` pools are enabled (`supported='yes'`) and most other pool backends are disabled. It validates parsing/validation behavior for a constrained host capability profile.
- **Important symbols/configuration**:
  - Root: `<storagepoolCapabilities>`.
  - Pool capability switch: `<pool type='...' supported='yes|no'>`.
  - `fs` pool:
    - `poolOptions.defaultFormat=auto`.
    - `sourceFormatType` enum includes local filesystem types (`ext2/3/4`, `xfs`, `vfat`, `gfs2`, `vmfs`, etc.).
    - `volOptions.defaultFormat=raw`.
    - `targetFormatType` enum includes many image/container formats (`raw`, `qcow2`, `vmdk`, etc.).
  - `dir`, `netfs`, `logical`, `disk`, `iscsi*`, `scsi`, `mpath`, `rbd`, `sheepdog`, `gluster`, `zfs`, `vstorage` mostly `supported='no'`.
  - `rbd` keeps an empty `targetFormatType` enum despite `volOptions` existing.
- **Dependencies**:
  - Consumed by libvirt test code that loads schema data fixtures for storage capability reporting/parsing.
  - Implicit dependency on stable pool type names and enum token spelling used by libvirt XML schema/contracts.
- **Integration role**:
  - Negative/partial-capability baseline: verifies toolchains/UI/API logic when backend support is sparse.
  - Ensures code does not assume every pool type is enabled and still handles optional sections.
- **Risks**:
  - Enum drift risk: if libvirt adds/removes format tokens, fixture can become stale and fail tests unexpectedly.
  - Empty enum for `rbd` may be misinterpreted by consumers as malformed instead of “no explicit formats”.
  - Repeated long `targetFormatType` lists across pools increase maintenance mismatch risk.
- **Study notes**:
  - Compare against full-capability fixture to isolate support-flag effects vs schema-shape effects.
  - Watch distinction between `poolOptions.sourceFormatType` (source/backend FS/protocol) and `volOptions.targetFormatType` (volume image/partition format).

## `poolcaps-full.xml`

- **Purpose**: Test fixture representing a maximal/fully capable storage backend matrix where all listed pool types are `supported='yes'`.
- **Important symbols/configuration**:
  - Same structural model as `poolcaps-fs.xml`, but support flags are all enabled.
  - Key pool classes covered: `dir`, `fs`, `netfs`, `logical`, `disk`, `iscsi`, `iscsi-direct`, `scsi`, `mpath`, `rbd`, `sheepdog`, `gluster`, `zfs`, `vstorage`.
  - `logical` uses `sourceFormatType` (`unknown`, `lvm2`); `disk` includes partition-table-like source formats (`gpt`, `dos`, `sun`, etc.) and partition target formats (`linux`, `fat32`, `linux-lvm`, etc.).
  - `rbd` again has empty `targetFormatType` enum with `defaultFormat=raw`.
- **Dependencies**:
  - Paired with schema/validator tests expecting complete capability exposure.
  - Depends on canonical pool type and enum vocabulary used by libvirt storage APIs.
- **Integration role**:
  - Positive “everything available” control case for parser, serializer, and capability-query logic.
  - Useful for regression tests where feature gating should not hide options.
- **Risks**:
  - Can mask real-world behavior if tests rely too heavily on this optimistic fixture.
  - Same duplication/consistency maintenance risk for repeated format lists.
  - Backward-compat issues if pool types are deprecated/renamed in future libvirt versions.
- **Study notes**:
  - Best used together with constrained fixtures (like `poolcaps-fs.xml`) to test both permissive and restrictive branches.
  - The primary variable across fixtures is `supported`; schema subtrees remain largely constant, enabling focused assertions on capability gating logic.

