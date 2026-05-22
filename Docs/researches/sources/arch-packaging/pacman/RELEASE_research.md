# Research: sources/arch-packaging/pacman/RELEASE

## Purpose
Operational checklist for preparing and publishing pacman releases.

## Important Symbols / Config
- Pre-release/build gates:
- `ninja dist` must succeed.
- freeze development; update `NEWS`/`README`; bump versions.
- Translation workflow via Transifex (`tx-cli pull/push`, `build-aux/update-po`, lint/fix translation errors).
- Release mechanics:
- signed git tag,
- signed tarballs,
- GitLab release creation/upload,
- release branch creation (`release/?.?.x`),
- update `.gitlab-ci.yml` Pages branch target.
- Point-release policy:
- bugfixes land on master first,
- cherry-pick with `-x` to release branch,
- translations pulled to release branch.

## Dependencies
- Git/GitLab release tooling, Meson/Ninja dist targets, Transifex CLI, translation validation tools.

## Integration Role
Defines reproducible governance process from code freeze to published artifacts/docs.

## Risks
- Manual checklist steps can be missed without automation.
- Branch-name dependent CI/docs publishing can silently fail if not updated.

## Study Notes
- Complements `.gitlab-ci.yml` and `NEWS` as the release discipline backbone.
