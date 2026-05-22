# Group Research Trace: group-000204-188833cab57a

## Scope summary
This group covers 32 files under `sources/arch-packaging/aurweb/upgrading/`, spanning legacy manual SQL migrations, configuration/deployment transition notes, and one operational `post-checkout` hook. The sequence documents aurweb evolution from early table tweaks through major schema pivots (3.0.0, 4.0.0) and finally migration-framework adoption in 5.x.x (Alembic).

## Cross-file themes
- Progressive normalization: packages -> package bases; dedicated dependency/relation/group/license tables.
- Security and auditing growth: salts/reset keys, login/IP/SSH telemetry, bans, API rate limits, terms acceptance.
- Operations complexity: frequent manual FK/index naming checks, config proto merges, web-server rewrites, and Git/SSH infra alignment.
- Technical debt cleanup: IPv4 integer IP fields and fixed-width `CHAR` columns gradually replaced by larger `VARCHAR`/`TEXT` models.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/1.2.10.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/1.3.0.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/1.5.2.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/1.5.3.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/1.7.0.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/1.8.0.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/1.8.1.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/1.8.2.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/1.9.0.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/1.9.1.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/2.0.0.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/2.1.0.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/2.2.0.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/2.3.0.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/3.0.0.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/3.1.0.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/3.2.0.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/3.4.0.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/3.5.0.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/4.0.0.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/4.1.0.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/4.2.0.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/4.2.1.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/4.3.0.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/4.4.0.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/4.4.1.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/4.5.0.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/4.6.0.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/4.7.0.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/5.x.x.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/longerpkgname.txt_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/upgrading/post-checkout_research.md`
