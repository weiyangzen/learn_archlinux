# Research: sources/base-system/shadow/tests/libsubid/03_add_remove/config/etc/subgid

Source group: `group-006305-195ba63e79bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/libsubid/03_add_remove/config/etc/passwd`

- **Purpose**: Fixture `passwd` database for the `libsubid` test case `03_add_remove`; defines known local accounts for name/UID lookups during subid add/remove behavior tests.
- **Important symbols/configuration**:
  - `root` with UID/GID `0`, shell `/bin/bash`.
  - `foo` with UID/GID `1000`, home `/home/foo`, shell `/bin/false` (likely non-login test user).
  - Standard system/service users (`daemon`, `www-data`, `nobody`, etc.) to simulate realistic account table.
- **Dependencies**:
  - Consumed by libc/NSS-style account resolution and shadow/libsubid code paths that map account names to numeric IDs.
  - Cross-file dependency with `subuid`/`subgid` entries that reference `foo` and `root`.
- **Integration role**:
  - Provides identity ground truth so subid operations can validate adding/removing ranges for existing users.
  - Ensures deterministic behavior independent of host `/etc/passwd`.
- **Risks**:
  - If parser/test expects specific formatting semantics, unusual entries (e.g., empty GECOS fields) could affect edge-case behavior.
  - Mismatch with subid fixtures (missing user, renamed user) would invalidate test intent.
- **Study notes**:
  - Key observation: test targets at least two principals (`foo`, `root`) with differing subid state.
  - `foo` exists here and in both subid files; `root` exists here and in `subgid` only.

## `sources/base-system/shadow/tests/libsubid/03_add_remove/config/etc/subgid`

- **Purpose**: Fixture subordinate GID allocation table for add/remove test coverage.
- **Important symbols/configuration**:
  - `foo:200000:10000` → `foo` has a 10,000-length subgid range starting at `200000`.
  - `root:500000:1000` → `root` has a smaller range (1,000) starting at `500000`.
- **Dependencies**:
  - Parsed by libsubid/subid tooling that manages subordinate group ID ranges.
  - Depends on user names present in `passwd` (`foo`, `root`).
- **Integration role**:
  - Supplies initial state to verify group-range mutation logic (add/remove/update scenarios).
  - Complements `subuid` to test parity/divergence between uid and gid subordinate mappings.
- **Risks**:
  - Overlap checks are not exercised here (ranges are distinct); overlap-specific bugs may remain untested.
  - Name-based ownership means NSS/name resolution behavior could influence outcomes if fixture isolation breaks.
- **Study notes**:
  - Presence of both `foo` and `root` suggests test likely exercises multi-user mutations and privilege-related handling.

## `sources/base-system/shadow/tests/libsubid/03_add_remove/config/etc/subuid`

- **Purpose**: Fixture subordinate UID allocation table for the same add/remove scenario.
- **Important symbols/configuration**:
  - Single entry: `foo:300000:10000`.
  - No `root` subuid entry in this initial state.
- **Dependencies**:
  - Parsed by libsubid/subuid management path.
  - Relies on `foo` account in fixture `passwd`.
- **Integration role**:
  - Establishes asymmetric baseline vs `subgid` (where `root` exists), useful for testing add/remove when an entry is absent/present across files.
- **Risks**:
  - Limited coverage of multi-entry ordering/overlap conditions in `subuid`.
  - If tests assume `root` always has subuid, this fixture intentionally violates that assumption.
- **Study notes**:
  - Asymmetry (`subgid` has `root`, `subuid` does not) is likely deliberate and important for negative-path assertions.

