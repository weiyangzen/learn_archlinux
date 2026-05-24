# Research: sources/base-system/shadow/tests/usertools/useradd/47_useradd-G_UID_name_duplicate/useradd.test

Source group: `group-007881-6f826faa9856`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — Test Fixture Account/Group Topology

**Purpose**
- Declares the pre-test identity/group state used by this `useradd` scenario.
- Documents where `foo` appears across `/etc/group` vs `/etc/gshadow`, including intentionally inconsistent placements.

**Important symbols / configuration**
- Credential comments:
  - `root` password marker and `myuser` password marker (testsuite note: “no testsuite password”).
- Group-membership matrix for `foo`:
  - Member only in `/etc/group`: `users`
  - Member only in `/etc/gshadow`: `tty`
  - Member in standard group entries: `floppy`
  - Admin-only: `disk`
  - Admin + member: `fax`
  - Admin + member only in `/etc/gshadow`: `cdrom`

**Dependencies**
- Consumed indirectly by the test harness setup (`change_config`/fixture staging from common scripts).
- Relies on shadow-utils semantics for synchronized handling of `group` and `gshadow` admin/member fields.

**Integration role**
- Provides the baseline edge-case state for `47_useradd-G_UID_name_duplicate`, so `useradd -G ... foo` can be validated against duplication and merge behavior.
- Enables verification that adding supplementary groups does not create repeated or malformed entries when user/group-name ambiguities exist.

**Risks**
- Fixture is intentionally asymmetric between `/etc/group` and `/etc/gshadow`; if setup tooling normalizes these files, expected behavior may drift.
- Password comments can be mistaken for active runtime credentials rather than documentation hints.

**Study notes**
- Pay attention to split semantics: **member list** vs **admin list**, and file-specific representation differences.
- This fixture appears designed to stress idempotency and deduplication across mixed numeric and named group references.

---

## `useradd.test` — Functional Test for Supplementary Group Assignment Dedup

**Purpose**
- Verifies `useradd` adds a new user to requested supplementary groups exactly once, even with mixed group identifiers.

**Important symbols / configuration**
- `set -e`: abort on first failing command.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle calls:
  - `save_config`, `change_config`, `restore_config`
  - `trap '...restore_config' 0` for cleanup on failure path.
- Core operation:
  - `useradd -G bin,adm,12,cdrom,man foo`
  - Mixes named groups (`bin`, `adm`, `cdrom`, `man`) and numeric group id (`12`).
- Assertions via:
  - `compare_file.pl` against expected `data/{passwd,group,shadow,gshadow}`.

**Dependencies**
- External binaries/scripts: `useradd`, Perl compare script, shell runtime.
- Test data snapshots in local `data/` directory.
- Common framework behavior for config mutation and logging.

**Integration role**
- Acts as a regression test in shadow’s usertools suite for group-list handling in `useradd`.
- Confirms final system account DB outputs (`passwd/group/shadow/gshadow`) match golden files after a controlled config mutation.

**Risks**
- Numeric GID (`12`) is environment-sensitive unless fixture fully controls group database mapping.
- Test correctness depends on deterministic ordering/formatting in generated files; implementation changes in canonicalization may fail golden compares without functional regression.
- Trap is reset only at success path end; early non-fatal script edits could impact cleanup guarantees.

**Study notes**
- This case is useful for understanding how shadow tests encode expected full-file states, not just targeted fields.
- Review paired expected files to infer exact dedup policy for duplicate/overlapping group references.

