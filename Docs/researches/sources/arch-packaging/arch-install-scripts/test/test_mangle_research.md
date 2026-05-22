# Research: `sources/arch-packaging/arch-install-scripts/test/test_mangle`

## Purpose
Validates round-trip and escaping behavior for `mangle`/`unmangle` helpers used for fstab-safe encoding of whitespace/special sequences.

## Important Symbols / Config
- Sources `./fstab-helpers` for function definitions.
- Sources `./test/common` for test harness setup.
- Assertions:
- `unmangle(mangle(' deleted')) == ' deleted'` (leading space round-trip).
- `mangle(unmangle('\\040deleted')) == '\\040deleted'` (escaped-space representation preserved).
- `mangle($'foo\t \tbar') == 'foo\\011\\040\\011bar'` (tab/space/tab escaped as octal-style sequences).

## Dependencies
- `bash` and ANSI-C quoting (`$'...'`).
- `fstab-helpers` functions: `mangle`, `unmangle`.
- `test/common` assertion/trap harness.

## Integration Role
Acts as a focused regression test for encoding/decoding logic that affects fstab entry correctness. Any change in escaping semantics should be caught here before install script behavior regresses.

## Risks
- Uses only `ASSERT_streq`; with current harness behavior, assertion mismatch does not force non-zero exit by itself.
- Narrow sample set; does not cover broader character classes, repeated escapes, empty input, or malformed escape sequences.

## Study Notes
- Add explicit `EXPECT_*` wrappers or strengthen `ASSERT_streq` to guarantee CI failure on mismatch.
- Candidate expansion cases: newline handling, backslash literals, mixed valid/invalid octal escape fragments.
