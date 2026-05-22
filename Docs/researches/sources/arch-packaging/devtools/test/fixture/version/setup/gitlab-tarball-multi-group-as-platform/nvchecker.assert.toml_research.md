# Research: sources/arch-packaging/devtools/test/fixture/version/setup/gitlab-tarball-multi-group-as-platform/nvchecker.assert.toml

## Purpose
This assertion fixture defines expected `nvchecker` configuration for the paired `PKGBUILD` test case. It verifies that the package should be interpreted as a GitLab-backed source with a multi-segment project path and `use_max_tag` enabled.

## Important Symbols and Config
- TOML table: `[kicad-library]`
- `source = "gitlab"`: selects the GitLab backend.
- `gitlab = "kicad/libraries/kicad-packages3D"`: explicit subgroup/project path (three path segments).
- `use_max_tag = true`: instructs version resolution to pick the highest available tag.

## Dependencies
- Depends on `nvchecker` schema/semantics for `gitlab` source definitions.
- Coupled to the sibling `PKGBUILD` fixture naming (`kicad-library`) and source URL project path.

## Integration Role
Used by devtools tests as expected-output/assertion data when transforming or inferring `nvchecker` config from packaging sources. It is effectively the oracle for this fixture scenario.

## Risks and Edge Cases
- If GitLab path parsing logic drops subgroup components, this assertion will fail.
- `use_max_tag = true` can diverge from pinned archive versions (as intentionally demonstrated by the PKGBUILD tarball URL).
- Fixture stability depends on test design, not live network data; real upstream tag churn should not affect deterministic tests if mocked.

## Study Notes
- The key learning is path fidelity: project ID must remain `kicad/libraries/kicad-packages3D`, not collapsed.
- This file should be reviewed together with the PKGBUILD fixture to understand source-to-nvchecker normalization rules.
