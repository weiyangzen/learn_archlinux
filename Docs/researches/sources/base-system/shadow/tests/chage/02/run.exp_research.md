# Research: sources/base-system/shadow/tests/chage/02/run.exp

Source group: `group-004552-a635ab47eb79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chage/02/run`

**Purpose**
- Orchestrates an integration-style negative test for `chage` interactive input handling.
- Backs up live account DB files, swaps in fixture data, runs Expect-driven interaction tests, then restores system files.

**Important symbols / configuration**
- `set -e`: aborts shell script on command failure.
- `save()` / `restore()`: copy `/etc/{passwd,group,shadow,gshadow}` and backup variants (`-`) to/from `tmp/`.
- `trap '...; restore' 0`: always restores; prints `FAIL` when exit status is non-zero.
- Fixture injection loop: `cp data/$i /etc`.
- Executes `./run.exp $(date "+%Y-%m-%d")` (argument is currently unused by `run.exp`).

**Dependencies**
- Shell tools: `cp`, `mkdir`, `rm`, `rmdir`, `date`.
- Writable `/etc` and permission to replace account database files (effectively root-level test context).
- Local fixture files under `data/` and companion script `run.exp`.

**Integration role**
- Acts as test harness glue between static test data and interactive Expect assertions.
- Ensures test isolation/cleanup around privileged system-file mutation.

**Risks**
- High-impact if interrupted outside trap guarantees (temporary corruption risk for `/etc/*` auth files).
- Assumes fixture completeness/consistency; partial fixture mismatch can break auth-related behavior.
- Uses real system paths, so unsafe outside dedicated test environment/container/VM.

**Study notes**
- This is not a unit test; it validates real `chage` CLI behavior against crafted account state.
- The cleanup strategy is central: understand trap semantics and failure paths first when modifying.

---

## `sources/base-system/shadow/tests/chage/02/run.exp`

**Purpose**
- Drives `chage myuser` interactively and verifies bogus numeric/text inputs trigger error handling.

**Important symbols / configuration**
- `set timeout 5`: short interaction timeout.
- `proc expect_error {}`: expects `"chage: error changing fields"` then immediate `eof`; otherwise prints `FAIL` and exits `1`.
- Multiple `spawn /usr/bin/chage myuser` sessions test invalid values at different prompts:
  - min age: `-2`, `foo`
  - max age (after valid min): `-2`, `foo`
- Regex prompt matching uses escaped patterns like `expect -re "Minimum Password Age .0\]: "`.

**Dependencies**
- `expect` interpreter.
- `/usr/bin/chage` binary and `myuser` test user from fixture state set by `run`.
- Prompt text format stability (English strings and bracketed defaults).

**Integration role**
- Provides assertion layer for `run` harness; returns `PASS`/`FAIL` and process status for overall test result.

**Risks**
- Brittle to localization or prompt wording changes (hardcoded English regexes).
- Comments indicate regex limitations and known untested cases (space-only input, multi-token input, range validation) are disabled.
- Tight timeout can cause false failures on slow environments.

**Study notes**
- Current coverage focuses on parse/validation failures, not full field range enforcement.
- Repeated fresh `spawn` calls isolate each invalid-input scenario and reduce state carryover between cases.

