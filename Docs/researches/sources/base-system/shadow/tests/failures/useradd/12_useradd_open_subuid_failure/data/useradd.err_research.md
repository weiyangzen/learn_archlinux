# Research: sources/base-system/shadow/tests/failures/useradd/12_useradd_open_subuid_failure/data/useradd.err

Source group: `group-005510-ae21c2f5d583`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/useradd/12_useradd_open_subuid_failure/data/useradd.err`

- **Purpose**
  - This is an expected stderr fixture for a `useradd` failure-path test.
  - It captures the error output when `useradd` fails to open `/etc/subuid`.

- **Important symbols / configuration**
  - `open FAILURE /etc/subuid 2 ...`: indicates a forced or observed `open()` failure with errno `2` (`ENOENT`, file not found).
  - `useradd: cannot open /etc/subuid`: the user-facing error message that the test likely asserts.

- **Dependencies**
  - Depends on `useradd` error-reporting behavior and message text stability.
  - Depends on test harness mechanics that simulate or trigger the `/etc/subuid` open failure.
  - Implicitly tied to subordinate UID feature handling in Shadow tools.

- **Integration role**
  - Serves as golden-output data for regression testing in `tests/failures/useradd/...`.
  - Verifies that low-level file-open failure maps to the expected CLI diagnostic.

- **Risks**
  - Fragile against upstream wording changes, localization, or formatting tweaks in `useradd`.
  - If errno semantics or pre-check logic changes, this fixture may become stale even if behavior is functionally acceptable.

- **Study notes**
  - Review companion test driver files in the same test directory to confirm exact matching rules (full-line vs substring).
  - Cross-check similar fixtures for `/etc/subgid` or related subordinate ID failures to understand consistency expectations.

