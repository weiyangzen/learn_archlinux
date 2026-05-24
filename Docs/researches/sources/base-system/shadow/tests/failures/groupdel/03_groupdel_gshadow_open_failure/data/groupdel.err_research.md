# Research: sources/base-system/shadow/tests/failures/groupdel/03_groupdel_gshadow_open_failure/data/groupdel.err

Source group: `group-005283-5168d12b2c1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/groupdel/03_groupdel_gshadow_open_failure/data/groupdel.err`

- **Purpose**
  - Defines the expected stderr/output for a negative test where `groupdel` fails because `/etc/gshadow` cannot be opened.
  - Acts as a golden file for regression testing of error handling and messaging.

- **Important symbols / configuration**
  - `open FAILURE /etc/gshadow 2 ...`
    - Encodes an injected open failure condition for `/etc/gshadow` with error code `2` (`ENOENT`).
  - `groupdel: cannot open /etc/gshadow`
    - Expected user-visible error message from `groupdel`.

- **Dependencies**
  - Test harness support for fault injection (the `open FAILURE ...` directive format).
  - `groupdel` binary behavior and its stderr formatting.
  - Filesystem path assumptions around `/etc/gshadow` in test environment.

- **Integration role**
  - Belongs to `shadow` failure-path tests under `groupdel`.
  - Verifies that low-level open failure propagates to a stable, clear CLI error.

- **Risks**
  - Message-text brittleness: small wording/localization changes can break the test.
  - Error-code coupling: assumes failure mode is specifically errno `2`.
  - Path coupling: hardcoded `/etc/gshadow` may limit portability if test setup changes.

- **Study notes**
  - Check companion test driver/spec in the same directory to confirm how `open FAILURE` is interpreted.
  - Confirm whether stderr matching is exact or pattern-based; exact matching increases fragility.
  - Compare with similar `groupdel` failure fixtures to understand consistency expectations across errno cases.

