# Research: sources/base-system/shadow/tests/grouptools/gpasswd/55_gpasswd_change_admin_list-no_gshadow_file/data/gpasswd.err

Source group: `group-005957-65b2412186af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/55_gpasswd_change_admin_list-no_gshadow_file/data/gpasswd.err`

- **Purpose**
  - Stores the expected `stderr` message for this test case:  
    `gpasswd: shadow group passwords required for -A`
  - Validates `gpasswd -A` behavior when the shadow-group backend (`gshadow`) is unavailable.

- **Important symbols / configuration**
  - CLI flag under test: `-A` (change/set group admin list).
  - Error text is exact and likely used as a golden output assertion.
  - Test scenario encoded in path: `no_gshadow_file`.

- **Dependencies**
  - Runtime behavior of `gpasswd` from the Shadow suite.
  - Test harness comparison logic that checks captured `stderr` against this file.
  - System/group database state prepared by the test fixture (specifically missing `gshadow`).

- **Integration role**
  - Acts as a deterministic oracle for negative-path validation in grouptools tests.
  - Helps ensure failures are explicit and user-facing diagnostics remain stable.

- **Risks**
  - Brittle to wording/punctuation/localization changes in `gpasswd` error output.
  - If message text changes intentionally upstream, this test will fail even if behavior is correct.

- **Study notes**
  - Treat as a contract for current CLI UX.
  - When updating `gpasswd` diagnostics, review and update paired expected-output fixtures like this one.

