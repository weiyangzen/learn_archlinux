# Research: sources/arch-packaging/aurweb/test/t1400-git-update-legacy.t

## Purpose
Legacy-parser counterpart to `t1300`, validating git update hook behavior under historical `.SRCINFO` parsing path.

## Important Symbols / Config
- `test_description='git-update tests (legacy parser)'`.
- Contains near-parity scenario set with `t1300`: branch rules, force-push restrictions, required metadata/files, subtree policies, blacklist/official package/hijack checks.
- Uses same `dump_package_info()` pattern and setup scaffold.
- Key difference: tests legacy parser behavior and excludes ALPM-only semantics.

## Dependencies
- Depends on `setup.sh` config path where ALPM parser flag is not enabled.
- Uses sharness + git + sqlite tooling stack.

## Integration Role
Regression safety net for environments or code paths still tied to legacy parser implementation.

## Risks
- Duplicate scenario maintenance across `t1300`/`t1400` risks drift and inconsistent coverage.
- Legacy path may receive less attention as migration to ALPM parser progresses.

## Study Notes
- Useful for differential analysis when parser behavior changes; same scenario names simplify comparison.
