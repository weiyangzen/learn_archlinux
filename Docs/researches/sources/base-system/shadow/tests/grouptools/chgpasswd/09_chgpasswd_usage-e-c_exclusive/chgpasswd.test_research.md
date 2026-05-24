# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/09_chgpasswd_usage-e-c_exclusive/chgpasswd.test

Source group: `group-005679-91c579e412fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/09_chgpasswd_usage-e-c_exclusive/chgpasswd.test`

**Purpose**
Validates `chgpasswd` rejects mutually exclusive options `-e` (input already encrypted) and `-c` (choose crypt method), and confirms the command does not alter account databases on failure.

**Important symbols / configuration**
- `set -e`: abort on unhandled command failure.
- `log_start`, `log_status`: test lifecycle logging from `../../../common/log.sh`.
- `save_config`, `change_config`, `restore_config`: fixture/environment control from `../../../common/config.sh`.
- `trap '... restore_config' 0`: fail-safe cleanup on script exit.
- Core test action: `echo 'nobody:test' | chgpasswd -c SHA512 -e 2>tmp/usage.out`
- Expected failure contract:
  - Exit status must be `2`.
  - Stderr must exactly match `data/usage.out` via `diff -au`.
- Post-checks: `compare_file.pl` verifies `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` are unchanged.

**Dependencies**
- Shell runtime (`/bin/sh`), `chgpasswd`, `diff`, `cat`.
- Common harness scripts and Perl comparator.
- Fixture files: `data/usage.out`, `config/etc/*`.
- Writable `tmp/` directory.

**Integration role**
Negative CLI-behavior regression test inside Shadow’s `grouptools/chgpasswd` suite. It guards both:
- argument validation behavior (specific error + status), and
- safety behavior (no partial system-file mutation on invalid invocation).

**Risks / fragility**
- Exact stderr diff is brittle across wording changes, localization, or upstream message formatting tweaks.
- Hardcoded expected status `2` can break if return-code policy changes.
- Direct comparison against live `/etc/*` requires controlled harness isolation; unsafe if run outside test environment.
- Cleanup relies on harness correctness; trap is cleared only at successful end.

**Study notes**
Check `data/usage.out` to understand the exact user-facing error contract this test enforces.  
Review `../../../common/config.sh` to confirm how `/etc/*` redirection/isolation is implemented.

---

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/09_chgpasswd_usage-e-c_exclusive/config.txt`

**Purpose**
Human-readable fixture notes describing intended test account/group relationships for this scenario.

**Important symbols / configuration**
- Notes mention:
  - no testsuite password entries,
  - sample root/myuser password comments,
  - `foo` group/admin memberships,
  - deliberate split-presence cases (“only in `/etc/group`” vs “only in `/etc/gshadow`”).

**Dependencies**
- No direct executable logic in this file.
- Indirectly tied to whatever fixture-generation/parsing conventions the broader test harness uses.

**Integration role**
Acts as documentation for expected identity/group topology in the associated fixture set, helping maintainers reason about group/shadow consistency edge cases while interpreting test outcomes.

**Risks / fragility**
- Can drift from real fixture state if not maintained with `config/etc/*`.
- Ambiguity: file appears descriptive; without parser evidence here, it may not be authoritative for runtime behavior.

**Study notes**
Correlate these notes with actual `config/etc/group` and `config/etc/gshadow` fixture files to verify documented “only in” relationships are still true.

