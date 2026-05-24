# Research: sources/virtualization-containers/buildah/tests/bud/preserve-volumes/Dockerfile

Source group: `group-027431-6a4ab8c090c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/tests/bud/preserve-volumes/Dockerfile`

### Purpose
Test fixture Dockerfile for Buildah `bud` volume-preservation behavior, especially around `VOLUME` boundaries and `--compat-volumes` semantics (what filesystem changes are retained or discarded before/after volume declaration).

### Important Symbols / Configuration
- `FROM alpine`: minimal base image for deterministic test setup.
- Repeated `dd if=/dev/zero bs=512 count=1 of=...`: creates tiny marker files used as presence/absence assertions.
- `VOLUME /vol/subvol` (declared early): marks nested path as a volume boundary.
- `VOLUME /vol` (declared later): promotes parent path to volume after prior writes.
- Redundant `VOLUME /vol/subvol`: validates duplicate/nested volume handling.
- `ADD Dockerfile /vol/Dockerfile` and `/vol/Dockerfile2` + `stat`: verifies `ADD` content persists regardless of compat volume mode.

### Dependencies
- Requires standard Dockerfile instructions supported by Buildah/OCI build pipeline.
- Relies on `dd` and `stat` availability in Alpine userland.
- Semantics depend on Buildah implementation of volume compatibility mode and layer commit behavior.

### Integration Role
- Lives under `tests/bud/preserve-volumes`, so it is a targeted regression/behavior test input.
- Encodes expected differences between normal and `--compat-volumes` behavior:
  - Files created under a declared/frozen volume should be dropped in compat mode.
  - Non-volume paths (at the time of write) should persist until later volume declaration rules apply.
  - `ADD` files are expected to persist in both modes.

### Risks / Edge Cases
- Highly sensitive to builder interpretation of nested/redeclared volumes (`/vol` vs `/vol/subvol`).
- Could become brittle if upstream Docker/Buildah volume semantics evolve.
- Implicit assumptions about `ADD` bypassing volume wipe behavior may differ across engines.
- Marker-file approach tests existence, not full metadata/content integrity.

### Study Notes
- This file is best read as a timeline of filesystem freeze points:
  1. Create tree and seed file under `/vol/subvol/...`.
  2. Declare subvolume, then attempt writes expected to be discardable.
  3. Write outside declared volume (`/vol/volfile`) before `/vol` becomes volume.
  4. Declare parent volume and re-test discard behavior.
  5. Confirm `ADD` persistence and nested dir survivability after caching/volume declaration.

