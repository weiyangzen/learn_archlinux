# Research: sources/base-system/shadow/tests/cktools/05_grpck_sort_missing_shadow_group/grpck.test

Source group: `group-004839-e64a32d51edb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/05_grpck_sort_missing_shadow_group/config.txt`

- **Purpose**
  - Test fixture notes for a `grpck` sorting scenario where a shadow-group entry is missing.
  - Documents expected credentials/users used by the test environment.

- **Important symbols / configuration**
  - Commented metadata:
    - “no testsuite password”
    - root password hint: `rootF00barbaz`
    - `myuser` password hint: `myuserF00barbaz`
  - Explicit fixture statement: `user foo, in group users`.
  - No executable directives; this is declarative context for file state.

- **Dependencies**
  - Consumed indirectly by test harness setup (`change_config`/fixture staging in sibling scripts).
  - Relies on shadow test framework conventions for parsing/using `config.txt`.

- **Integration role**
  - Anchors identity/group assumptions for `grpck -s` behavior validation.
  - Helps ensure deterministic baseline before comparing `/etc/*` files.

- **Risks**
  - Credential comments may become stale if fixture generation changes.
  - Human-readable note (“user foo…”) is not machine-validated by itself.

- **Study notes**
  - Verify where `config.txt` is parsed (likely in shared `common` helpers) to confirm which lines are semantic vs informational.
  - Check whether “missing shadow group” is encoded here or in staged `data/*` files.

---

### `sources/base-system/shadow/tests/cktools/05_grpck_sort_missing_shadow_group/grpck.test`

- **Purpose**
  - End-to-end shell test asserting `grpck -s` can sort group entries and keep account files consistent with expected fixtures.

- **Important symbols / configuration**
  - `set -e`: abort on command failure.
  - `log_start`, `log_status`: structured test logging.
  - `save_config` / `change_config` / `restore_config`: environment fixture lifecycle.
  - `trap '...FAILURE...restore_config' 0`: cleanup + failure logging on script exit unless cleared.
  - Core action: `grpck -s`.
  - Assertions via `../../common/compare_file.pl` against:
    - `config/etc/passwd` vs `/etc/passwd`
    - `data/group` vs `/etc/group`
    - `config/etc/shadow` vs `/etc/shadow`
    - `data/gshadow` vs `/etc/gshadow`

- **Dependencies**
  - Shared shell libs: `../../common/config.sh`, `../../common/log.sh`.
  - Perl comparator: `../../common/compare_file.pl`.
  - System tool under test: `grpck`.
  - Requires test-execution context with writable/staged `/etc/*` test files.

- **Integration role**
  - Part of shadow’s `cktools` regression suite, validating post-sort correctness across both group and shadow-group files.
  - Ensures related passwd/shadow files remain as expected after `grpck -s`.

- **Risks**
  - Uses real `/etc/*` paths in script logic; safety depends entirely on test harness isolation/chroot.
  - `trap ... 0` pattern logs failure on any early exit; correct success path must clear trap (`trap '' 0`) as done here.
  - `set -e` can hide intermediate diagnostics unless surrounding harness captures stderr.

- **Study notes**
  - Inspect `data/group` and `data/gshadow` to understand exact expected sort order and missing-shadow-group handling.
  - Confirm comparator semantics (strict byte compare vs normalized compare) to assess brittleness.

