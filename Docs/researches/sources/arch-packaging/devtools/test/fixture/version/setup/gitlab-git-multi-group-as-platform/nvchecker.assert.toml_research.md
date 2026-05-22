# Research: sources/arch-packaging/devtools/test/fixture/version/setup/gitlab-git-multi-group-as-platform/nvchecker.assert.toml

## Purpose
This assertion fixture defines the expected nvchecker source mapping for `kicad-library` using GitLab with a multi-segment namespace, used by devtools tests to validate version-source inference in "as-platform" scenarios.

## Important symbols and config
- `[kicad-library]`: package key expected to match `pkgbase` from `PKGBUILD`.
- `source = "gitlab"`: explicit platform selection.
- `gitlab = "kicad/libraries/kicad-packages3D"`: multi-group project path (group/subgroup/repo).
- `use_max_tag = true`: instructs tag-based version selection by highest semantic tag.

## Dependencies
- Depends on nvchecker schema/keys (`source`, `gitlab`, `use_max_tag`).
- Coupled to sibling `PKGBUILD` fixture for package identity and repository context.
- Consumed by devtools version test assertions, not by runtime packaging.

## Integration role
Acts as the expected normalized config produced or compared by the test harness for this fixture set. It is the authoritative assertion target for platform-based GitLab detection with subgroup paths.

## Risks and edge cases
- Only one project path is asserted even though `PKGBUILD` lists multiple GitLab repos; this narrows coverage to primary mapping behavior.
- `use_max_tag = true` assumes meaningful tags upstream; if mirrored into live tests, tag anomalies could affect determinism.
- Package table name must stay aligned with `pkgbase`; renames in `PKGBUILD` would silently invalidate test intent.

## Study notes
- This file is minimal by design; every key is signal-bearing for parser expectations.
- Useful template when adding fixtures for deeper GitLab namespaces or alternative tag strategies.
