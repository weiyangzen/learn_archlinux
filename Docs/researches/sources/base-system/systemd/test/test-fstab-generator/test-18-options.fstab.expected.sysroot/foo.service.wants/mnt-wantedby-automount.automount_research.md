# Research: sources/base-system/systemd/test/test-fstab-generator/test-18-options.fstab.expected.sysroot/foo.service.wants/mnt-wantedby-automount.automount

Source group: `group-009087-b35249a1b4a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/test-fstab-generator/test-18-options.fstab.expected.sysroot/foo.service.wants/mnt-wantedby-automount.automount`

**Purpose**
- Golden expected unit output for `systemd-fstab-generator` when an `/etc/fstab` entry results in an `.automount` unit linked under `foo.service.wants/`.
- Verifies generator emits a minimal automount unit with correct mount point and provenance metadata.

**Important symbols / configuration**
- `[Unit]`
  - `SourcePath=/etc/fstab`: traces generated content to fstab input.
  - `Documentation=man:fstab(5) man:systemd-fstab-generator(8)`: standard generated docs references.
- `[Automount]`
  - `Where=/mnt/wantedby-automount`: automount trigger path.

**Dependencies**
- Implicit dependency on `systemd-fstab-generator` behavior and parser semantics for fstab options.
- Tied to test fixture naming/layout under `foo.service.wants/` to validate symlink/installation expectations.

**Integration role**
- Acts as a regression oracle in systemd test suite: confirms generated `.automount` unit content is stable and correct for this scenario.

**Risks**
- Brittle against intentional generator output formatting/key-order changes.
- Narrow coverage: validates static unit text, not runtime automount behavior.

**Study notes**
- Compare with sibling generated `.mount` in same test case to understand split between mount metadata and automount trigger.
- Track how `x-systemd.*` fstab options map into placement under `<unit>.wants/` vs unit body fields.

---

### FILE: `sources/base-system/systemd/test/test-fstab-generator/test-18-options.fstab.expected.sysroot/foo.service.wants/mnt-wantedby.mount`

**Purpose**
- Golden expected `.mount` unit generated from fstab for a mount associated with `foo.service` via `x-systemd.wanted-by=foo.service`.
- Confirms mount unit includes expected lifecycle ordering and explicit mount parameters.

**Important symbols / configuration**
- `[Unit]`
  - `DefaultDependencies=no`: generator disables default deps for this mount unit.
  - `Conflicts=umount.target`, `Before=umount.target`: shutdown ordering semantics.
  - `After=blockdev@dev-sdx7.target`: device availability ordering for `/dev/sdx7`.
  - `SourcePath=/etc/fstab`, `Documentation=...`: provenance/docs.
- `[Mount]`
  - `What=/dev/sdx7`: source block device.
  - `Where=/mnt/wantedby`: mount point.
  - `Options=x-systemd.wanted-by=foo.service`: preserves systemd-specific fstab option in generated unit.

**Dependencies**
- Depends on block-device target naming (`blockdev@dev-sdx7.target`) produced by generator logic.
- Depends on fstab option translation for `x-systemd.wanted-by`.

**Integration role**
- Verifies generator correctly creates mount unit semantics and ties installation context to `foo.service.wants` directory for dependency wiring.

**Risks**
- Device-target naming conventions may evolve, causing expected-file churn.
- Presence of `x-systemd.wanted-by` in `Options=` may be surprising if future normalization/filtering rules change.

**Study notes**
- Cross-check expected linkage location (`foo.service.wants/`) with unit-body `Options=` to distinguish install-time vs runtime semantics in generator output.
- Useful reference for understanding explicit unmount ordering in generated mount units.

