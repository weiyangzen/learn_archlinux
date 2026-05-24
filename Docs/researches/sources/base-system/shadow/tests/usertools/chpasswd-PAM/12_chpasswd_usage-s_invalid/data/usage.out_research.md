# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/12_chpasswd_usage-s_invalid/data/usage.out

Source group: `group-007597-097c5a243c54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/12_chpasswd_usage-s_invalid/data/usage.out`

**Purpose**
- Golden/expected output fixture for a `shadow` test case validating `chpasswd` behavior when `-s/--sha-rounds` receives an invalid numeric value (`12foo`).
- Confirms two things: error text is emitted and full usage/help text is shown.

**Important symbols / configuration captured**
- Error line:
  - `chpasswd: invalid numeric argument '12foo'`
- Usage header:
  - `Usage: chpasswd [options]`
- Option surface documented in this snapshot:
  - `-c, --crypt-method METHOD` (`NONE DES MD5 SHA256 SHA512`)
  - `-e, --encrypted`
  - `-h, --help`
  - `-R, --root CHROOT_DIR`
  - `-s, --sha-rounds` (numeric; for SHA* crypt algorithms)

**Dependencies**
- Depends on `chpasswd` CLI output format and wording from the built/tested `shadow` toolchain.
- Implicitly tied to PAM-enabled test layout (`chpasswd-PAM` path), though this file itself is plain expected stdout/stderr text.

**Integration role**
- Likely compared verbatim by the surrounding test harness against actual command output.
- Serves as a regression guard for argument validation and user-facing diagnostics.

**Risks / brittleness**
- High string-level brittleness: minor wording, spacing, wrapping, or option list changes can fail tests without behavioral regressions.
- Terminal width/localization differences could affect line wrapping if harness is not normalization-aware.

**Study notes**
- This fixture indicates `--sha-rounds` parsing rejects non-numeric suffixes strictly.
- The usage output acts as an interface contract snapshot for `chpasswd` option documentation.

