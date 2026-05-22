# Research: Docs/project-research.md

## Purpose
- High-level project research report (Chinese-language) describing repository intent, current maturity, workflow model, and next-phase roadmap.
- Frames `learn_archlinux` as a source-index workspace rather than an application codebase.

## Important Symbols And Config
- Timestamp: `2026-05-22 12:47:39 CST (+0800)`.
- Core architecture statements:
  - Main repo stores docs/scripts.
  - Upstream sources are attached under `sources/` as git submodules.
  - Strategy is broad coverage + shallow clone + incremental deepening.
- Quoted baseline facts:
  - `162` submodules.
  - Inventory totals aligned with `Docs/local-source-inventory.md`.
- Explicit operational model:
  - daily shallow update: `git submodule update --init --depth 1 --jobs N`,
  - topic-driven deepen/fetch per repository,
  - periodic inventory refresh and backlog-first intake process.

## Dependencies
- Depends on and cross-validates:
  - `README.md`,
  - `Docs/local-source-inventory.md`,
  - `Docs/source-gap-backlog.md`,
  - `scripts/source_inventory.py`,
  - `scripts/clone-case-sensitive-sources.sh`,
  - `.gitmodules` and `git submodule status`.

## Integration Role
- Serves as executive synthesis tying structure, policy, metrics, and action priorities together.
- Translates raw inventory and backlog data into phased execution priorities (`P0/P1/P2` style narrative).
- Provides reproducibility trace via command-level verification log section.

## Risks
- Time-sensitive metrics/size statements can age quickly without refresh.
- Mixed language documentation surface (Chinese + English docs) may raise maintenance friction unless audience is clear.
- References `linux-firmware` among case-sensitive external clone needs, while neighboring docs emphasize firmware as integration-only for source counts; this is manageable but requires explicit interpretation consistency.

## Study Notes
- This file is the strategic narrative anchor, while other docs are operational ledgers.
- Validation section is useful for auditability because it lists exact local commands used and explicitly states no network usage.
- Recommended use: keep as periodic milestone report, not a constantly edited live metric sheet.
