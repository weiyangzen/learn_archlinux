# Research: sources/virtualization-containers/buildah/tests/conformance/testdata/add/parent-dangling/Dockerfile

Source group: `group-027465-4c6fd917be4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/add/parent-dangling/Dockerfile`

### Purpose
This fixture tests `ADD` behavior when the destination path traverses a symlinked parent directory (`/symlink/subdirectory/`). It is likely validating conformance around symlink resolution and whether content is added under the symlink target rather than replacing/failing unexpectedly.

### Important symbols / configuration
- `FROM mirror.gcr.io/busybox`
  - Minimal base image for filesystem-focused behavior checks.
- `RUN ln -s symlink-target /symlink`
  - Creates a dangling symlink (`/symlink -> symlink-target`) before `ADD`.
- `ADD . /symlink/subdirectory/`
  - Core operation under test: adds build context into a child path beneath the symlink.
- `RUN find /symlink* -print`
  - Emits resulting filesystem paths for assertion/debug in the conformance harness.

### Dependencies
- Build engine semantics for `ADD` and symlink handling (Buildah under conformance test).
- BusyBox userland tools (`ln`, `find`) for setup and inspection.
- Availability of `mirror.gcr.io/busybox`.

### Integration role
Part of Buildah conformance testdata for `ADD`; this case targets “parent-dangling” symlink edge behavior. Output from `find` is the observable artifact used by higher-level tests to compare engine behavior.

### Risks / edge cases
- Behavior may differ across engines (Docker/BuildKit/Buildah), especially around symlink traversal safety.
- Dangling symlink handling can vary by implementation/version, causing cross-runtime test drift.
- External image mirror availability can introduce non-functional failures.
- Potential security-sensitive area: path resolution through symlinked destinations.

### Study notes
- Confirm expected tree after `ADD` (where files actually land: symlink path vs resolved target path).
- Compare with sibling conformance cases (non-dangling parent symlink, file symlink, absolute/relative dest variants).
- Track any version-specific policy changes in `ADD` symlink resolution that may require fixture expectation updates.

