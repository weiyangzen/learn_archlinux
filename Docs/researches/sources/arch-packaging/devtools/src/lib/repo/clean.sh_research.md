# Research: sources/arch-packaging/devtools/src/lib/repo/clean.sh

- Purpose: Implements `pkgctl repo clean`, removing untracked and ignored files (`git clean -x -d`) from one or more package repository working trees.
- Important symbols/config: `pkgctl_repo_clean_usage`, `pkgctl_repo_clean`; parses `--interactive` and `--dry-run`; defaults `paths=(".")` when no positional input; requires `PKGBUILD` and `.git` in each target.
- Dependencies: Sources `lib/common.sh` and `/usr/share/makepkg/util/message.sh`; relies on `die`, `msg_error`, `msg_success`, and Git CLI (`git clean`).
- Integration role: Cleanup helper for Arch packaging repos, mainly to clear build artifacts and ignored outputs before packaging or branch/version operations.
- Risks: Uses `git clean -x -d --force`, which deletes ignored files as well; only minimal guardrails (directory + `PKGBUILD` + `.git`) prevent accidental targeting; emoji output line may be less portable for constrained terminals.
- Study notes: The pre-check `git clean --dry-run` suppresses noise when nothing would be removed. Invalid options fail fast via `die`.
