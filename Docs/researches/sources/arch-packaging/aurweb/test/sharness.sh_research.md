# Research: sources/arch-packaging/aurweb/test/sharness.sh

## Purpose
Vendored sharness test framework (TAP-compatible) used to execute shell integration tests with consistent environment, reporting, and helper assertions.

## Important Symbols / Config
- Framework version: `SHARNESS_VERSION="1.0.0"`.
- Environment sanitization: `LANG=C`, `LC_ALL=C`, `TZ=UTC`, `TERM=dumb`, `HOME=$SHARNESS_TRASH_DIRECTORY`.
- Core test APIs: `test_expect_success`, `test_expect_failure`, `test_expect_unstable`, `test_done`.
- Utility assertions/helpers: `test_must_fail`, `test_expect_code`, `test_cmp`, `test_must_be_empty`, `test_when_finished`, `cleanup`.
- Prereq model: `test_set_prereq`, `test_have_prereq`.
- Output control flags: `--verbose`, `--immediate`, `--tee`, `--chain-lint`.

## Dependencies
- POSIX shell tools (`diff`, `tput`, `find`, etc.).
- Test scripts sourcing it must define `test_description` and call `test_done`.

## Integration Role
Foundation runtime for legacy aurweb shell suites (`t1100+`), including setup of isolated trash directories and TAP output for harness consumption.

## Risks
- Global env rewriting can hide host-specific behavior differences.
- Legacy shell framework increases maintenance load versus pytest migration.
- Complex helper behavior (`immediate`, cleanup chaining) can mask root causes if misused.

## Study Notes
- Includes support for optional extension scripts in `sharness.d/*.sh`.
- Implements robust failure classification and known-breakage tracking counters.
