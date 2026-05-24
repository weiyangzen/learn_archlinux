# Research: sources/base-system/shadow/tests/failures/useradd/04_useradd_open_gshadow_failure/data/useradd.err

Source group: `group-005477-d3d466875fe9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/useradd/04_useradd_open_gshadow_failure/data/useradd.err`

**Purpose**
- Expected `stderr` fixture for a negative test where `useradd` fails to open `/etc/gshadow`.
- Captures both a low-level failure trace line and the user-facing error message.

**Important symbols / configuration**
- `open FAILURE /etc/gshadow 2 ...`
- `useradd: cannot open /etc/gshadow`
- `/etc/gshadow` is the critical target path.
- `2` is consistent with `ENOENT` (“No such file or directory”) in typical Linux errno values.

**Dependencies**
- `useradd` behavior from `shadow` package.
- Test harness that compares emitted `stderr` text to this fixture.
- Environment setup that triggers missing/inaccessible `gshadow`.

**Integration role**
- Acts as a golden output file in the `failures/useradd/04_useradd_open_gshadow_failure` scenario.
- Helps ensure error handling and diagnostics for gshadow-open failures do not regress.

**Risks**
- Exact-string matching is brittle to wording/formatting changes.
- Locale differences can break assertions if messages are translated.
- Platform/build differences could alter trace formatting or errno presentation.

**Study notes**
- Confirm whether the test asserts full-line exact match vs pattern match.
- Check paired expected exit code and setup files for this case to understand full failure contract.
- If failures occur across environments, normalize locale (`LC_ALL=C`) and verify harness expectations for debug-prefix lines.

