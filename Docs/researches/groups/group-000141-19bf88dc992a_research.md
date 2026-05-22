# Group Research Trace: group-000141-19bf88dc992a

## Scope summary
This group covers the `aurweb.git` SSH/Git serving and update-hook pipeline:
- Authentication command generation (`auth.py`)
- SSH action dispatch and package-maintenance commands (`serve.py`)
- Shared hook primitives (`update_common.py`)
- Two update-hook implementations (`update.py` modern `alpm`, `update_legacy.py` legacy `srcinfo`)
- Package marker (`__init__.py`)

## Cross-file integration map
- `auth.py` authenticates SSH key -> emits forced command with `AUR_USER` and `AUR_PRIVILEGED`.
- `serve.py` parses `SSH_ORIGINAL_COMMAND`, validates permission/state, and dispatches Git transport or maintenance actions.
- `serve.py` routes pushes/restores to update hook executable configured by `serve.git-update-cmd`.
- `update.py` is the main entry; `cli_main()` switches to `update_legacy.py` based on `update.alpm-parser`.
- `update.py` and `update_legacy.py` share core behaviors through `update_common.py`.

## Key system risks observed
- Authorization and role semantics are configuration/schema-sensitive.
- Update hooks are strict and can fail due to external dependencies (`pkgctl`, SPDX list files).
- Notification subprocesses are largely fire-and-forget; delivery failures are not strongly surfaced.
- Complex DB write paths across many tables raise regression risk on schema or parser changes.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/git/__init__.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/git/auth.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/git/serve.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/git/update.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/git/update_common.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/git/update_legacy.py_research.md`
