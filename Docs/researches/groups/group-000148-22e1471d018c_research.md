# Group Research: group-000148-22e1471d018c

## Scope Summary
This group covers `aurweb/testing` helper modules that provide deterministic scaffolding for tests across database cleanup, fake ALPM repo creation, email artifact parsing, inter-process file locking, git repository bootstrapping, HTML assertion helpers, metrics reset, fake FastAPI-like requests, and fake SMTP transports.

## Cross-File Integration Notes
- `git.py` depends on `filelock.py` to make repository initialization one-time and race-resistant.
- `alpm.py`, `git.py`, `email.py`, and `requests.py` rely on application-level aurweb config/templates/utilities, making them close to production behavior while still lightweight.
- `prometheus.py`, `html.py`, and `smtp.py` are minimal focused helpers that primarily enforce test isolation and assertion ergonomics.
- Key recurring risk pattern: mutable defaults/shared state in test helpers (`alpm.add` provides list; `requests.Request` constructor defaults), which can introduce cross-test leakage.

## Per-File Research Docs
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/testing/__init__.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/testing/alpm.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/testing/email.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/testing/filelock.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/testing/git.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/testing/html.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/testing/prometheus.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/testing/requests.py_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/aurweb/testing/smtp.py_research.md`
