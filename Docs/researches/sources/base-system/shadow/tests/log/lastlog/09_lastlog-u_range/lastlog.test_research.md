# Research: sources/base-system/shadow/tests/log/lastlog/09_lastlog-u_range/lastlog.test

Source group: `group-006544-d836315a633c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` (`sources/base-system/shadow/tests/log/lastlog/09_lastlog-u_range/config.txt`)

**Purpose**
- Declares the test precondition: user `foo` must exist with UID `1000`.

**Important symbols / configuration**
- `user foo exists, UID 1000`: this is effectively fixture metadata consumed by the shadow test harness/setup logic.

**Dependencies**
- Depends on account provisioning in the test environment (likely via shared test setup tooling), not on logic inside this file itself.

**Integration role**
- Anchors expected `lastlog -u 38-1001` output to include UID-space behavior around `1000`, enabling deterministic verification against golden data.

**Risks**
- If `foo` is missing or has a different UID, output ordering/content can diverge and cause false failures.
- Implicit dependency is easy to overlook because this file is minimal and not executable.

**Study notes**
- Treat this as declarative fixture input, not documentation.
- Cross-check with expected output file (`data/lastlog.list`) when investigating failures.

---

## `lastlog.test` (`sources/base-system/shadow/tests/log/lastlog/09_lastlog-u_range/lastlog.test`)

**Purpose**
- Validates `lastlog -u 38-1001` reporting behavior against an empty `/var/log/lastlog`, then compares produced username column to expected list.

**Important symbols / configuration**
- `set -e`: fail-fast on command errors.
- Sourced helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Harness calls:
  - `log_start`, `log_status`
  - `save_config`, `change_config`, `restore_config`
- Trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` for cleanup/status on exit.
- Core command under test:
  - `lastlog -u 38-1001 > tmp/lastlog.out`
- Assertion path:
  - `cut -d" " -f1` to extract first space-delimited field into `tmp/lastlog.list`
  - `diff -au data/lastlog.list tmp/lastlog.list`

**Dependencies**
- Runtime tools: `lastlog`, `cut`, `diff`, shell utilities.
- Writable `/var/log/lastlog` and `tmp/` directory.
- Expected oracle file: `data/lastlog.list`.
- Test harness behavior from shared `common/*.sh`.

**Integration role**
- Part of shadow’s logging test suite, specifically checking `-u` range filtering semantics and output shape when lastlog database is empty/reinitialized.

**Risks**
- Test intentionally truncates `/var/log/lastlog` and explicitly says it “will not be restored”; this is intrusive and environment-sensitive.
- `cut -d" " -f1` assumes stable spacing; variable-width formatting can make parsing brittle.
- Redirection spacing (`38-1001>`) is valid shell but easy to misread/maintain incorrectly.
- Relies on specific account fixtures (e.g., UID 1000 user) and expected file alignment.

**Study notes**
- Failure triage order: fixture validity (`config.txt`) -> helper scripts side effects -> raw `tmp/lastlog.out` format -> diff mismatch.
- If porting, isolate `/var/log/lastlog` impact (container/chroot) to avoid host contamination.


