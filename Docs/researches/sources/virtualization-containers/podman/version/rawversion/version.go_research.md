# Research: sources/virtualization-containers/podman/version/rawversion/version.go

Source group: `group-036044-f11fe3b87bb8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/version/rawversion/version.go`

### Purpose
Defines a minimal, centralized raw version string (`"6.0.0-dev"`) for Podman/Quadlet-related version reporting without pulling in heavier semantic-version tooling.

### Important symbols / configuration
- `const RawVersion = "6.0.0-dev"`
  - Single source of truth in this package for the unparsed version text.
  - Current value indicates a development build (`-dev` suffix).

### Dependencies
- No imports.
- No runtime dependencies.
- Comment explicitly notes avoiding semver package linkage to reduce Quadlet binary size.

### Integration role
- Acts as a lightweight leaf package (`rawversion`) that other components can import when they only need the literal version string.
- Supports size-sensitive builds by keeping version exposure decoupled from semantic-version parsing logic.

### Risks
- Manual constant updates can drift from actual release/tag state if not synchronized in release workflow.
- Consumers may treat raw text as semver-compatible even when suffixes (`-dev`) require special handling.
- If multiple version constants exist elsewhere, inconsistency risk increases.

### Study notes
- Track where `rawversion.RawVersion` is consumed to understand whether callers parse it, display it, or gate behavior on it.
- Check release automation for how this constant is bumped and validated.
- Compare with any higher-level `version` packages to see where parsed/structured version logic is intentionally avoided.

