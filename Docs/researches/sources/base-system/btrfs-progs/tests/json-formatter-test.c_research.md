# Research: sources/base-system/btrfs-progs/tests/json-formatter-test.c

## Purpose
Unit-style test driver for JSON output formatting APIs.

## Important symbols/config
- Initializes command config with `btrfs_config_init(); bconf.output_format = CMD_FORMAT_JSON;`.
- Test cases cover:
- empty output;
- map/object emission;
- escaping control characters;
- boolean unquoted encoding;
- UUID formatting.
- CLI behavior: no args prints number of tests; numeric arg selects case.

## Dependencies
- `common/format-output.h`, `cmds/commands.h`, `uuid/uuid.h`, `common/utils.h`.

## Integration role
Regression harness for CLI JSON formatter semantics used by user-facing commands.

## Risks
- Primarily output inspection-based; structural validation depends on external consumers comparing produced JSON.

## Study notes
- Test indexing starts at 1 (unlike some other test binaries that subtract 1 after parse).
