# Research: sources/arch-packaging/aurweb/test/t1200-git-serve.t

## Purpose
Large end-to-end sharness suite for `aurweb/git/serve.py`, covering command routing, permission checks, package ownership workflows, flags/votes, and request lifecycle side effects.

## Important Symbols / Config
- `test_description='git-serve tests'`.
- Exercises command families: help/list-repos, upload/receive-pack, restore/adopt/disown, co-maintainer management, OOD flagging, vote/unvote.
- Validates role-dependent behavior (regular user vs Package Maintainer) and cross-user access boundaries.
- Uses repo namespace environment (`AUR_USER`, `AUR_PKGBASE`) and sqlite-backed state from `setup.sh`.
- Contains explicit checks for maintenance mode, IP logging, and ban enforcement.

## Dependencies
- `setup.sh` scaffolding, local git namespace fixture repository, sqlite DB records.
- Sharness helper primitives (`test_expect_success`, `test_must_fail`, `test_cmp`).

## Integration Role
Primary integration regression suite for SSH serve command policy and package governance actions.

## Risks
- High scenario density makes failures harder to localize quickly.
- Strong coupling to error text and command output can create brittle breakage on UX wording changes.
- Legacy shell format limits fixture composability compared to pytest.

## Study Notes
- Test inventory shows broad behavioral surface (40+ `test_expect_success` cases).
- Includes request-closure checks when packages are disowned, linking serve actions to request subsystem state.
