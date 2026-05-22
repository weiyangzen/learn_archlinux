# Research: sources/base-system/bash/lib/readline/doc/rluserman.vr

## Purpose
Generated variable index (unsorted) for Readline runtime variables documented in the init-file syntax section.

## Important Symbols / Config
- `\entry{var}{page}{display}` entries for tunables such as `editing-mode`, `keymap`, `history-size`, `match-hidden-files`, `show-mode-in-prompt`.
- Includes synonym entry (`meta-flag`) and one formatting oddity (`enable-active-region The`) inherited from source markup.

## Dependencies
- Emitted from `@vindex` annotations in `rluser.texi`.
- Sorted derivative generated as `rluserman.vrs`.

## Integration Role
Provides variable-centric navigation for users tuning `~/.inputrc` behavior.

## Risks
- Source wording/formatting issues propagate directly into index labels.
- Non-regenerated indexes can hide new/removed variables in docs.

## Study Notes
- Good inventory of user-facing Readline knobs for configuration audits.
- Page spread (5-12) indicates variable docs are concentrated in one subsection.
