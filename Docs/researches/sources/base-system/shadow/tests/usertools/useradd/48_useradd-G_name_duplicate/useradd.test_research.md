# Research: sources/base-system/shadow/tests/usertools/useradd/48_useradd-G_name_duplicate/useradd.test

Source group: `group-007885-7adba9c3db53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/48_useradd-G_name_duplicate/config.txt`

**Purpose**
- Defines the initial account/group fixture state for this `useradd` test scenario, especially mixed membership/admin entries across `/etc/group` and `/etc/gshadow`.
- Sets up edge conditions where user `foo` appears in different backing files and role combinations before the test action.

**Important symbols / configuration**
- Commented credential notes:
  - `root` password hint: `rootF00barbaz`
  - `myuser` password hint: `myuserF00barbaz`
- Fixture declarations for `foo`:
  - member in `users` (only in `/etc/group`)
  - member in `tty` (only in `/etc/gshadow`)
  - member in `floppy`
  - admin of `disk`
  - admin+member of `fax`
  - admin+member of `cdrom` (only in `/etc/gshadow`)

**Dependencies**
- Consumed by harness helpers sourced in the test (`change_config`/`save_config`/`restore_config`) from shared test infrastructure.
- Assumes test environment can materialize these fixture directives into system account files.

**Integration role**
- Acts as input state for validating `useradd -G ...` behavior when group identifiers may overlap by name/id and when preexisting membership/admin entries are distributed across group databases.

**Risks**
- Fixture semantics rely on parser behavior in shared harness scripts; misinterpretation could invalidate assertions.
- “Only in `/etc/group`” vs “only in `/etc/gshadow`” creates intentionally inconsistent state; useful for robustness, but brittle if backend normalization changes.

**Study notes**
- Track how fixture lines map to concrete edits in `/etc/group` and `/etc/gshadow`.
- Confirm whether admin fields in gshadow are expected to be preserved or merged during `useradd` updates.

---

### FILE: `sources/base-system/shadow/tests/usertools/useradd/48_useradd-G_name_duplicate/useradd.test`

**Purpose**
- Verifies that `useradd` adds a user to requested supplementary groups without duplicate insertion (“once”), even when duplicate group tokens are provided.

**Important symbols / configuration**
- `set -e`: hard-fail on first command error.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle functions:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Critical command under test:
  - `useradd -G bin,adm,12,cdrom,adm foo`
  - Includes duplicate `adm` and mixed identifiers (names + numeric `12`).
- File assertions via:
  - `../../../common/compare_file.pl data/{passwd,group,shadow,gshadow} /etc/{passwd,group,shadow,gshadow}`

**Dependencies**
- Shadow test harness shell libs and Perl comparator.
- Expected output fixtures in local `data/` directory.
- System utilities/files: `useradd`, `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Integration role**
- End-to-end regression test in Shadow’s `usertools/useradd` suite for group-list deduplication and consistent account DB updates.
- Uses trap-based cleanup to keep test host state recoverable.

**Risks**
- Writes real `/etc/*` in test context; isolation/containerization is critical.
- Test correctness depends on exact fixture snapshots; unrelated default config drift can cause false failures.
- Numeric group token `12` can be ambiguous (GID vs name-like string) across environments if group mapping differs.

**Study notes**
- Compare expected `data/group`/`data/gshadow` to confirm deduplication rule and ordering behavior.
- Inspect whether `adm` appears exactly once after resolution from duplicate input.
- Check trap flow: failure path logs `FAILURE` and restores config; success path clears trap after explicit restore.

