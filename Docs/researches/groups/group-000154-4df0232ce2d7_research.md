# Group Research: group-000154-4df0232ce2d7

## Scope Summary
This group covers four AUR documentation files under `sources/arch-packaging/aurweb/doc/repos/` that define repository export contracts for metadata, package base names, package names, and users. The set is contract-focused (schema/layout and consumer expectations), not executable code.

## Cross-File Insights
- `metadata-repo.md` is the semantic core: it explains field partitioning between package base and package name records and requires client-side popularity decay computation.
- `pkgbases-repo.md`, `pkgnames-repo.md`, and `users-repo.md` are intentionally minimal index repositories (string arrays) designed for low-cost enumeration and downstream joining.
- A consistent integration pattern emerges: use the small index repos for traversal/validation and `metadata-repo` for detailed attributes.

## Risks Across Group
- Misinterpreting index repos as complete datasets can cause under-specified pipelines.
- Popularity handling is the highest correctness risk due to required time decay math and timestamp interpretation.
- Optional-field handling in metadata consumers remains necessary for robust parsers.

## Per-File Research Docs
- `Docs/researches/sources/arch-packaging/aurweb/doc/repos/metadata-repo.md_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/doc/repos/pkgbases-repo.md_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/doc/repos/pkgnames-repo.md_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/doc/repos/users-repo.md_research.md`
