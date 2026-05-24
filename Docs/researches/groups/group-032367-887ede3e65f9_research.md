## FILE: `sources/virtualization-containers/moby/client/releases/v0.1.0-beta.toml`

### Purpose
Release metadata/config for a **pre-release tag** of the Moby client (`v0.1.0-beta`). It defines what commit to tag, project/repo identity, prior version baseline, and release-note preface text.

### Important symbols / configuration
- `commit = "HEAD"`: tag is generated from the current tip at release time.
- `project_name = "moby"` and `github_repo = "moby/moby"`: binds release to upstream Moby GitHub project.
- `sub_path = "client"`: scopes the release to the client subtree/component.
- `ignore_deps = ["github.com/moby/moby"]`: excludes this dependency from dependency-change handling/changelog logic (likely to avoid self-referential noise).
- `previous = "v28.2.2"`: previous release anchor for comparisons/changelog generation.
- `pre_release = true`: explicitly marks this as a prerelease.
- `preface` block: human-facing release framing; states this is the first dedicated client release and 0.x API instability expectation.

### Dependencies
- Directly references module path `github.com/moby/moby` in `ignore_deps`.
- Implicit dependency on release automation that understands this TOML schema (key semantics are tooling-driven, not self-validating in file).

### Integration role
Acts as an input artifact for release tooling in the `client` release lane, enabling a distinct client version stream decoupled from broader engine/repo versioning while still tied to the same upstream repository.

### Risks
- `commit = "HEAD"` can reduce reproducibility if release job runs from an unexpected ref/state.
- `previous = "v28.2.2"` mixes a new `0.x` client line with an older `v28.x` anchor; if tooling assumes monotonic semver lineage, diff/changelog behavior may be surprising.
- `ignore_deps` entry could hide meaningful self-module change signals if over-broad.
- `pre_release = true` must be honored consistently by downstream publishing/distribution to avoid accidental stable exposure.

### Study notes
- Confirm which release tool consumes this schema and how it resolves `HEAD` (local checkout vs CI ref).
- Verify how `sub_path` affects changelog scope and artifact packaging.
- Check whether `previous` is only a changelog baseline or also used for version validation logic.
- Audit prerelease propagation path (Git tag, GitHub release, package metadata) to ensure beta status is preserved end-to-end.
