# Research: sources/desktop/qtbase/tests/auto/corelib/io/qzip/testdata/symlink.zip

Source group: `group-015245-8870a5d7765f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/io/qzip/testdata/symlink.zip`

- **Purpose**
  - Binary test fixture for Qt `qzip` I/O tests, specifically to validate symlink handling in ZIP extraction/inspection logic.
- **Important symbols / configuration**
  - Entries:
    - `symlink` (11 bytes, stored, CRC `3ec63eaa`) with payload `destination`.
    - `destination` (0 bytes, stored).
  - ZIP metadata:
    - Origin OS: Unix (`create_system=3`).
    - `symlink` Unix mode `120777` (`lrwxrwxrwx`) via external attributes `0xa1ff0000`.
    - `destination` Unix mode `100600` (`-rw-------`) via external attributes `0x81800000`.
    - No compression (`method=stored`), no encryption, no archive comment.
    - Extra fields include `0x5455` (UT timestamp) and `0x7855` (UID/GID placeholder).
- **Dependencies**
  - Consumed by Qt test code that parses ZIP central/local headers, Unix attrs, and entry payloads.
  - Behavioral dependency on POSIX-like symlink semantics; platform differences (Windows) are relevant in assertions.
- **Integration role**
  - Acts as a golden input to ensure `qzip` interprets symlink entries from Unix-authored ZIPs correctly (link target in file data + symlink mode bits).
- **Risks**
  - Tests may be flaky or platform-conditional where symlink creation is restricted.
  - Any fixture regeneration that normalizes attrs/timestamps can silently break intended coverage.
- **Study notes**
  - Key verification points are symlink mode bits and link-target payload, not compression behavior.
  - UT extra field times differ from DOS timestamps; tests should avoid overfitting to one timestamp source.

## `sources/desktop/qtbase/tests/auto/corelib/io/qzip/testdata/test.zip`

- **Purpose**
  - Baseline ZIP fixture for ordinary directory + text file handling in `qzip` tests.
- **Important symbols / configuration**
  - Entries:
    - `test/` directory (0 bytes, stored, CRC `00000000`).
    - `test/test.txt` (8 bytes, stored, CRC `9d23d8ef`) with payload `content\n`.
  - ZIP metadata:
    - Origin OS: Unix (`create_system=3`).
    - Directory attrs: Unix `040700` (`drwx------`), DOS dir flag `0x10`.
    - File attrs: Unix `100600` (`-rw-------`).
    - No compression, no encryption, no archive comment.
    - Extra fields include `0x5455` (UT time) and `0x7855` (UID/GID placeholder).
- **Dependencies**
  - Used by tests that validate standard ZIP traversal, directory recognition, and file content reading.
- **Integration role**
  - Provides a minimal “normal archive” control case complementing special fixtures (like symlink cases).
- **Risks**
  - Narrow coverage: only stored method, tiny file, single directory depth.
  - Permission bits are Unix-centric and may map differently on non-Unix environments.
- **Study notes**
  - Useful as a sanity fixture for parser correctness before edge-case fixtures.
  - Central-directory offsets and attrs are stable reference points for low-level ZIP parser assertions.

