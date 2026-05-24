# Research: sources/base-system/shadow/tests/subids/34_usermod_remove_overlapping_range_all/usermod.test

Source group: `group-007110-faf7be29423a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/34_usermod_remove_overlapping_range_all/config.txt`

**Purpose**
- Documents the initial group/admin membership state for test user `foo`, including deliberately asymmetric entries between `/etc/group` and `/etc/gshadow`.

**Important symbols / configuration**
- `foo` appears in multiple roles:
- Member in `users` (only `/etc/group`).
- Member in `tty` (only `/etc/gshadow`).
- Member in `floppy`.
- Admin of `disk`.
- Admin+member of `fax`.
- Admin+member of `cdrom` (only `/etc/gshadow`).

**Dependencies**
- Consumed as fixture documentation for this test directory’s generated `config/etc/group` and `config/etc/gshadow` expectations.
- Relies on shadow test harness behavior that can preserve and compare separate group vs gshadow semantics.

**Integration role**
- Acts as human-readable scenario definition for edge-case account/group metadata while subid ranges are modified by `usermod`.

**Risks**
- Split-brain membership/admin data across `/etc/group` and `/etc/gshadow` can hide parser/merge bugs.
- If fixture interpretation changes, this text can drift from actual expected files.

**Study notes**
- The key intent is orthogonality: group metadata complexity is present while subuid/subgid overlap-removal logic is validated, ensuring non-subid account data remains stable.

---

## FILE: `sources/base-system/shadow/tests/subids/34_usermod_remove_overlapping_range_all/usermod.test`

**Purpose**
- End-to-end regression test that `usermod` can remove partially overlapping `subuid`/`subgid` ranges using:
- `usermod -W 99997-110002 -V 109999-210000 foo`

**Important symbols / configuration**
- `set -e`: fail fast on any command error.
- Harness imports: `../../common/config.sh`, `../../common/log.sh`.
- Lifecycle calls: `save_config`, `change_config`, `restore_config`.
- Failure trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0`.
- Success path validates six files with `../../common/compare_file.pl`:
- `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid`.

**Dependencies**
- Requires test harness shell libs and Perl comparator script.
- Depends on prepared fixture files under `config/etc/*` and `data/sub{uid,gid}`.
- Requires `usermod` supporting `-W` (subuid range removal) and `-V` (subgid range removal).

**Integration role**
- Verifies both the target behavior (subid range edits) and non-regression of core account/group/shadow files in one atomic scenario.
- Fits into shadow’s subids test matrix for overlap-boundary handling.

**Risks**
- `trap ... 0` plus manual `restore_config` and `trap '' 0` is correct but brittle if script flow changes.
- Boundary semantics are only indirectly checked via full-file comparison; debugging failures may require inspecting expected fixture generation.
- Environmental dependency on mutable `/etc/*` test sandbox can cause false failures if harness isolation breaks.

**Study notes**
- The title message says “partial ... overlap boundaries”; the chosen ranges intentionally cross existing range edges, so expected output likely includes split/truncated residual ranges in `subuid/subgid`.
- Strong invariant coverage: command success is not enough; exact file state is required across identity and subid databases.

