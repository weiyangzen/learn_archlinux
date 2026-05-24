# Research: sources/base-system/shadow/tests/grouptools/gpasswd/60_gpasswd_add_long_user_to_group/gpasswd.test

Source group: `group-005973-d49128f4be09`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/60_gpasswd_add_long_user_to_group/config.txt`

**Purpose**
- Declares test fixture assumptions for a `gpasswd` scenario that adds a max-length (32-char) username to a group.

**Important symbols / configuration**
- Commented credential notes:
  - root password: `rootF00barbaz`
  - myuser password: `myuserF00barbaz`
- Explicit long username fixture:
  - `useruseruseruseruseruseruseruser` (annotated as 32 chars)

**Dependencies**
- Consumed indirectly by test harness/config swap logic (`change_config`/`restore_config`) in the paired shell test.
- Relies on surrounding test framework conventions for parsing/using this file.

**Integration role**
- Acts as human-readable fixture metadata and likely seed-input reference for account state used during the test run.

**Risks**
- Credentials are in plaintext comments (acceptable in isolated test fixtures, risky if reused elsewhere).
- If username length policy changes (>32 or different limits), fixture intent can become outdated.

**Study notes**
- This file is minimal and declarative; the actual setup mechanics live in common test scripts and fixture directories.


### `sources/base-system/shadow/tests/grouptools/gpasswd/60_gpasswd_add_long_user_to_group/gpasswd.test`

**Purpose**
- End-to-end regression test verifying `gpasswd -a` can add a 32-character user to group `bin` and that account databases remain as expected.

**Important symbols / configuration**
- `set -e`: fail fast on command errors.
- Sources shared harness scripts:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle calls:
  - `save_config`, `change_config`, `restore_config`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core action:
  - `gpasswd -a useruseruseruseruseruseruseruser bin`
- Verification steps via `../../../common/compare_file.pl`:
  - `config/etc/passwd` vs `/etc/passwd`
  - `data/group` vs `/etc/group`
  - `config/etc/shadow` vs `/etc/shadow`
  - `data/gshadow` vs `/etc/gshadow`
- Success path:
  - `log_status "$0" "SUCCESS"` then cleanup and trap disable.

**Dependencies**
- External command: `gpasswd`.
- Perl comparator utility: `compare_file.pl`.
- Test fixture files under `config/` and `data/`.
- Common shell framework (`config.sh`, `log.sh`) for environment mutation and logging.

**Integration role**
- Part of `shadow` grouptools tests; validates boundary behavior (username length) and checks full system file consistency after group modification.

**Risks**
- Test assumes username/group fixture state exists and matches expected files exactly.
- Uses real `/etc/*` paths; safe operation depends on harness isolation/chroot/container behavior.
- Strong file-equality checks may be brittle if unrelated metadata/order changes.

**Study notes**
- Good example of “act + full-state assert” style.
- Boundary under test is explicit: 32-char username handling in group membership updates.
- Trap-based restore pattern is critical to avoid persistent test-side system file mutation.

