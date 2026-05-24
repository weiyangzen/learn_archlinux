# Research: sources/virtualization-containers/podman/completions/bash/podman-remote

Source group: `group-034592-a67c4dae77b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/completions/bash/podman`

- **Purpose**
  - Generated Bash completion entrypoint for `podman` (Cobra v2 style).
  - Delegates actual completion logic to the CLI itself via `podman __complete ...`, then post-processes results for Bash behavior.

- **Important symbols / configuration**
  - `__start_podman`: main completion hook registered by `complete -F`.
  - `__podman_get_completion_results`: builds/evals completion request and parses trailing `:<directive>` bitmask.
  - `__podman_process_completion_results`: applies Cobra shell directives (`NoSpace`, `NoFileComp`, `FilterFileExt`, `FilterDirs`, `KeepOrder`, `Error`).
  - Active help path: `__podman_extract_activeHelp`, `__podman_handle_activeHelp`, `_activeHelp_ ` marker.
  - Formatting/escaping path: `__podman_handle_standard_completion_case`, `__podman_format_comp_descriptions`, `__podman_handle_special_char`.
  - Key env/shell vars: `BASH_COMP_DEBUG_FILE`, `COMP_TYPE`, `COMP_WORDBREAKS`, `COMP_LINE`, `PS1`, `COLUMNS`.
  - Bash compatibility fallback: local `__podman_init_completion` if `_init_completion` is unavailable (notably Bash 3/macOS).

- **Dependencies**
  - External command: `podman` with `__complete` support.
  - Bash-completion helpers: `_init_completion` or `_get_comp_words_by_ref`, `_filedir`.
  - Bash builtins/features: `compopt`, `compgen`, array semantics, `${PS1@P}` (4.4+ guarded).

- **Integration role**
  - Thin adapter between Bash completion API and Podman’s dynamic completion engine.
  - Ensures shell-appropriate UX (spacing, order, descriptions, file fallback, ActiveHelp printing).

- **Risks / edge cases**
  - Uses `eval "${requestComp}"`; input comes from typed command tokens, so quoting/injection safety relies on upstream generation and shell parsing assumptions.
  - Directive parsing assumes final colon-suffixed integer; malformed output can degrade completion behavior.
  - Behavior differs across Bash versions (`COMP_TYPE` missing in v3, `nosort` unsupported pre-4.4).
  - Script is generated; drift between script and installed Podman binary/Cobra behavior can cause subtle mismatches.

- **Study notes**
  - This is largely standard Cobra-generated Bash V2 completion scaffolding.
  - Most “business logic” lives in Podman’s Go completion handlers, not this script.
  - Good validation points: flag completion with `=`, ActiveHelp display modes, directory/file filtering directives, single-vs-multiple completion escaping.

---

## `sources/virtualization-containers/podman/completions/bash/podman-remote`

- **Purpose**
  - Same completion framework as above, scoped to `podman-remote`.
  - Calls `podman-remote __complete ...` and adapts responses into Bash `COMPREPLY`.

- **Important symbols / configuration**
  - Main hook: `__start_podman-remote`, registered for `podman-remote`.
  - Same directive handling, ActiveHelp parsing, completion formatting, and special-char handling as `podman`.
  - Uses same compatibility and environment controls (`BASH_COMP_DEBUG_FILE`, `COMP_TYPE`, `COLUMNS`, etc.).

- **Dependencies**
  - External command: `podman-remote` with `__complete`.
  - Same bash-completion/runtime dependencies: `_init_completion` / `_get_comp_words_by_ref`, `_filedir`, `compopt`, `compgen`.

- **Integration role**
  - Dedicated completion shim for the remote client command name, preserving alias/word handling and Cobra directive semantics in Bash.

- **Risks / edge cases**
  - Same `eval`/quoting and directive-parse assumptions as `podman`.
  - Near-duplicate generated script increases maintenance risk if one file is regenerated and the other is not.
  - Bash-version variance and fallback behavior remain relevant.

- **Study notes**
  - Functionally a name-prefixed clone of `podman` completion script.
  - For source research, treat both files as generated artifacts from a common template with command-specific binding only.

