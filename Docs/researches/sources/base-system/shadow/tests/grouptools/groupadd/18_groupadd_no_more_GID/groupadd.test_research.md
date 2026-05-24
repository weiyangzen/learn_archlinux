# Research: sources/base-system/shadow/tests/grouptools/groupadd/18_groupadd_no_more_GID/groupadd.test

Source group: `group-006078-06078ba569b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — fixture intent and account/group topology
**Purpose**
- Human-readable fixture notes for test `18_groupadd_no_more_GID`; documents preloaded users/groups and split membership/admin data across `/etc/group` vs `/etc/gshadow`.

**Important symbols / configuration**
- Credentials are documented in comments (`root`, `myuser`) for test environment use.
- `foo` user is intentionally distributed across group metadata in asymmetric ways:
  - membership only in `/etc/group` (`users`)
  - membership/admin only in `/etc/gshadow` (`tty`, `cdrom`)
  - normal member/admin combos (`floppy`, `disk`, `fax`)

**Dependencies**
- Consumed indirectly by fixture-prep logic (not shown here), likely to build `config/etc/*` baseline files used by test assertions.

**Integration role**
- Defines expected identity database complexity so `groupadd` failure paths can be validated without mutating unrelated account/group state.

**Risks**
- Divergence between these notes and actual `config/etc/{group,gshadow,passwd,shadow}` fixtures can mislead debugging.
- Credential comments are sensitive even in test trees if reused outside isolated environments.

**Study notes**
- Cross-file consistency (`/etc/group` vs `/etc/gshadow`) is a key theme in this test area; keep this topology in mind when reading failure diffs.

---

## `groupadd.test` — verifies `groupadd` failure when no GID is available
**Purpose**
- Shell regression test ensuring `groupadd foo` fails when configured GID range is exhausted (`GID_MIN=1000`, `GID_MAX=1001` per log message).

**Important symbols / configuration**
- `set -e`: fail-fast behavior.
- Sources shared helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle functions/macros used: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
- Exit trap: on any premature exit, mark failure and restore config.
- Expected return code: `4` (`test "$status" = "4"`).
- Error output contract: `diff -au data/groupadd.err tmp/groupadd.err`.
- State invariants after failure: compares `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against fixture copies with `compare_file.pl`.

**Dependencies**
- Runtime tools: `groupadd`, `diff`, `cat`, `test`, shell.
- Test harness assets:
  - `data/groupadd.err` expected stderr text.
  - `config/etc/*` golden identity files.
  - `../../../common/compare_file.pl`.

**Integration role**
- Negative-path test in shadow’s `grouptools/groupadd` suite; confirms both:
  1. correct error signaling/message when no GID remains,
  2. transactional safety (no unintended account database changes).

**Risks**
- Message diff is brittle to localization/version wording changes in `groupadd`.
- Assumes specific numeric exit code semantics (`4`) remain stable.
- Relies on `change_config` to enforce narrow GID range; if helper changes, this test may give false results.

**Study notes**
- This is a strong invariant-style test: it validates failure code, stderr, and full file immutability.
- To understand setup details (how GID range is injected), next file to inspect is `../../../common/config.sh`.

