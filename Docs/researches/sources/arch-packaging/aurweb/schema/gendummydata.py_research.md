# Research: `sources/arch-packaging/aurweb/schema/gendummydata.py`

## Purpose
`gendummydata.py` is a standalone data seeding generator for aurweb development/testing. It synthesizes SQL `INSERT`/`UPDATE` transactions (and optional pre-clean `DELETE`s) to populate core AUR entities such as users, package bases, packages, dependencies, relations, sources, comments, votes, and package maintainer proposals.

## Important symbols and configuration
- `parse_args()` defines CLI controls for dataset size and shape:
  - scale knobs: `--max-users`, `--max-packages`
  - graph density knobs: `--min/--max-pkg-depends`, `--min/--max-pkg-relations`, `--min/--max-pkg-sources`, `--min/--max-pkg-comments`
  - probability knobs: `--optdepends-description`, `--split-packages`, `--official-packages`, `--none-existing-depends`, `--package-voting`
  - proposal count knobs: `--open-proposals`, `--closed-proposals`
  - behavior flag: `--delete-data`
- Environment-variable defaults:
  - `MAX_USERS`, `MAX_PKGS`, `OPEN_PROPOSALS`, `CLOSE_PROPOSALS`, `FORTUNE_FILE`
- Static seed/config constants:
  - `SEED_FILE=/usr/share/dict/words`
  - `OFFICIAL_PACKAGES=[linux, coreutils, gcc, clang, rust, netcat, cargo]`
  - role ratios: `MAX_DEVS=0.1`, `MAX_PMS=0.2`
- Data helpers:
  - `normalize(...)` enforces ASCII-only identifiers for usernames/package names.
  - `genVersion()`, `genUID()`, `genFortune()` drive randomized record content.

## Dependencies
- Python stdlib: `argparse`, `hashlib`, `logging`, `os`, `random`, `time`, `datetime`, `typing.cast`.
- Third-party: `bcrypt` (used only to generate salt strings; password digest itself is MD5 over `salt+username`).
- Host files/packages:
  - `/usr/share/dict/words` (`words` package)
  - `/usr/share/fortune/cookie` (`fortune-mod`, overridable by `FORTUNE_FILE`)

## Integration role
- Produces a SQL file (single transaction: `BEGIN; ... COMMIT;`) intended for direct DB import in aurweb development pipelines.
- Exercises broad schema paths, including:
  - split package bases (`PKG_SPLIT_PROBABILITY`)
  - orphaned bases (`MaintainerUID=NULL` periodically)
  - optional dependency descriptions
  - dependencies on official packages and intentionally broken dependencies
  - open and closed package maintainer proposals (`VoteInfo` rows)
- Helps load-test UI/query paths by generating high-volume, noisy but structurally valid relations.

## Risks and caveats
- Security realism: generated `Passwd` values use `md5(salt+username)` and low-cost salts (`bcrypt` rounds=4), suitable only for dummy data.
- Non-determinism: no random seed control, so repeated runs are irreproducible.
- Potential runtime edge case: if dev/PM assignment unexpectedly underfills either pool, later random selection from `developers`/`packagemaintainers` could fail.
- SQL safety assumptions: string cleanup is basic (`replace("'", "")`), relying on curated word/fortune sources.
- Performance profile: large defaults (38k users / 32k packages) can produce very large SQL output and long generation/import times.

## Study notes
- Record generation order is deliberate: users first, then package/base rows, comments, votes with `NumVotes` backfill, dependency/relation/source rows, then proposal rows.
- `need_dupes` logic allows overlap between usernames and package names when word list entropy is insufficient.
- Vote totals are tracked in-memory (`track_votes`) then written as `UPDATE PackageBases SET NumVotes=...` for denormalized count consistency.
- Timestamp semantics vary by table:
  - packages/comments use `time.time()` snapshots
  - vote timestamps use UTC epoch via `datetime.now(UTC).timestamp()`
