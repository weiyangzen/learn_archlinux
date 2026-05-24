# Research: sources/base-system/shadow/tests/cktools/01/run1

Source group: `group-004828-1cd97bf075f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/01/run1`

**Purpose**
- Baseline integrity test for `pwck`/`grpck` using known-good fixture files (`data/passwd`, `data/group`, `data/shadow`, `data/gshadow`) copied into `/etc`.
- Verifies `pwck -r` reports no actionable issues and `grpck -r` is silent on valid inputs.

**Important symbols / configuration**
- `set -e`: fail fast on command errors.
- `save()` / `restore()`: backup and restore live `/etc/{passwd,group,shadow,gshadow}` into `tmp/`.
- `trap 'restore' 0`: always restore on exit.
- `msg=$(pwck -r | grep -v "^user .*: directory .* does not exist$")`: explicitly filters “home directory missing” warnings to stabilize expected output.
- `lines_*` variables are computed but not used later (likely leftover scaffolding).

**Dependencies**
- Core tools: `cp`, `wc`, `cut`, `grep`, `test`, `mkdir`, `rmdir`, shell builtins.
- Shadow suite tools under test: `pwck`, `grpck`.
- Test fixtures under `data/`.

**Integration role**
- Serves as a “known-good control” in `tests/cktools/01`, ensuring checker behavior is clean before negative cases.
- Protects host state by restoring `/etc` files after test completion.

**Risks / fragility**
- Direct writes to `/etc` require elevated privileges and strong test isolation.
- String-exact assertion (`"pwck: no changes"`) can break on localization/version output changes.
- `grep -v` may hide unexpected lines if pattern overlap occurs.
- Comment rationale mentions `useradd/userdel` but script does not test those (documentation drift).

**Study notes**
- Good example of fixture-driven system-file validation with teardown safety.
- If modernizing, prefer dedicated chroot/container and locale-pinned output checks.

---

### FILE: `sources/base-system/shadow/tests/cktools/01/run2`

**Purpose**
- Negative test: injects a passwd entry without matching shadow entry, then verifies `pwck` reports expected diagnostics while `grpck` remains clean.

**Important symbols / configuration**
- Same `set -e`, `save()`/`restore()`, and `trap` pattern as `run1`, plus cleanup of `tmp/out` and `tmp/err`.
- Fault injection:
  - `echo "test:x:10002:10002::/tmp:/bin/false" >> /etc/passwd`
- Capture and compare:
  - `pwck -r > tmp/out 2> tmp/err || true` (allows non-zero exit)
  - `diff -au data/run2.out tmp/out`
  - `diff -au data/run2.err tmp/err`
- `grpck -r` expected to return empty output.
- `lines_*` again computed but unused.
- Commented-out “fix” block indicates unfinished/disabled remediation test.

**Dependencies**
- Same base shell/coreutils set as `run1`, plus `diff`.
- `pwck`, `grpck`.
- Golden files: `data/run2.out`, `data/run2.err`.

**Integration role**
- Complements `run1` by validating checker error-path behavior and stderr/stdout split against fixed expectations.
- Ensures regression coverage for passwd/shadow consistency checks.

**Risks / fragility**
- Also mutates `/etc`; unsafe outside isolated test environments.
- Golden-output diffs are brittle across tool/version/locale message changes.
- `|| true` can mask unexpected execution failures unless diff catches them.
- Rationale comment again mismatched to actual test intent.

**Study notes**
- Useful pattern for deterministic CLI diagnostics testing: inject defect, capture both streams, diff to fixtures.
- Disabled “auto-fix” section suggests a potential gap in remediation-path coverage.

