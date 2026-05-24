# Research: sources/base-system/shadow/tests/usertools/useradd/29_useradd_usage-U_with-N/data/usage.out

Source group: `group-007812-eb687468aab4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/shadow/tests/usertools/useradd/29_useradd_usage-U_with-N/data/usage.out](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/29_useradd_usage-U_with-N/data/usage.out)

**Purpose**
- Golden-output fixture for a `useradd` CLI behavior test: when `-U` (`--user-group`) and `-N` (`--no-user-group`) are passed together, `useradd` reports a conflict and prints usage/help text.

**Important symbols/configuration captured**
- Explicit conflict diagnostic: `useradd: options -U and -N conflict`.
- Canonical usage forms:
  - `useradd [options] LOGIN`
  - `useradd -D`
  - `useradd -D [options]`
- Option surface snapshot for this build, including account defaults, group handling, UID/GID, home creation, chroot, and SELinux mapping (`-Z`).

**Dependencies**
- Depends on `useradd` help/error text format from the shadow `useradd` implementation.
- Implicitly depends on stable locale/output language (this fixture is English).
- Likely consumed by a test harness doing exact or near-exact output comparison.

**Integration role**
- Acts as expected output data in test case `29_useradd_usage-U_with-N`, validating argument conflict handling and ensuring usage text is emitted alongside the error.

**Risks**
- High brittleness to upstream text changes (wording, spacing, line wrapping, option order, added/removed options).
- Locale/environment drift can break comparisons.
- If SELinux or feature flags alter compiled options, fixture may desync from runtime output.

**Study notes**
- Cross-check the paired test driver/assertion logic to confirm whether comparison is strict byte-for-byte or normalized.
- Verify test setup enforces deterministic locale (typically `C`/`POSIX`) to avoid translation-induced failures.
- If maintaining long-term, consider pattern-based checks for key lines (conflict + usage header) rather than full help block when appropriate.

