# Research: sources/arch-packaging/aurweb/test/t1300-git-update.t

## Purpose
Comprehensive integration tests for `aurweb/git/update.py` using ALPM parser mode, validating push-hook policy, metadata validation, and anti-abuse constraints.

## Important Symbols / Config
- `test_description='git-update tests (ALPM parser)'`.
- `USE_ALPM_PARSER=1` toggles parser backend in `setup.sh` config.
- `dump_package_info()` helper inspects resulting package metadata via sqlite.
- Coverage includes:
  - fast-forward/non-fast-forward policy and overwrite exceptions
  - required files (`PKGBUILD`, `.SRCINFO`) semantics
  - allowed/disallowed subdirectory structures (`keys/pgp`, `licenses/spdx` cases)
  - max blob size enforcement
  - `.SRCINFO` field validation (pkgbase/pkgname/pkgver/pkgrel/epoch/url/source)
  - blacklist and official-provider conflict checks
  - hijack prevention

## Dependencies
- Requires seeded repo namespaces, sqlite DB, and parser switch from `setup.sh`.
- Depends on shell/git tooling and update hook script behavior.

## Integration Role
Acts as policy compliance contract for accepted/rejected pushes in modern parser path.

## Risks
- Long scenario list is expensive to run/maintain.
- Validation error message coupling can cause noisy failures for benign message refactors.
- Parser-specific expectations may diverge from legacy branch if not kept synchronized.

## Study Notes
- This suite is one half of a dual-path strategy; mirrored by legacy parser suite in `t1400`.
