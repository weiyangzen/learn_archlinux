# Group Research: group-000200-b6a380311abe

## Scope Summary
This group covers `sources/arch-packaging/aurweb/test` infrastructure and selected test suites spanning:
- Test execution orchestration (`Makefile`, README).
- Shared pytest and sharness setup/runtime (`conftest.py`, `setup.sh`, `sharness.sh`).
- Legacy shell integration suites for git auth/serve/update hooks (`t1100`, `t1200`, `t1300`, `t1400`).
- Python model/script/route tests for accounts, auth, config, db, caches, captcha, archives, and utility helpers.

## Cross-File Integration Notes
- `conftest.py` is the pytest backbone; most Python files depend on `db_test` and related fixtures.
- `setup.sh` + `sharness.sh` are the shell-suite backbone; `t11xx`/`t12xx`/`t13xx`/`t14xx` require their seeded sqlite + git namespace state.
- `test_accounts_routes.py` is the largest behavioral contract for account web flows and permissions.
- `t1300` and `t1400` intentionally duplicate many scenarios to compare ALPM vs legacy parser behavior.

## Shared Risks
- Legacy shell suites are broad but brittle to wording/output changes.
- Route suites with exact HTML/error assertions are sensitive to template text updates.
- Environment assumptions (`ssh-keygen`, sqlite tooling, DB privileges, specific Python executable paths) can cause infra-driven failures.

## Per-File Research Docs
- `Docs/researches/sources/arch-packaging/aurweb/test/Makefile_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/README.md_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/__init__.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/conftest.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/setup.sh_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/sharness.sh_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/t1100-git-auth.t_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/t1200-git-serve.t_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/t1300-git-update.t_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/t1400-git-update-legacy.t_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/test_accepted_term.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/test_account_type.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/test_accounts_routes.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/test_adduser.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/test_api_rate_limit.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/test_asgi.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/test_aurblup.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/test_auth.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/test_auth_routes.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/test_ban.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/test_cache.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/test_captcha.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/test_config.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/test_cookies.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/test_db.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/test_defaults.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/test_dependency_type.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/test_email.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/test_exceptions.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/test_filelock.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/test_filters.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/test/test_git_archives.py_research.md`
