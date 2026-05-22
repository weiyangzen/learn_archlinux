# Research: sources/arch-packaging/aurweb/aurweb/models/term.py

- Purpose: Represents legal/policy terms metadata.
- Important symbols/config: `Term` model on `schema.Terms`; constructor requires non-empty `Description` and `URL`.
- Dependencies: `IntegrityError`, `aurweb.schema`, `Base`.
- Integration role: Referenced by `AcceptedTerm` to record user acceptance.
- Risks: URL format is not validated at model layer.
- Study notes: Acts as content source for terms acceptance workflows.
