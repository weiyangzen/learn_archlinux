# Research: sources/arch-packaging/devtools/test/fixture/version/setup/gitlab-archlinux-tarball-as-platform/nvchecker.assert.toml

## Purpose
This fixture assertion file defines expected `nvchecker` source configuration for the `devtools` package in a GitLab-hosted release-tag workflow.

## Important Symbols and Config
- `[devtools]`: section key maps assertions to the `devtools` package namespace.
- `source = "gitlab"`: declares the provider backend.
- `gitlab = "archlinux/devtools"`: repository path used by the backend.
- `host = "gitlab.archlinux.org"`: overrides default GitLab host to Arch Linux’s self-hosted GitLab instance.
- `use_max_tag = true`: selects highest matching tag as version candidate.
- `prefix = "v"`: constrains/normalizes matching to `v`-prefixed tags.

## Dependencies
- Semantically depends on `nvchecker` TOML schema and gitlab source plugin behavior.
- Coupled to tag conventions in the upstream `archlinux/devtools` repository.

## Integration Role
This file acts as an expected-output/assertion fixture for tests validating generated or parsed nvchecker configuration from packaging metadata. It aligns with the companion `PKGBUILD` tarball URL pattern (`v${pkgver}`).

## Risks and Edge Cases
- `use_max_tag = true` may pick unintended tags if upstream introduces non-release high-sorting tags.
- `prefix = "v"` can silently exclude valid tags if upstream drops or alters prefixing.
- Host specificity (`gitlab.archlinux.org`) limits portability to default `gitlab.com` contexts.

## Study Notes
- Treat this file as strict assertion data, not dynamic config.
- Validation logic should confirm consistency with PKGBUILD version-source conventions, especially host, repo path, and `v` prefix.
