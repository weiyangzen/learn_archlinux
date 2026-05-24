# Research: sources/virtualization-containers/buildah/tests/bud/from-with-arg/Containerfile

Source group: `group-027400-0b56d79b8736`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/tests/bud/from-with-arg/Containerfile`

**Purpose**
- Minimal test Containerfile validating `buildah bud` support for `ARG` expansion in both `FROM` and `COPY --from=...`.
- Specifically exercises dynamic stage/image selection and dynamic destination path handling.

**Important symbols / configuration**
- `ARG base` then `FROM ${base}`  
  - `base` controls the source image/stage used as the build root.
- `ARG toolchainname`  
  - Used in `COPY --from=${toolchainname}` to select the copy source image/stage at build time.
- `ARG destinationpath`  
  - Used as copy destination path: `COPY --from=${toolchainname} / ${destinationpath}`.
- `COPY --from=... / ...`  
  - Copies entire filesystem root from the referenced source into the chosen destination path in current stage.

**Dependencies**
- Requires build-time `--build-arg` values for `base`, `toolchainname`, and `destinationpath` (or defaults elsewhere, none defined here).
- Depends on Buildah/Dockerfile parser features for ARG interpolation in `FROM` and `COPY --from`.
- Depends on availability of referenced images/stages for `${base}` and `${toolchainname}`.

**Integration role**
- Acts as a focused regression/behavior test fixture under Buildah test suite (`tests/bud/...`).
- Confirms variable substitution behavior across multi-source build instructions, not app runtime behavior.

**Risks / edge cases**
- Missing args can make build fail early (`FROM` unresolved) or at copy step (`--from` unresolved).
- `COPY /` is broad; if source image is large, test may be heavy/slower.
- `destinationpath` must be valid/writable in target stage; malformed path can fail copy.
- Behavior can differ if `toolchainname` resolves to stage name vs external image; test harness must control inputs.

**Study notes**
- This fixture is intentionally tiny: all semantics are in ARG interpolation and `COPY --from`.
- Good candidate for pairing with test cases that vary:
  - valid image vs stage name in `toolchainname`,
  - absolute/relative destination path forms,
  - unset/empty args to verify error messaging.

