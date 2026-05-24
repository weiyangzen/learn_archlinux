# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/tst_selftests.cpp

Source group: `group-016494-11399fa8b870`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/tst_selftests.cpp`

**Purpose**
- End-to-end selftest harness for Qt Test (`QTest`) logging behavior.
- Spawns many subtest executables (like `pass/pass`) with different logger/output argument styles, then validates produced logs against checked-in expectation files.
- Also validates command-line parsing behavior (including expected exit codes) and supports controlled rebasing of expectation files.

**Important symbols and configuration**
- `BenchmarkResult` + `BenchmarkResult::parse(...)`: parses benchmark lines in text/XML/CSV formats; enables tolerant comparison for variable benchmark timing.
- `compareOutput(...)`, `compareLine(...)`, `splitLines(...)`, `checkXml(...)`: core normalization and comparison pipeline.
  - Normalizes file/line markers, platform float formatting, TeamCity locations, JUnit dynamic fields (`timestamp`, `time`, `hostname`), and some known unstable output lines.
- `TestLogger`: maps `QTestLog::LogMode` to CLI args, output file paths, expectation file names, and ignore rules.
- `TestLogger::shouldIgnoreTest(...)`: large platform/feature gate matrix controlling flaky/inapplicable subtests.
- `runTestProcess(...)`: process launcher with curated environment and crash expectations.
- `runTest(...)`: runs one subtest with one or many loggers, checks stderr policy and output expectations.
- `RebaseMode` (`NoRebase`, `RebaseMissing`, `RebaseFailing`, `RebaseAll`) + `--rebase[=missing|=failing|=all]`: expectation update workflow.
- `main(...)`: parses rebase mode, finds testdata dir, `chdir`s there, runs Catch-based suite via `QTestPrivate::catchMain`.

**Dependencies**
- Qt Core/Test: `QCoreApplication`, `QProcess`, `QTemporaryDir/File`, `QXmlStreamReader`, `QMetaEnum`, `QProcessEnvironment`, private Qt test internals (`qtestlog_p.h`, emulation detector).
- Catch2 integration via `catch_p.h` (`TEST_CASE`, `SCENARIO`, `GIVEN/WHEN/THEN`, generators).
- Optional external tools:
  - `diff`/`diff.exe` for richer mismatch reports.
  - `valgrind` availability check for `benchlibcallgrind`.
- Compile/platform feature macros heavily influence behavior (`QT_CONFIG(...)`, OS guards, exceptions/future/concurrent/signaling_nan/C++20 checks).

**Integration role**
- Serves as a meta-test layer for Qt Test itself: verifies logger contracts, output formats, stability/normalization policies, and CLI semantics across platforms.
- Uses baseline files (`:/expected_*`) as golden outputs; can write updated baselines into temporary output dir in rebase modes.
- Acts as regression net for changes in test logging, benchmark output, and argument handling.

**Risks / fragility points**
- Golden-file coupling is inherently brittle; new platform/library formatting differences can require frequent expectation updates.
- Parsing/normalization logic is heuristic (regex/string slicing); unexpected log format changes can cause false failures.
- Conditional skips may hide regressions on unsupported/rare configurations.
- Relies on relative subprogram layout (`test/test`), `QFINDTESTDATA`, and runtime environment; path/env issues can fail the suite before assertion logic.
- External tool presence (`diff`, `valgrind`) changes diagnostics/coverage.

**Study notes**
- Best entry path: `runTest(...)` -> `runTestProcess(...)` -> `checkTestOutput(...)` -> `compareOutput(...)`/`compareLine(...)`.
- If failures appear noisy, inspect `splitLines(...)` and per-logger normalization first before changing baselines.
- For benchmark-related mismatches, inspect `BenchmarkResult::parse(...)` and `compareBenchmarkResult(...)` variance rules by unit.
- Rebase behavior is intentionally explicit via `--rebase`; useful for controlled expectation refresh after intentional logger output changes.

