# Group Research Trace: group-000140-ad7344868a8b

## Scope
Manifest files processed (in order):
1. `sources/arch-packaging/aurweb/aurweb/auth/__init__.py`
2. `sources/arch-packaging/aurweb/aurweb/auth/creds.py`

## Group Summary
This group covers aurweb authorization foundations:
- `__init__.py` implements request-time authentication/session resolution and route-level access decorators.
- `creds.py` defines action credential IDs and account-type allow-lists used for fine-grained authorization decisions.

Together they establish both coarse access control (guest vs authenticated vs account-type-gated routes) and granular permission checks tied to specific operations.

## Per-File Research Docs Written
1. `Docs/researches/sources/arch-packaging/aurweb/aurweb/auth/__init__.py_research.md`
2. `Docs/researches/sources/arch-packaging/aurweb/aurweb/auth/creds.py_research.md`
