# Research: sources/base-system/shadow/tests/failures/gpasswd/07_gpasswd-A_gshadow_open_failure/data/gpasswd.err

Source group: `group-005243-772a4548fcf6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/gpasswd/07_gpasswd-A_gshadow_open_failure/data/gpasswd.err`

- **Purpose**
  - Captures the expected stderr output for a negative test where `gpasswd -A` fails because `/etc/gshadow` cannot be opened.

- **Important symbols / configuration**
  - Literal lines:
    - `open FAILURE /etc/gshadow 2 ...`
    - `gpasswd: cannot open /etc/gshadow`
  - `2` strongly suggests `errno=ENOENT` (“No such file or directory”) in the test harness diagnostic line.
  - File naming (`07_gpasswd-A_gshadow_open_failure`) encodes scenario intent: `-A` path + gshadow open failure.

- **Dependencies**
  - Depends on `gpasswd` emitting this exact error wording to stderr.
  - Depends on test harness behavior that logs `open FAILURE ...` diagnostics.
  - Implicit dependency on locale/message stability (likely assumes C/English output).

- **Integration role**
  - Serves as a golden expected-output fixture for comparison in the Shadow test suite failure cases.
  - Helps verify robust error handling when account database files are inaccessible/missing.

- **Risks**
  - Fragile against minor message-text changes in `gpasswd` or libc/system localization.
  - If errno mapping or harness formatting changes, test may fail even when behavior is functionally correct.

- **Study notes**
  - Confirm whether tests force `LC_ALL=C`; if not, locale can cause false negatives.
  - Check companion test script to see whether `/etc/gshadow` is removed, permission-denied, or path-redirected to trigger this condition.
  - Consider pattern-based matching for stable semantics if exact-string brittleness becomes noisy.

