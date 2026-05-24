# Research: sources/virtualization-containers/moby/hack/dockerfile/etc/docker/daemon.json

Source group: `group-032684-fce79e192980`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/hack/dockerfile/etc/docker/daemon.json`

### Purpose
Defines Docker daemon runtime configuration, adding a custom OCI runtime named `crun` that points to a specific binary path.

### Important symbols / configuration
- `runtimes.crun.path = "/usr/local/bin/crun"`
  - Registers `crun` as an available runtime in dockerd.
  - Does **not** set `default-runtime`, so `runc` likely remains default unless overridden elsewhere.

### Dependencies
- Docker daemon (`dockerd`) must load this `daemon.json`.
- The binary `/usr/local/bin/crun` must exist and be executable.
- Runtime compatibility depends on containerd/runc integration expected by this Moby environment.

### Integration role
- Lives under `hack/dockerfile/etc/docker/`, suggesting use in development/test/build images rather than end-user host config.
- Enables explicit runtime selection (`--runtime=crun`) for test scenarios or feature validation in Moby workflows.

### Risks
- Hardcoded path can break if `crun` is installed elsewhere.
- If `crun` is missing, daemon startup or runtime selection may fail.
- No fallback/guard in this file itself; operational safety depends on image/build steps guaranteeing binary presence.

### Study notes
- Verify where this file is copied in Dockerfiles and when dockerd is started.
- Check whether CI/tests explicitly use `--runtime=crun`.
- Compare with any sibling configs that set `default-runtime` or add extra runtime options.

