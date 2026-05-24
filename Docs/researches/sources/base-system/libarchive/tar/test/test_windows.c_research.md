# Research: sources/base-system/libarchive/tar/test/test_windows.c

Source group: `group-003680-01d62aab5d5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/libarchive/tar/test/test_windows.c`

**Purpose**
- Windows-only regression test for `tar` CLI behavior in libarchive test suite.
- Verifies two areas:
1. Command-line wildcard/glob expansion behavior on Windows path syntax.
2. Handling/normalization of absolute Windows paths (including drive-letter and device-prefix forms) when archiving.

**Important symbols / configuration**
- Compile guard: `#if defined(_WIN32) && !defined(__CYGWIN__)` (test skipped elsewhere).
- `DEFINE_TEST(test_windows)`: main test entry used by libarchive test harness.
- Helpers:
  - `mkfile(name)`: creates a 5-byte file (`"01234"`) for fixtures.
  - `mkfullpath(&fp1, &fp2, tpath, type)`: builds Windows full-path variants (`/`, `\`, `c:/`, `\\.\`, `\\?\`, etc.) and expected normalized archive listing line.
- Expected listing arrays: `list1`…`list6` validate wildcard archive contents for different patterns.

**Dependencies**
- Internal test framework from `test.h`: `assertMakeDir`, `assertChdir`, `systemf`, `assertFileContainsLinesAnyOrder`, `assertFileContents`, `failure`, `skipping`.
- Windows APIs / CRT:
  - `GetFullPathNameA` from `windows.h`
  - `_mkdir` from `<direct.h>`
- External integration point: invokes `testprog` (tar test binary) via shell commands.

**Integration role**
- End-to-end black-box coverage of tar command behavior from filesystem setup -> archive creation (`-cf`) -> listing (`-tf`) -> output assertions.
- Confirms path normalization rule: archive member names should not retain Windows drive prefixes.
- Provides Windows-specific parity checks that POSIX-oriented tests may not catch.

**Risks / edge cases**
- Heavy reliance on `systemf` and shell redirection (`>`, `2>`) may be sensitive to command interpreter differences.
- Uses ANSI API `GetFullPathNameA` (not wide-char), so non-ASCII path behavior is not covered.
- Assertions expect slash-normalized output (`/`), so behavior changes in path canonicalization could break tests.
- Extended path prefixes (`\\?\`, `//?/`) are tested, but only for one file shape and short paths.

**Study notes**
- Test1 patterns of interest: `a*`, `b*`, `??c`, `*c`, `fff/a?ca`, escaped backslash forms like `aaa\\*`, `aaa\\xx*`.
- Test2 `type` mapping in `mkfullpath` is central to understanding expected inputs:
  - `0..3`: root/drive forms.
  - `4..7`: device/extended prefixes (`//./`, `\\.\`, `//?/`, `\\?\`).
- `fp2` includes `\r\n`, indicating expected `tar -tf` line ending handling in this harness context.

