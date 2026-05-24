# Research: sources/desktop/bubblewrap/completions/zsh/meson.build

Source group: `group-009641-9675ecda3047`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/bubblewrap/completions/zsh/_bwrap`

**Purpose**  
Zsh completion script for `bwrap` (Bubblewrap). It defines option completions, argument validators, and context-sensitive follow-up completions for options like `--perms` and `--size`.

**Important symbols / configuration**  
- `_bwrap_args`, `_bwrap_args_after_perms`, `_bwrap_args_after_size`, `_bwrap_args_after_perms_size`: option-spec arrays consumed by `_arguments` / `_values`.
- `_bwrap()`: main completion function registered via `#compdef bwrap`.
- `state` dispatch (`after_perms`, `after_size`, `after_perms_size`, `caps`) controls context-dependent completions.
- `_guard` patterns enforce numeric forms:
  - FDs: `"[0-9]#"`
  - Octal permissions: `"[0-7]#"`
- Capability completion uses hardcoded `all_caps` list under `caps` state.
- Mutual-exclusion groups are encoded in specs, e.g. `(--unshare-user)--userns[...]`.

**Dependencies**  
- Zsh completion system builtins/functions: `_arguments`, `_values`, `_files`, `_guard`, `_parameters`, `_selinux_contexts`.
- Bubblewrap CLI option set (script assumes specific flags and semantics).
- Linux capability naming (`CAP_*`) reflected from kernel headers comment/source process.

**Integration role**  
Provides developer/user UX for CLI discoverability and safer invocation by validating argument shapes and surfacing option relationships during shell completion.

**Risks / maintenance concerns**  
- Drift risk: Bubblewrap option changes can make completions stale or wrong.
- Capability list is static; newer kernel capabilities may be missing.
- Several option descriptions are copy-sensitive; typo-level issues can mislead (e.g., `--uid` help text says “numeric group ID”).
- State machine complexity (`--size`/`--perms` chaining) can regress if ordering arrays are edited incorrectly.

**Study notes**  
- The script intentionally asks maintainers to keep options alphabetically sorted (`LC_ALL=C`) within arrays.
- Completion logic is split between global options and “next-argument modifier” states; understanding this split is key for future edits.
- Good candidate for automated sync checks against `bwrap --help` output.

---

## `sources/desktop/bubblewrap/completions/zsh/meson.build`

**Purpose**  
Meson install recipe for the Zsh completion file `_bwrap`.

**Important symbols / configuration**  
- `zsh_completion_dir = get_option('zsh_completion_dir')`
- Fallback path when unset: `get_option('datadir') / 'zsh' / 'site-functions'`
- `install_data('_bwrap', install_dir : zsh_completion_dir)`

**Dependencies**  
- Meson option definitions for `zsh_completion_dir` and `datadir` (declared elsewhere in project).
- Packaging/install environment honoring Meson install destinations.
- Zsh expects completion function names in site-functions path with leading underscore filename.

**Integration role**  
Connects the completion script to build/install pipeline so users get shell completion after package installation.

**Risks / maintenance concerns**  
- If distro-specific Zsh completion path differs and `zsh_completion_dir` is not overridden, completion may install to a non-loaded directory.
- Missing/incorrect Meson option definitions upstream would break this logic.

**Study notes**  
- Minimal, conventional Meson pattern: user-configurable install dir with sane default.
- Validation in packaging should check that installed `_bwrap` lands in shell’s `$fpath`.

