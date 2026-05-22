# Research: sources/arch-packaging/aurweb/test/t1100-git-auth.t

## Purpose
Validates `aurweb/git/auth.py` SSH key authentication behavior for normal users, package maintainers, unsupported key types, and unknown keys.

## Important Symbols / Config
- `test_description='git-auth tests'`.
- Uses fixture data from `setup.sh` (`AUTH_KEYTYPE_USER`, `AUTH_KEYTYPE_PM`, etc.).
- Assertions inspect `AUR_USER` and `AUR_PRIVILEGED` output.
- Uses `test_must_fail` for unsupported key type path.

## Dependencies
- Requires `cover` wrapper and `$GIT_AUTH` path provided by setup.
- Depends on sqlite seed rows and SSH key records inserted in setup.

## Integration Role
Fast gate test for auth hook correctness before more complex git serve/update workflows run.

## Risks
- Relies on textual env output contract from `auth.py`; output format changes can break tests without semantic regressions.

## Study Notes
- Includes both explicit negative validation (unsupported type) and silent-miss behavior (wrong key => empty output).
