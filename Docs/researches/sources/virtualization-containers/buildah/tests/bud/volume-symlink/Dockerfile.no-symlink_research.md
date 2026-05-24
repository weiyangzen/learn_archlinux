# Research: sources/virtualization-containers/buildah/tests/bud/volume-symlink/Dockerfile.no-symlink

Source group: `group-027454-b254578c5053`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/tests/bud/volume-symlink/Dockerfile`

**Purpose**
- Test fixture for a `bud` (build-using-Dockerfile) scenario where `VOLUME` targets a symlink path (`/config`) instead of the real directory.

**Important symbols / configuration**
- `FROM alpine`: minimal base image.
- `RUN ... mkdir ... touch ... ln -s /home/app/myvolume /config`:
  - creates real directory `/home/app/myvolume`
  - seeds file `foo.txt`
  - creates symlink `/config -> /home/app/myvolume`
- `VOLUME ["/config"]`: declares the symlink path as a volume mount point.

**Dependencies**
- Alpine userspace tools (`mkdir`, `touch`, `ln`) and shell chaining semantics.
- Container build engine behavior for `VOLUME` path resolution (Buildah/Docker-compatible parser/executor).

**Integration role**
- Likely paired with a control case (`Dockerfile.no-symlink`) to validate symlink-aware vs direct-path volume handling in Buildah tests.

**Risks / edge cases**
- Engines may differ on whether `VOLUME` stores literal path vs resolved realpath.
- Symlink resolution timing (build-time metadata vs runtime mount behavior) can cause subtle regressions.
- Assumes root-writable filesystem locations and default permissions.

**Study notes**
- Compare produced image metadata (`Volumes` map) and runtime mount behavior against the non-symlink fixture.
- Pay attention to whether `/config` and `/home/app/myvolume` are treated equivalently by the test harness.

---

### FILE: `sources/virtualization-containers/buildah/tests/bud/volume-symlink/Dockerfile.no-symlink`

**Purpose**
- Baseline/control fixture for direct volume declaration on the real directory path, without symlink indirection.

**Important symbols / configuration**
- `FROM alpine`
- `RUN mkdir -p /home/app/myvolume && touch /home/app/myvolume/foo.txt`
- `VOLUME ["/home/app/myvolume"]`: direct declaration of actual directory.

**Dependencies**
- Same core Alpine tools and Dockerfile execution model.
- Build engine support for standard `VOLUME` metadata declaration.

**Integration role**
- Reference behavior for tests: helps isolate whether differences are caused specifically by symlink use in `VOLUME`.

**Risks / edge cases**
- Fewer path-resolution ambiguities than symlink variant.
- Still relies on expected persistence/overlay semantics for pre-created files under declared volume paths.

**Study notes**
- Use this as expected-stable behavior when diffing against symlink variant.
- If test failures appear only in symlink file, issue is likely in path canonicalization or mountpoint normalization logic.

