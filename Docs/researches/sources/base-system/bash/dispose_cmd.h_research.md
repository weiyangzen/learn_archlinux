# Research: sources/base-system/bash/dispose_cmd.h

## Purpose
Public header exposing command/tree disposal APIs implemented in `dispose_cmd.c`.

## Important Symbols / Config
- Include guard: `_DISPOSE_CMD_H_`.
- Declared APIs:
  - `dispose_command`, `dispose_word_desc`, `dispose_word`, `dispose_words`
  - `dispose_word_array`, `dispose_redirects`
  - `dispose_function_def_contents`, `dispose_function_def`
  - unwind adapters: `uw_dispose_command`, `uw_dispose_words`
  - `dispose_cond_node` under `COND_COMMAND`

## Dependencies
- Includes `stdc.h` for portability declarations.
- Requires shell AST type declarations (`COMMAND`, `WORD_DESC`, etc.) from included project headers before use.

## Integration Role
Defines the stable interface used across parser/execution code to release command-related objects consistently.

## Risks
- Header exposes feature-gated prototypes (`COND_COMMAND`); mismatched compile flags across units can cause missing symbol/prototype issues.
- `dispose_word_array` is declared regardless of `INCLUDE_UNUSED` implementation guard, so callers must respect build configuration.

## Study Notes
- Check this header first when tracing where AST ownership handoff is expected.
- Keep declarations synchronized with `dispose_cmd.c` during signature changes.
