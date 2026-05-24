# Research: sources/virtualization-containers/buildah/tests/bud/copy-parents/Containerfile-hardlinks

Source group: `group-027360-cdfdc66d1155`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/tests/bud/copy-parents/Containerfile`

**Purpose**
- Test `COPY` behavior with and without `--parents` in a Buildah `bud` build.
- Validate how path anchors (`./`) and glob/file vs directory sources affect destination layout.

**Important symbols / configuration**
- `FROM alpine`: provides minimal runtime and `find`.
- `COPY ./x/a.txt ./y/a.txt /no_parents/`: baseline copy (no parent directory preservation).
- `COPY --parents ... /parents/`: preserves source parent paths.
- `COPY --parents ./x/./y/* /parents_file_point/`: tests file-point anchor behavior (`./` split point).
- `COPY --parents ./x/./y/ /parents_dir_point/`: tests directory-point anchor behavior.
- `RUN find ...`: emits resulting tree for assertion by test harness.

**Dependencies**
- Buildah Dockerfile frontend (`bud`) implementing `COPY --parents`.
- Alpine/BusyBox `find`.
- Test fixture files/dirs (`./x`, `./y`, nested `x/y/...`) in this test directory.

**Integration role**
- Acts as a focused regression/behavior test for path-preservation semantics.
- Helps ensure compatibility with expected Dockerfile-style copy path handling.

**Risks / edge cases**
- Path normalization around `./` anchor can regress subtly.
- Glob expansion (`*`) may vary if source fixtures change.
- Assertions based on `find` output can be sensitive to output ordering/format differences.

**Study notes**
- Compare `/no_parents` vs `/parents` trees to isolate `--parents` effect.
- Verify anchor behavior: only path segments after the explicit `./` split should be preserved as intended.
- Confirm file-glob and directory source forms produce distinct expected layouts.

---

## `sources/virtualization-containers/buildah/tests/bud/copy-parents/Containerfile-hardlinks`

**Purpose**
- Test `COPY --parents` in a multi-stage scenario with symlink and hardlink presence.
- Check whether parent-path preservation works when copying from another build stage (`--from=0`).

**Important symbols / configuration**
- Stage 0 (`FROM alpine`):
  - `COPY --parents ./x/ ./y/ /`: seeds source tree.
  - `ln -s /x/z/b.txt /x/z/symlink-b.txt`: creates symlink.
  - `ln /x/z/a.txt /x/z/hardlink-a.txt` and `ln /x/y/b.txt /x/z/hardlink-y-b.txt`: create hardlinks.
- Stage 1 (`FROM scratch`):
  - `COPY --from=0 --parents ./x/ /parents`
  - `COPY --from=0 --parents ./x/./ /parents_dir_point/` (explicit dir-point anchor variant).

**Dependencies**
- Multi-stage build support in Buildah.
- Filesystem/link handling in builder/storage backend.
- Alpine `ln` utility for link setup.

**Integration role**
- Extends `--parents` coverage beyond simple local-context copy into inter-stage copy.
- Exercises interactions between path preservation and link-heavy trees.

**Risks / edge cases**
- Hardlink preservation may differ by storage driver or copy implementation.
- Symlink handling can change with security/path-resolution logic.
- `./` anchor handling in `--from` copies may diverge from context copies if code paths differ.

**Study notes**
- Verify resulting `/parents` and `/parents_dir_point` structures match expected anchored paths.
- Check inode/link-count expectations if test harness validates hardlinks.
- Confirm symlink target remains correct after stage-to-stage copy.

