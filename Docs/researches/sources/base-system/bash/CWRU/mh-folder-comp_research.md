# Research: sources/base-system/bash/CWRU/mh-folder-comp

## Purpose
Historical email + diff bundle (1994, against Bash 1.14.2) implementing MH mail folder completion using `+folder` prefixes in Bash/Readline.

## Important Symbols / Config
- Prefix behavior:
- Extends `rl_special_prefixes` from `"$@"` to `"$@+"` in `bashline.c`.
- Adds completion commands/bindings:
- `complete-mh-folder`, `possible-mh-folder-completions`, key binding on `'+'` in `emacs_ctlx_keymap`.
- Core completion function additions:
- `mh_folder_completion_function(text, state)` in `bashline.c`.
- `bash_complete_mh_folder*` wrappers to drive readline completion internals.
- Readline path resolution helpers added in `readline.c`:
- `get_mh_path()` parses `$HOME/.mh_profile` for `Path:`.
- `plus_expand(filename)` maps `+name` to MH directory path.
- `complete.c` change adds `+`-aware expansion branch before directory/filename handling logic.

## Dependencies
- Depends on legacy Bash 1.14.2 + bundled Readline source structure and function signatures.
- Runtime dependency on MH profile file: `$HOME/.mh_profile` with a `Path:` entry.
- Uses libc/syscalls: `getenv`, `fopen`, `fgets`, `stat`, string routines.

## Integration Role
Prototype-level enhancement that injects MH-specific semantics directly into both Bash completion logic and generic Readline internals. It provides user-visible completion for `+folder[/subfolder]` tokens and preserves directory suffix behavior during completion.

## Risks
- Architectural risk: MH-specific behavior is embedded in Readline core, reducing generality and maintainability.
- Correctness risk: in shown diff, `hint` is dereferenced before assignment in `mh_folder_completion_function` (`hint[1]` check precedes `hint = text`), indicating potential bug or patch transcription issue.
- Memory/lifetime risks: repeated allocations (`xmalloc`) with static pointers (`dirname`, `mh_path`, `mh_folder_hint`) and partial cleanup patterns.
- Robustness risk: fixed-size buffers (`char buf[512]`, `profile[512]`) and simplistic `.mh_profile` parsing.
- Applicability risk: patch is explicitly tied to very old Bash/Readline versions.

## Study Notes
- Strong example of early shell-completion customization before modern programmable completion frameworks.
- Useful for provenance/history of prefix-based completion ideas, but unsuitable for direct reuse without redesign.
