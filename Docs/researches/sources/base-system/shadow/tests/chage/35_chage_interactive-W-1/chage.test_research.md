# Research: sources/base-system/shadow/tests/chage/35_chage_interactive-W-1/chage.test

Source group: `group-004644-452f625a50bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chage/35_chage_interactive-W-1/chage.test`

**Purpose**
- Shell test harness for a `chage` interactive scenario where `myuser1` initially lacks a shadow entry; verifies `chage` creates/updates `/etc/shadow` correctly.

**Important symbols / configuration**
- `set -e`: fail fast on command errors.
- `save_config` / `change_config` / `restore_config` from shared test helpers control fixture setup/teardown.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: default-on-exit failure path, cleared only on success.
- `./run.exp`: drives the interactive `chage` prompts.
- `compare_file.pl` checks expected vs actual system files:
  - `config/etc/passwd` vs `/etc/passwd`
  - `config/etc/group` vs `/etc/group`
  - `data/shadow` vs `/etc/shadow`
  - `config/etc/gshadow` vs `/etc/gshadow`

**Dependencies**
- Shared scripts: `../../common/config.sh`, `../../common/log.sh`.
- Perl comparator: `../../common/compare_file.pl`.
- Expect script `run.exp`.
- System binaries/files: `/usr/bin/chage`, `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Integration role**
- End-to-end functional regression test in the `shadow` test suite for interactive `chage -W -1`-style behavior and shadow-file side effects.

**Risks**
- Brittle against prompt text changes/localization in `chage`.
- Direct file comparisons assume deterministic ordering/content formatting.
- Relies on fixture isolation; accidental host `/etc/*` mutation would be high impact if test sandboxing fails.

**Study notes**
- Success criteria are state-based (file diffs), not just command exit code.
- Trap pattern is intentional: “failure unless explicitly marked success.”

---

### `sources/base-system/shadow/tests/chage/35_chage_interactive-W-1/config.txt`

**Purpose**
- Minimal account/group fixture declaration for this test case.

**Important symbols / configuration**
- `group foo, GID 1000`: defines expected group baseline.

**Dependencies**
- Consumed by common test config tooling (likely `change_config` path).

**Integration role**
- Supplies deterministic group state so passwd/group/gshadow comparisons stay stable.

**Risks**
- Sparse fixture means hidden assumptions may live in shared defaults; test behavior can shift if common fixture logic changes.

**Study notes**
- This file alone does not define `myuser1`; user setup likely comes from broader test scaffolding.

---

### `sources/base-system/shadow/tests/chage/35_chage_interactive-W-1/run.exp`

**Purpose**
- Automates interactive `chage myuser1` dialogue via Expect and sets warning days to `-1`.

**Important symbols / configuration**
- `set timeout 5`: short interaction timeout.
- `spawn /usr/bin/chage myuser1`.
- Sequential `expect -re` + `send` for each prompt:
  - accepts defaults for most fields (`send "\r"`),
  - explicitly sends `-1` at “Password Expiration Warning”.
- Final `expect { eof { } default { ... exit 1 } }` ensures process exits cleanly.

**Dependencies**
- Expect runtime (`/usr/bin/expect`).
- Exact prompt strings from `chage`.

**Integration role**
- Core interaction driver invoked by `chage.test`; without it, shell harness cannot test interactive path.

**Risks**
- Regexes are tightly coupled to English prompt formatting and default values (e.g., `2005-07-27`, `99999`, `-1`).
- Comment notes regex escaping limitations; current patterns may be fragile across Expect/regex variants.
- Timeout of 5s may cause flakes on slow CI.

**Study notes**
- This script validates both prompt flow and that `-W -1` can be set interactively, then relies on outer test for file-state verification.

