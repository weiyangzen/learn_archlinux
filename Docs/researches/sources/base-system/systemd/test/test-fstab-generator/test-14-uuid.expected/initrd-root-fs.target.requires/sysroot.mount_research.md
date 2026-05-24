# Research: sources/base-system/systemd/test/test-fstab-generator/test-14-uuid.expected/initrd-root-fs.target.requires/sysroot.mount

Source group: `group-009067-b75f9b3ebfcb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/test-fstab-generator/test-14-uuid.expected/initrd-root-fs.target.requires/sysroot.mount`

**Purpose**
- Golden/expected unit file used by systemd tests (`test-fstab-generator`) to verify `systemd-fstab-generator` output for an initrd root mount specified by UUID.
- Confirms generator behavior from `/proc/cmdline` into a concrete `.mount` unit.

**Important symbols / configuration**
- `[Unit]`
  - `SourcePath=/proc/cmdline`: provenance of generated config.
  - `Before=initrd-root-fs.target`: mount must be ready before initrd root-fs target completes.
  - `After=imports.target`: ordering with import-related initrd work.
  - `Requires=systemd-fsck-root.service` + `After=systemd-fsck-root.service`: hard dependency and ordering on root fsck.
  - `After=blockdev@dev-disk-by\x2duuid-...target`: waits for device target derived from UUID path (escaped in unit-name form).
- `[Mount]`
  - `What=/dev/disk/by-uuid/3f5ad593-4546-4a94-a374-bcfb68aa11f7`
  - `Where=/sysroot`
  - `Options=ro` (read-only initial root mount in initrd stage)

**Dependencies**
- Runtime/systemd units: `imports.target`, `systemd-fsck-root.service`, `blockdev@...target`, `initrd-root-fs.target`.
- Documentation references: `fstab(5)`, `systemd-fstab-generator(8)`.

**Integration role**
- Lives under `*.expected/` and is compared against actual generator output in tests.
- Validates UUID-based root device resolution, unit ordering, fsck coupling, and ro mount semantics for early boot.

**Risks / fragility**
- Highly sensitive to generator output formatting and dependency ordering; legitimate upstream behavior changes can break this expectation.
- UUID and escaped blockdev target name are exact-match fields; minor naming/escaping changes will fail test diffs.
- Assumes initrd boot flow conventions (`/sysroot`, fsck service naming) remain stable.

**Study notes**
- This fixture encodes both functional intent (mount root by UUID, ro) and boot graph intent (ordering/requirements).
- Useful as a reference when debugging regressions in `systemd-fstab-generator` around initrd root mount unit generation.

