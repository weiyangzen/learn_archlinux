# Research: sources/base-system/shadow/tests/usertools/useradd/67_useradd_locked_gshadow/data/useradd.err

Source group: `group-007964-8205c5b67329`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/67_useradd_locked_gshadow/data/useradd.err`

- **Purpose**
  - Golden/stub stderr output for a `useradd` test case where `/etc/gshadow` locking fails due to a stale lock file (`/etc/gshadow.lock` with no PID).
  - Used to assert exact failure messaging and behavior in test `67_useradd_locked_gshadow`.

- **Important symbols / configuration**
  - Hard-coded paths/messages:
    - `existing lock file /etc/gshadow.lock without a PID`
    - `cannot lock /etc/gshadow; try again later.`
  - Implies test setup creates a lock-file state interpreted as invalid/stale.

- **Dependencies**
  - Depends on `useradd` stderr text format from shadow’s `usertools`.
  - Coupled to lock-handling logic around `/etc/gshadow` and `/etc/gshadow.lock`.
  - Depends on test harness doing exact or near-exact output comparison.

- **Integration role**
  - Acts as expected-output fixture in regression testing for account database locking semantics.
  - Ensures `useradd` fails safely instead of proceeding when lock integrity is questionable.

- **Risks**
  - **Brittle string matching**: any wording/punctuation/path change in upstream `useradd` can fail tests without behavioral regression.
  - **Environment sensitivity**: path assumptions (`/etc/...`) may not generalize if tests run in remapped roots/chroots unless harness normalizes.
  - **Localization risk**: translated error output would break fixture matching if locale is not fixed.

- **Study notes**
  - Confirm whether tests enforce `LC_ALL=C` (or equivalent) to stabilize message text.
  - Check companion test inputs/setup to see how stale lock is synthesized and cleaned up.
  - Verify whether assertion is full-text match or pattern-based (affects maintenance burden).

