# Research: sources/arch-packaging/aurweb/aurweb/models/package_comment.py

- Purpose: Represents comments on package bases, including edit/delete attribution.
- Important symbols/config: `PackageComment` on `schema.PackageComments`; relationships `PackageBase`, `User`, `Editor`, `Deleter`; constructor requires package base, author, and `Comments`; defaults `RenderedComment` to empty string; `maintainers()` returns maintainer + co-maintainers.
- Dependencies: `IntegrityError`, SQLAlchemy relationship APIs, `aurweb.schema`, `Base`, `PackageBase`, `User`.
- Integration role: Core discussion/audit object for package pages and moderation tooling.
- Risks: `maintainers()` triggers relationship traversal that may produce N+1 query behavior in loops.
- Study notes: Model encodes moderation lineage (editor/deleter IDs), useful for admin traces.
