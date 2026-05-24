## FILE: `sources/virtualization-containers/moby/api/releases/v1.52.0-beta.toml`

### Purpose
Release metadata/config for a **pre-release** tag of the Moby API (`v1.52.0-beta`). It defines what commit/project/repo to release from, baseline previous version, and release-note preface text.

### Important Symbols / Configuration
- `commit = "HEAD"`  
  Release should be cut from current HEAD (dynamic, depends on checkout state).
- `project_name = "moby"`  
  Project identifier for release tooling/output.
- `github_repo = "moby/moby"`  
  Upstream GitHub repository target.
- `sub_path = "api"`  
  Release applies to `api` subdirectory scope (not full monorepo release).
- `ignore_deps = [ "github.com/moby/moby" ]`  
  Excludes self-dependency from dependency/release calculations.
- `previous = "v28.2.2"`  
  Prior reference point for changelog/diff generation.
- `pre_release = true`  
  Marks this as beta/pre-release.
- `preface = """..."""`  
  Human-facing release context: first dedicated Moby API release, continuing 1.x compatibility line, 52nd minor API release.

### Dependencies
- Directly references GitHub repo `moby/moby`.
- Implicit dependency on release automation that parses this TOML schema.
- Dependency filtering behavior influenced by `ignore_deps`.

### Integration Role
This file is likely consumed by a release pipeline/tooling for generating tags/changelogs/announcement text for the API release stream, especially now that API releases are separated from broader engine releases.

### Risks / Gotchas
- Using `HEAD` can create non-reproducible or accidental release targets if branch state changes.
- `previous = "v28.2.2"` must match actual prior API release lineage; mismatch would skew changelog ranges.
- `sub_path = "api"` assumes tooling correctly supports scoped releases in a monorepo.
- `pre_release = true` may alter publication channels/version semantics; downstream consumers must handle beta status.

### Study Notes
- Confirms intentional decoupling: “first dedicated release for the Moby API.”
- Versioning narrative mixes API `1.x` compatibility with “52nd minor” progression; worth mapping to Moby engine/repo tag strategy when analyzing release policy end-to-end.

