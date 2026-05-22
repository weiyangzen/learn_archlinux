# Research: `meson.build` (test/scripts)

## Purpose
Meson fragment that registers shell-based TAP tests in this directory.

## Important Symbols and Config
- `tests = ['parseopts_test.sh', 'makepkg-template_test.sh']`: explicit script test list.
- `test(tst, BASH, protocol : 'tap', env : TEST_ENV, args : [join_paths(meson.current_source_dir(), tst)])`:
  - Executes each test file via configured `BASH` executable.
  - Declares TAP protocol for structured pass/fail parsing.
  - Injects shared `TEST_ENV` variables.

## Dependencies
- Meson built-ins: `test`, `join_paths`, `meson.current_source_dir()`.
- Variables expected from parent build files: `BASH`, `TEST_ENV`.
- Local scripts referenced in `tests`.

## Integration Role
This is the binding layer between the build/test system and script-level test implementations. Without this file, these shell TAP tests would not be discovered/executed by Meson/Ninja test workflows.

## Risks and Edge Cases
- Hardcoded list means new scripts are not auto-discovered; omission risk when adding tests.
- Depends on externally defined `BASH`/`TEST_ENV`; upstream misconfiguration breaks all child tests.

## Study Notes
- Minimal and explicit by design; encourages deterministic test registration.
- TAP protocol alignment matches helper usage in the shell test scripts.
