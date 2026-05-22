# Research: sources/arch-packaging/aurweb/test/test_config.py

## Purpose
Tests configuration getter/setter behavior and CLI config script interactions, including error paths and immutable options.

## Important Symbols / Config
- Covers `config.get`, `getboolean`, `getint` read APIs.
- Mocks `config.get` via helper to control script outputs.
- Exercises `aurweb.scripts.config.main` for:
  - reading known/unknown section/option
  - setting values in-memory and on real temp config file
  - immutable key protection
  - invalid value and unknown section errors

## Dependencies
- `configparser`, `io`, `os`, regex, mock, `py.path`.
- Modules: `aurweb.config`, `aurweb.scripts.config`.

## Integration Role
Regression safety for runtime configuration plumbing and administrative CLI updates.

## Risks
- Heavy mocking can hide parser/encoding filesystem edge conditions.

## Study Notes
- Combines unit-style API checks with command-style script verification.
