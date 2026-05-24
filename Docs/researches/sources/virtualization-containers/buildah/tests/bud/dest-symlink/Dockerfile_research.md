# Research: sources/virtualization-containers/buildah/tests/bud/dest-symlink/Dockerfile

Source group: `group-027368-9dc8e4deb98c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/tests/bud/dest-symlink/Dockerfile`

### Purpose
Test fixture for Buildah `bud` behavior when `COPY` targets a destination path that is a symlink. It sets up a symlinked config directory and then copies a file into that path to verify destination resolution.

### Important symbols / configuration
- `FROM alpine`: minimal base image for fast test setup.
- `ENV HBASE_HOME="/usr/local/hbase"`: real directory path.
- `ENV HBASE_CONF_DIR="/etc/hbase"`: symlink path used as copy destination.
- `RUN mkdir $HBASE_HOME`: creates the real target directory.
- `RUN ln -s $HBASE_HOME $HBASE_CONF_DIR`: creates destination symlink.
- `COPY Dockerfile $HBASE_CONF_DIR`: core action under test; destination is symlink, source is build context file.

### Dependencies
- Depends on Alpine image availability.
- Depends on build context containing `Dockerfile` at root.
- Depends on Buildah/Dockerfile frontend semantics for `COPY` with symlink destinations.

### Integration role
Part of Buildah test corpus (`tests/bud/...`) validating file-copy correctness and symlink handling in image builds. Likely used to catch regressions in path resolution/symlink traversal logic.

### Risks
- Ambiguity across builders: some tools may differ on whether `COPY` follows symlink or replaces it.
- `COPY ... $HBASE_CONF_DIR` (without trailing slash) can be sensitive to parser/runtime interpretation.
- Test can become brittle if upstream `alpine` behavior or default shell handling changes.

### Study notes
- Key verification question: after build, does `Dockerfile` land in `/usr/local/hbase/` via `/etc/hbase` symlink?
- Compare with related tests using trailing slash (`$HBASE_CONF_DIR/`) and existing/non-existing destinations.
- Useful for understanding security and correctness boundaries around symlink destination handling in container build systems.

