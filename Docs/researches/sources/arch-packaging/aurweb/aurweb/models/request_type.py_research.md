# Research: sources/arch-packaging/aurweb/aurweb/models/request_type.py

- Purpose: Defines moderation request types and display helper.
- Important symbols/config: Type constants (`deletion`, `orphan`, `merge`) with IDs 1..3; `RequestType` model; method `name_display()` title-cases `Name`.
- Dependencies: `aurweb.schema`, `Base`.
- Integration role: Foreign-key target for `PackageRequest.ReqTypeID`.
- Risks: Title-casing may not match localization needs.
- Study notes: Another reference-data model with very small behavior surface.
