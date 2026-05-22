# Group Research: group-000147-23e6252578de (Worker slot 59)

## Scope summary
This group covers operational scripts under `aurweb/scripts` focused on user/admin utilities, package/archive generation, notifications, content rendering, and maintenance cron tasks.

## Key cross-cutting observations
- Most scripts depend on `aurweb.db` transaction helpers and shared config via `aurweb.config`.
- Notification and archive scripts are high-impact operational components with many external side effects (email, git, repository metadata sync, file publication).
- Several scripts are cron-oriented and assume stable config correctness without rich argument parsing.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/scripts/__init__.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/scripts/adduser.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/scripts/aurblup.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/scripts/config.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/scripts/git_archive.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/scripts/mkpkglists.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/scripts/notify.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/scripts/pkgmaint.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/scripts/popupdate.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/scripts/rendercomment.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/scripts/usermaint.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/scripts/votereminder.py_research.md`
