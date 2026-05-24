# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/11_chpasswd_usage-s_without-c/data/usage.out

Source group: `group-007593-61c5d150739a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/11_chpasswd_usage-s_without-c/data/usage.out`

**Purpose**
- Golden output fixture for a negative CLI-usage test: verifies `chpasswd` rejects `-s` when `-c` is not provided.
- Captures both the specific error text and the full usage/options block expected from the binary.

**Important symbols / configuration**
- Key diagnostic string: `chpasswd: -s flag is only allowed with the -c flag`.
- Command under test: `chpasswd`.
- Option relationships encoded in output:
  - `-s, --sha-rounds` is valid only with `-c, --crypt-method`.
  - Supported crypt methods listed: `NONE DES MD5 SHA256 SHA512`.
  - Other flags shown: `-e`, `-h`, `-R`.

**Dependencies**
- Depends on `chpasswd` help/usage text format from the built `shadow` usertools binary.
- Test harness likely compares stdout/stderr content against this file verbatim (or near-verbatim), so formatting/line breaks are part of contract.

**Integration role**
- Lives under a specific test case directory (`11_chpasswd_usage-s_without-c`), acting as expected output data for regression coverage of CLI argument validation.
- Ensures PAM-enabled usertools behavior remains stable and user-facing error messaging is preserved.

**Risks**
- Brittle to upstream wording/format changes in help text (indentation, wrapping, method list order, punctuation).
- If localization/i18n is introduced, this exact English fixture could fail.
- Could mask semantic regressions if tests only check exact text but not exit code/channel (stdout vs stderr), depending on harness design.

**Study notes**
- The file implies argument parsing enforces option coupling (`-s` requires `-c`) before normal operation.
- Useful anchor for tracing parser logic in `chpasswd` option-handling code and for checking whether tests assert:
  - error message presence,
  - usage block presence,
  - and correct non-zero exit status.

