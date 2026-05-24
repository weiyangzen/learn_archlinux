# Research: sources/base-system/systemd/test/integration-tests/TEST-07-PID1/TEST-07-PID1.units/local-fs.target.wants/issue2730.mount

Source group: `group-008955-ae41e6c2dc82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/integration-tests/TEST-07-PID1/TEST-07-PID1.units/local-fs.target.wants/issue2730.mount`

**Purpose**
- Defines a `tmpfs` mount unit used by the PID1 integration test suite.
- Ensures a mount at `/issue2730` is brought up as part of local filesystem initialization, likely to validate behavior around mount ordering/alias handling for regression `issue2730`.

**Important symbols / configuration**
- `[Mount]`
- `What=tmpfs`: source is the kernel tmpfs pseudo-filesystem.
- `Where=/issue2730`: mount point path.
- `Type=tmpfs`: filesystem type.
- `[Install]`
- `WantedBy=local-fs.target`: install-time linkage to start with local filesystems.
- `Alias=issue2730-alias.mount`: alternate unit name for resolving/activation tests.

**Dependencies**
- Relies on systemd mount unit semantics and unit-name/path translation.
- Requires existence/creation handling of `/issue2730` by systemd mount logic.
- Pulled in by `local-fs.target` (explicit via `WantedBy`, and also implied here by placement in `local-fs.target.wants/`).

**Integration role**
- Lives under test fixture units for `TEST-07-PID1`, so it is part of end-to-end PID1 startup/mount behavior validation.
- The alias is likely used to confirm unit lookup/activation correctness when a mount unit has alternate naming.

**Risks / edge cases**
- Test fragility if mountpoint path assumptions differ across environments.
- Redundant pull-in mechanism (directory symlink + `WantedBy`) can obscure which installation path is under test.
- Alias collisions are possible if another unit defines `issue2730-alias.mount` in the same namespace.

**Study notes**
- Compare with other mount fixtures in the same test to see the exact assertion for “issue2730”.
- Check corresponding test scripts/log expectations for references to `issue2730.mount` vs `issue2730-alias.mount`.
- Useful focus areas: mount unit naming, alias resolution, and local-fs target ordering in PID1 integration tests.

