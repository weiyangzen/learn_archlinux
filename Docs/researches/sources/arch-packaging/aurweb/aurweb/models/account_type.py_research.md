# Research: sources/arch-packaging/aurweb/aurweb/models/account_type.py

- Purpose: Declares account type constants/ID mappings and the `AccountType` ORM model.
- Important symbols/config: Role strings (`USER`, `DEVELOPER`, etc.), numeric IDs, `ACCOUNT_TYPE_ID`, reverse map `ACCOUNT_TYPE_NAME`, model `AccountType` on `schema.AccountTypes`.
- Dependencies: `aurweb.schema`, `Base`.
- Integration role: Canonical source for privilege tiers consumed by `User` authorization helpers and account-management logic.
- Risks: Hard-coded IDs must stay aligned with seeded DB records; drift can cause privilege misclassification.
- Study notes: `__init__` expects `AccountType` kwarg directly; `__str__/__repr__` aid debugging/logging.
