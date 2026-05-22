# Research: sources/base-system/bash/lib/readline/doc/rluser.texi

## Purpose
Primary Texinfo content for the GNU Readline end-user manual chapter "Command Line Editing". It defines user-facing behavior for line editing, init file syntax, bindable commands, vi mode, and (when `BashFeatures` is set) Bash programmable completion.

## Important Symbols / Config
- Texinfo nodes/sections: `Command Line Editing`, `Readline Init File`, `Bindable Readline Commands`, `Readline vi Mode`, `Programmable Completion`, `Programmable Completion Builtins`.
- Conditional compilation gate: `@ifset BashFeatures` controls Bash-specific content.
- Key runtime knobs documented for users: variables like `editing-mode`, `keymap`, `completion-query-items`, `show-mode-in-prompt`, `enable-bracketed-paste`, `force-meta-prefix`.
- Completion builtins and flags documented in detail: `complete`, `compgen`, `compopt`, with options such as `-F`, `-C`, `-W`, `-X`, `-o bashdefault/default/filenames/nospace`.

## Dependencies
- Included by `rluserman.texi` (`@include rluser.texi`).
- Uses Texinfo macros/indexing (`@cindex`, `@vindex`, `@ftable`, `@menu`, nodes) consumed by Texinfo toolchain.
- Semantically depends on Readline/Bash behavior (`bind`, history expansion, completion variables such as `COMPREPLY`, `COMP_WORDS`).

## Integration Role
This is the canonical source text from which derivative manual artifacts (`.aux`, `.toc`, `.cp`, `.fn`, `.vr`, sorted index variants) are generated during documentation build.

## Risks
- Large, multi-purpose file (~2.8k lines) mixing generic Readline and Bash-specific semantics increases risk of stale or inconsistent docs when behavior changes.
- Conditional `BashFeatures` sections can diverge from non-Bash output if not tested in both build modes.
- Contains precise behavioral contracts (completion precedence, option semantics); inaccuracies would mislead user scripting.

## Study Notes
- The programmable-completion flow is explicit and ordered: compspec lookup -> actions (`-A/-G/-W`) -> function/command hooks (`-F/-C`) -> filter (`-X`) -> prefix/suffix (`-P/-S`) -> fallback options (`bashdefault/default/dirnames/plusdirs`).
- Includes a realistic `_comp_cd` function example showing `COMPREPLY`, `CDPATH`, `IFS` handling, and `complete -F` integration.
- Good reference for mapping key-sequence syntax in `inputrc` (`"\C-x\C-r"`, `\M-`, octal/hex escapes) to command names.
