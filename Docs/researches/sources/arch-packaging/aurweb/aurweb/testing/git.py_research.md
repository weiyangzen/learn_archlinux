# Research: sources/arch-packaging/aurweb/aurweb/testing/git.py

## Purpose
Implements `GitRepository`, a test utility that initializes and manages a local `aur.git` repository, then writes/commits package metadata (`PKGBUILD`, `.SRCINFO`) for package-centric tests.

## Important Symbols / Config
- `GitRepository(tmpdir)`: initializes `FileLock` for `aur.git` and one-time setup.
- `_setup(path)`: runs repository bootstrap commands:
  - `git init -q`
  - transfer hidden refs config
  - disable GPG signing
  - set local test identity
- `exec(cmdline)`: wrapper executing commands in repository root via `aurweb.util.shell_exec`.
- `commit(pkg, message)`: creates orphan branch at `refs/namespaces/{pkg.Name}/refs/heads/master`, renders templates, commits, returns commit hash.

## Dependencies
- Internal: `aurweb.models.Package`, `aurweb.templates.base_template`, `aurweb.util.shell_exec`, `aurweb.testing.filelock.FileLock`.
- Templates: `testing/PKGBUILD.j2`, `testing/SRCINFO.j2`.
- External: Git CLI available.

## Integration Role
Bridges database package fixtures to git-repo state expected by AUR workflows. Enables tests that require repository commit history and namespaced refs behavior.

## Risks
- Heavy reliance on `assert rc == 0`; failures may interrupt tests without cleanup.
- Commit message is interpolated into single-quoted shell command; embedded quote characters could break command in tests.
- Uses deprecated/legacy `py.path.local` typing from `py` package.

## Study Notes
- `git checkout --orphan` at namespaced ref avoids shared branch history between package commits.
- Template rendering pulls licenses/dependencies from related ORM objects, so fixture completeness matters.
- Lock-based setup prevents repeated git init under concurrent fixture access.
