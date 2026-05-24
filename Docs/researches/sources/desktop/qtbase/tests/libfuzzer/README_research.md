# Research: sources/desktop/qtbase/tests/libfuzzer/README

Source group: `group-017044-b9bd73109a35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/libfuzzer/README`

### Purpose
Defines how Qt `qtbase` libFuzzer tests are built and run, and how to reproduce fuzzing findings (especially from OSS-Fuzz). It is an operational guide for fuzz target developers and triagers.

### Important symbols / configuration
- Fuzzer entrypoint contract:
  - `LLVMFuzzerTestOneInput(const char *Data, size_t Size)`
- Qt/Clang build flags called out:
  - `-platform linux-clang -sanitize fuzzer-no-link`
  - Clang 5 fallback: `-fsanitize-coverage=trace-pc-guard`
  - Performance-oriented: `-release -static`
  - Optional sanitizer stack via `-sanitize <...>`
- Runtime tuning options:
  - Corpus directory input
  - `-dict=<dictionary file>`
  - `-only_ascii=1`

### Dependencies
- Clang 5.0+ and compatible `clang`/`clang++` in `PATH`
- libFuzzer support for that clang toolchain
- Qt built with coverage instrumentation/sanitizer settings
- Optional external resources:
  - qtqa fuzzing testcases (`fuzzing/testcases`)
  - AFL dictionaries
  - OSS-Fuzz docs, logs, coverage reports, issue tracker, Docker reproduce flow

### Integration role
This README bridges local Qt fuzz target execution with CI-scale fuzzing in OSS-Fuzz:
- Local workflow: configure Qt -> build Qt -> build target -> execute target
- Remote workflow: inspect OSS-Fuzz finding metadata (`Fuzz Target`, `Job Type`, sanitizer), then reproduce locally or via OSS-Fuzz Docker images.

### Risks
- Explicit warning: fuzzing can trigger destructive/unexpected behavior, including potential data loss.
- Reproduction sensitivity:
  - Architecture mismatch (`i386` vs `x86_64`)
  - Sanitizer mismatch
  - Incomplete submodule/dependency build
These can produce false “non-reproducible” outcomes.

### Study notes
- The document is procedural and historical in parts (example coverage URL date token update required).
- Reproduction naming convention is important: OSS-Fuzz target names map to source paths (example given for `qtextdocument/sethtml`).
- Fast triage relies on extracting 3 report fields first: fuzz target, architecture/job type, sanitizer.

