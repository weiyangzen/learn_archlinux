# Research: sources/base-system/systemd/test/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.wants/mnt-automount2.automount

Source group: `group-009100-df0578d5ea6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.wants/mnt-automount2.automount`

**Purpose**
- Expected generated unit for an automount entry from `/etc/fstab` in `test-fstab-generator` case `test-18-options`.
- Verifies `systemd-fstab-generator` emits a `.automount` unit under `local-fs.target.wants/`.

**Important symbols / configuration**
- `[Unit]`
- `SourcePath=/etc/fstab`: traces origin of generated config.
- `Documentation=man:fstab(5) man:systemd-fstab-generator(8)`: metadata links.
- `[Automount]`
- `Where=/mnt/automount2`: automount trigger path.

**Dependencies**
- Implicitly tied to `systemd-fstab-generator` behavior and `local-fs.target` activation flow.
- No explicit `After=`/`Requires=` in this file; dependency edges are mostly implicit via target placement and automount semantics.

**Integration role**
- Acts as golden output fixture for regression testing generator output format/content.
- Confirms mountpoint path mapping and section/type selection (`[Automount]` vs `[Mount]`).

**Risks / edge cases**
- Small formatting/key-order differences can fail strict fixture comparisons even if behavior is equivalent.
- If generator defaults change, this fixture can become stale and produce noisy test failures.

**Study notes**
- Compare with corresponding `.mount` expected files in same test set to understand option-to-unit-type translation.
- Track how placement in `local-fs.target.wants/` encodes enablement semantics in generator tests.

---

## FILE: `sources/base-system/systemd/test/test-fstab-generator/test-18-options.fstab.expected/local-fs.target.wants/mnt-nofail.mount`

**Purpose**
- Expected generated mount unit for an `fstab` entry using `nofail`.
- Validates generator output for device-backed local mount with explicit mount option propagation.

**Important symbols / configuration**
- `[Unit]`
- `Documentation=man:fstab(5) man:systemd-fstab-generator(8)`
- `SourcePath=/etc/fstab`
- `After=blockdev@dev-sdx16.target`: ordering after block device target.
- `[Mount]`
- `What=/dev/sdx16`: source device.
- `Where=/mnt/nofail`: mountpoint.
- `Options=nofail`: propagated mount option under test.

**Dependencies**
- Depends on block device target naming (`blockdev@dev-sdx16.target`) produced from device path.
- Integrated with local filesystem boot path via directory placement under `local-fs.target.wants/`.

**Integration role**
- Golden fixture ensuring `nofail` option is preserved and unit ordering includes block-device readiness.
- Part of test matrix proving option handling in `systemd-fstab-generator`.

**Risks / edge cases**
- Device-to-unit escaping/naming changes (`/dev/sdx16` -> target name) can break expectation fixtures.
- Ambiguity between mount options and boot failure semantics may need cross-check against higher-level target dependencies.
- As fixture text, brittle to non-functional generator output changes.

**Study notes**
- Review related expected outputs in `test-18-options.fstab.expected/` to map which options affect `[Unit]` ordering vs `[Mount]` options.
- Useful anchor for understanding how `nofail` is represented in generated unit text, not just runtime behavior.

