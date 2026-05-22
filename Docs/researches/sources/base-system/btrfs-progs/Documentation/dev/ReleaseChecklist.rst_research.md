# Research: sources/base-system/btrfs-progs/Documentation/dev/ReleaseChecklist.rst

## Purpose
Compact release operations checklist for `btrfs-progs`, covering final code prep, prechecks, packaging, tagging, publication, and announcement.

## Important symbols/config
- Test gates: local functional tests (default/ASAN/UBSAN), `tests/build-tests.sh`, fstests, GitHub Actions branches.
- Python `btrfsutil` publication flow: `python3 -m build`, `twine check`, `twine upload`.
- Release actions: signed tag, tarball build/upload to kernel.org, docs generation, branch/tag refresh.
- Post-release actions: mailing list announcement, IRC/title update, GitHub release + static artifact transfer.

## Dependencies
- Depends on OBS packaging workflows, CI pipelines, PyPI credentials/token, kernel.org publication access, and GitHub CLI (`gh`).

## Integration role
Operational runbook reducing release-time omissions and preserving repeatable shipping quality.

## Risks
- Checklist can silently age as CI branch names, scripts, or publishing steps evolve.
- Missing any step can break downstream package trust (e.g., unsigned tags, incomplete artifacts).

## Study notes
- Best used as a gated sign-off document during release candidate finalization.
