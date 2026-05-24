# Research: sources/base-system/systemd/.clusterfuzzlite/Dockerfile

Source group: `group-008405-98afb5c1e68b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/.clusterfuzzlite/Dockerfile`

### Purpose
Defines the ClusterFuzzLite/Oss-Fuzz build container setup for `systemd` fuzzing. It establishes a fuzzing base image, stages the repository source, and points the build entrypoint to a project script.

### Important Symbols / Configuration
- `FROM gcr.io/oss-fuzz-base/base-builder:v1`
  - Uses the standard OSS-Fuzz builder image (toolchain + fuzzing build environment).
- `ENV MERGE_WITH_OSS_FUZZ_CORPORA=yes`
  - Enables corpus merging with upstream OSS-Fuzz corpora during runs (shared seed corpus behavior).
- `COPY . $SRC/systemd`
  - Copies repo contents into the expected source root inside container.
- `WORKDIR $SRC/systemd`
  - Sets working directory for subsequent build steps.
- `COPY tools/oss-fuzz.sh $SRC/build.sh`
  - Installs project-specific fuzz build script at the path OSS-Fuzz tooling expects (`$SRC/build.sh`).

### Dependencies
- External container image: `gcr.io/oss-fuzz-base/base-builder:v1`.
- Relies on environment variable `$SRC` provided by OSS-Fuzz base image conventions.
- Requires `tools/oss-fuzz.sh` to exist and be compatible with OSS-Fuzz build expectations.

### Integration Role
This Dockerfile is the bridge between `systemd` source and ClusterFuzzLite execution. It ensures CI fuzz jobs run in a standardized OSS-Fuzz-compatible environment and invoke the repo’s fuzz build logic consistently.

### Risks
- Base image tag `v1` may drift over time (non-pinned digest), affecting reproducibility.
- Broad `COPY .` can include unnecessary files, increasing build context size/time.
- If `tools/oss-fuzz.sh` changes interface or disappears, fuzz build pipeline fails.
- Corpus merge behavior (`MERGE_WITH_OSS_FUZZ_CORPORA=yes`) can mask local-only corpus differences when debugging.

### Study Notes
- Validate how `tools/oss-fuzz.sh` maps to fuzz targets and sanitizer matrix.
- Check CI workflow references to this Dockerfile to confirm trigger paths and expected outputs.
- Consider whether digest pinning for `base-builder` is desirable for reproducible research runs.

