# Research: sources/base-system/nftables/tests/shell/testcases/bogons/assert_failures

Source group: `group-004208-8811a4aba614`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/nftables/tests/shell/testcases/bogons/assert_failures`

### Purpose
This shell test asserts that intentionally invalid nftables inputs (“bogons”) fail in a controlled way. It verifies both classic ruleset files and JSON ruleset files, and ensures failures are clean (no sanitizer crash output).

### Important symbols / configuration
- `dir`, `jsondir`: input directories for invalid test vectors (`nft-f/`, `nft-j-f/`).
- `tmpfile=$(mktemp)`: captures stderr from `nft` for validation.
- `cleanup()` + `trap cleanup EXIT`: ensures temp file removal.
- `die_on_error(rv, fname)`: core assertion helper.
- Expected failure contract: `nft --check ...` must return exit code `1`.
- `NFT`: external command variable used to invoke the nft binary under test.
- `NFT_TEST_HAVE_json`: feature gate for JSON input support.

### Dependencies
- Runtime tools: `bash`, `mktemp`, `grep`, `cat`, `rm`.
- Test harness/env: `NFT` must be set to a runnable nft executable.
- Optional env capability: `NFT_TEST_HAVE_json` controls JSON loop behavior.

### Integration role
- Acts as a negative-test guardrail in nftables shell tests.
- Confirms parser/validator rejects malformed inputs predictably.
- Adds memory-safety smoke check by scanning stderr for `AddressSanitizer`.
- Complements positive-path tests by enforcing strict failure semantics.

### Risks / edge cases
- Assumes exact error code `1`; any upstream change in nft exit semantics can create false failures.
- `for f in $dir/*` and `for f in $jsondir/*` are unquoted glob expansions; paths with whitespace would break.
- If a glob has no matches, literal pattern may be passed, causing confusing behavior depending on shell options.
- Sanitizer detection is string-based (`grep AddressSanitizer`), so nonstandard sanitizer output could be missed.
- Script intentionally does not skip fully when JSON is unavailable; behavior is deliberate but may hide missing JSON coverage in some environments.

### Study notes
- This is a strict “assert failure” harness: success is defined as controlled rejection, not acceptance.
- Two validation dimensions are enforced per input: exit code correctness and absence of sanitizer crash traces.
- Exit status `111` is used as a meta-test failure indicator (harness failure), distinct from nft parse failure (`1`).

