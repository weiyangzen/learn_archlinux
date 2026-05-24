# Research: sources/base-system/zstd/contrib/docker/Dockerfile

Source group: `group-009559-71b682fbaf8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/zstd/contrib/docker/Dockerfile`

### Purpose
Provides a two-stage Docker build for `zstd`: compile from source in a builder image, then copy installed artifacts into a minimal runtime image.

### Important Symbols / Configuration
- `FROM alpine@sha256:... as builder`: pinned Alpine base for reproducibility/supply-chain control.
- `apk --no-cache add make gcc libc-dev`: minimal toolchain needed to compile.
- `COPY . /src` + `make && make DESTDIR=/pkg install`: builds current repo content and stages install under `/pkg`.
- Second `FROM alpine@sha256:...`: clean runtime stage.
- `COPY --from=builder /pkg /`: transfers only installed files.
- License handling:
  - `RUN mkdir -p /usr/local/share/licenses/zstd`
  - `COPY --from=builder /src/LICENSE /usr/local/share/licences/zstd/`
- `CMD ["/usr/local/bin/zstd"]`: default container command.

### Dependencies
- Docker with multi-stage build support.
- Alpine package manager (`apk`) and packages: `make`, `gcc`, `libc-dev`.
- Project Makefile/install targets behaving correctly with `DESTDIR`.

### Integration Role
- Serves as containerized build+runtime path for zstd in `contrib/docker`.
- Useful for reproducible local testing and distribution of a tiny runtime image containing zstd binary/tools.

### Risks / Issues
- Path mismatch typo risk: directory created as `licenses` but copy target uses `licences`; likely leaves license in unintended location or fails depending on path existence.
- `COPY . /src` pulls full repo context; may increase build time and include unintended files if `.dockerignore` is weak/missing.
- Runtime image still Alpine-based, not distroless; attack surface is reduced but not minimal-minimal.
- Pinning digest improves reproducibility but requires manual updates for security patches.

### Study Notes
- Confirm install outputs: whether `/usr/local/bin/zstd` is produced in `/pkg`.
- Verify intended license directory spelling and downstream packaging expectations.
- Check for `.dockerignore` and whether only necessary build context is sent.

---

## FILE: `sources/base-system/zstd/contrib/docker/README.md`

### Purpose
Documents prerequisites and basic usage for building/running the zstd Docker image.

### Important Symbols / Configuration
- Requires Docker `>= 17.05` (multi-stage build era).
- Build command: `docker build -t zstd .`
- Smoke test pipeline:
  - `echo foo | docker run -i --rm zstd | docker run -i --rm zstd zstdcat`
  - Validates compress + decompress round trip.

### Dependencies
- Docker Engine/CLI on Linux.
- Access to Docker docs link for installation guidance.

### Integration Role
- Lightweight operator guide for `contrib/docker`.
- Provides a minimal functional test to confirm image correctness.

### Risks / Issues
- Install docs link points to an old Docker CE Ubuntu page path; may be stale over time.
- Version floor (`17.05`) may be historically correct but likely outdated relative to modern Docker releases.
- No mention of required build context location (implicitly repo root/subdir) or expected output artifacts.

### Study Notes
- Good quick validation pattern: chained `docker run` for `zstd` + `zstdcat`.
- Consider updating docs to current Docker install URL and clarifying context/path assumptions.

