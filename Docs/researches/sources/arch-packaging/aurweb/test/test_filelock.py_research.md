# Research: sources/arch-packaging/aurweb/test/test_filelock.py

## Purpose
Tests test-helper `FileLock` behavior for first-acquire callback path and default logging callback path.

## Important Symbols / Config
- `test_filelock` validates `on_create` callback invocation and subsequent lock acquisition behavior.
- `test_filelock_default` checks default callback emits expected log message.
- Uses pytest `tmpdir` and log capture fixtures.

## Dependencies
- `aurweb.testing.filelock.FileLock`.
- `_pytest.logging.LogCaptureFixture`.

## Integration Role
Ensures internal test/process synchronization helper works deterministically.

## Risks
- Does not stress concurrent process races; focused on single-process semantics.

## Study Notes
- Useful micro-test for helper reliability in script-style utilities.
