# Research: sources/base-system/bash/lib/readline/doc/rluserman.fn

## Purpose
Generated unsorted function-command index listing Readline bindable commands and their manual pages.

## Important Symbols / Config
- `\entry{function signature}{page}{display}` records command names and key bindings.
- Includes movement, history, text editing, kill/yank, completion, macro, and misc commands.
- Reflects non-`BashFeatures` build path here (e.g., includes `tab-insert`, `emacs-editing-mode`, `vi-editing-mode`).

## Dependencies
- Derived from function tables in `rluser.texi` (`@ftable @code`).
- Sorted derivative exists as `rluserman.fns`.

## Integration Role
Intermediate symbol index backing the command/function index in final docs.

## Risks
- Potential drift if manual command tables are edited but index regeneration is skipped.
- Represents documentation taxonomy, not runtime binding state.

## Study Notes
- Handy quick map from command names to page ranges (mostly pp. 18-26).
- Captures default-key hints that are often needed when auditing `inputrc` behavior.
