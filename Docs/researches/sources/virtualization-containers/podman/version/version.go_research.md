# Research: sources/virtualization-containers/podman/version/version.go

Source group: `group-036043-f9cbc34a6f6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/version/version.go`

**Purpose**
- Defines Podman’s semantic version and API version matrix for two endpoint trees: `Libpod` and Docker-`Compat`.
- Centralizes “current” vs “minimal supported” API levels used for version negotiation.

**Important symbols / configuration**
- `type Tree int`, `type Level int`: enum-like key types for API tree and support level.
- Constants:
  - `Libpod`, `Compat` (`Tree`)
  - `CurrentAPI`, `MinimalAPI` (`Level`)
- `Version`: parsed from `rawversion.RawVersion` via `semver.MustParse`.
- `APIVersion`: nested map `map[Tree]map[Level]semver.Version`:
  - `Libpod`: current = `Version`, minimal = `4.0.0`
  - `Compat`: current = `1.44.0`, minimal = `1.24.0`
- Comment notes `/_ping` is unversioned and exposes API headers for client negotiation.

**Dependencies**
- `github.com/blang/semver/v4` for strict SemVer parsing/comparison.
- `go.podman.io/podman/v6/version/rawversion` as build-time version source.

**Integration role**
- Acts as canonical version metadata consumed by API routing/handlers and compatibility negotiation logic.
- Bridges internal Libpod API lifecycle with Docker Engine API compatibility expectations.

**Risks / caveats**
- `semver.MustParse(...)` will panic at init if version strings are malformed (both build version and hardcoded API strings).
- `iota` is shared across the single `const` block, so `CurrentAPI`/`MinimalAPI` are numeric `2`/`3` (not `0`/`1`); safe if used symbolically, risky if any code assumes ordinal values.

**Study notes**
- Key design choice: Libpod current API tracks build `Version`, while Compat API is pinned to Docker API versions.
- Good file to pair with request-version parsing and handler selection code to confirm how `Tree`/`Level` keys are consumed.

