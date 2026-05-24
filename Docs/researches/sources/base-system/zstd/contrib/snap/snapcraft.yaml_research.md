# Research: sources/base-system/zstd/contrib/snap/snapcraft.yaml

Source group: `group-009579-6f8dadcbf415`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/zstd/contrib/snap/snapcraft.yaml`

### Purpose
Snapcraft manifest for packaging `zstd` into a Snap package, exposing CLI tools (`zstd`, `zstdgrep`, `zstdless`) for local use and testing.

### Important Symbols / Configuration
- `name: zstd`, `version: git`: package identity; version is tied to source state rather than a fixed release.
- `summary` / `description`: store-facing metadata describing zstd’s compression goals.
- `grade: devel`: marks build as development-only (not for stable channel release).
- `confinement: devmode`: relaxed confinement for development; not strict sandboxing.
- `apps`:
  - `zstd` -> `usr/local/bin/zstd`
  - `zstdgrep` -> `usr/local/bin/zstdgrep`
  - `zstdless` -> `usr/local/bin/zstdless`
  - each declares `plugs: [home, removable-media]` for file access.
- `parts.zstd`:
  - `source: .` (build from repository root relative to snapcraft context)
  - `plugin: make` (uses Make-based build flow)
  - `build-packages: [g++]` (minimal listed build dependency)

### Dependencies
- Build-time: `g++` (explicit).
- Implicit: Snapcraft toolchain + `make` plugin behavior; binaries must be installed under `usr/local/bin` to match app commands.

### Integration Role
Provides a Snap packaging path under `contrib/snap`, likely optional/distribution-oriented rather than core build logic. Integrates repository source with Snap ecosystem for easy install/testing on Ubuntu/Snap-enabled systems.

### Risks / Gaps
- `version: git` reduces reproducibility and release traceability.
- `confinement: devmode` and `grade: devel` prevent production-grade store release posture.
- Potential command-path mismatch risk if upstream install prefix changes and no longer places binaries in `usr/local/bin`.
- Build dependency list appears minimal; if Makefile needs extra libs/tools, snap build may fail in clean environments.

### Study Notes
- Verify how upstream `Makefile` installs paths inside Snap staging to confirm `apps.command` correctness.
- Check whether strict confinement is feasible by narrowing required interfaces beyond `home` and `removable-media`.
- For release-readiness, plan migration to pinned versioning (`version` from tag/commit metadata) and `grade: stable`.

