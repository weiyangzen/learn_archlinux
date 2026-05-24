# Research: sources/virtualization-containers/buildah/tests/conformance/testdata/add/parent-clean/Dockerfile

Source group: `group-027464-fb4a7ecfca10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/tests/conformance/testdata/add/parent-clean/Dockerfile`

**Purpose**
- Minimal conformance fixture to validate how `ADD` handles a destination path that combines a symlink and `..` (`/symlink/..`), i.e., parent-path normalization around links.

**Important symbols / configuration**
- `FROM mirror.gcr.io/busybox`: tiny base image for deterministic shell utilities.
- `RUN ln -s /symlink-target/subdirectory /symlink`: creates a symlink whose parent semantics are central to the test.
- `ADD . /symlink/..`: key operation under test; copies build context to a normalized parent path derived from a symlinked destination.
- `RUN find /symlink* -print`: emits resulting paths for assertion/debug visibility.

**Dependencies**
- BusyBox tools (`ln`, `find`, `/bin/sh`).
- Build context contents (`.`) supplied by the test harness.
- Builder implementation of Dockerfile `ADD` path-cleaning and symlink behavior.

**Integration role**
- Part of Buildah conformance `ADD` testdata (`parent-clean` case), used to check compatibility and safety of destination path resolution.

**Risks / edge cases**
- Different engines may normalize `/symlink/..` differently when symlink traversal is involved.
- Potential security/path-traversal class bugs if parent cleaning is incorrect.
- Output-based validation (`find`) can be brittle if filesystem layout assumptions differ.

**Study notes**
- Focus on whether files from `.` land in the expected directory after resolving `symlink + ..`.
- Compare behavior against Docker/OCI expectations for `ADD` destination normalization with symlinks.

