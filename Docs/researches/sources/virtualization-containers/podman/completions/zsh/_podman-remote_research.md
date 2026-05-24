# Research: sources/virtualization-containers/podman/completions/zsh/_podman-remote

Source group: `group-034595-4247b8548c7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/completions/zsh/_podman`

- **Purpose**
  - Zsh completion entrypoint for `podman`; bridges zsh completion UI to `podman __complete ...` output.
  - Generated script (`podman completion`) rather than hand-maintained logic.

- **Important symbols / configuration**
  - `#compdef podman` and `compdef _podman podman`: registers completion function.
  - `__podman_debug()`: optional debug logging to `BASH_COMP_DEBUG_FILE`.
  - `_podman()`: main dispatcher.
  - Directive bit flags:
    - `shellCompDirectiveError=1`
    - `shellCompDirectiveNoSpace=2`
    - `shellCompDirectiveNoFileComp=4`
    - `shellCompDirectiveFilterFileExt=8`
    - `shellCompDirectiveFilterDirs=16`
    - `shellCompDirectiveKeepOrder=32`
  - `flagPrefix` handling (`-P ...`) when completing `--flag=value` style tokens.
  - ActiveHelp protocol via `_activeHelp_ ` prefix and delimiter `compadd -x "--"`.

- **Dependencies**
  - External command behavior: `podman __complete`.
  - zsh builtins/features: `compdef`, `setopt BASH_REMATCH`, `compadd`, `_describe`, `_arguments`, `_files`, `pushd/popd`.
  - Uses `eval` for completion request assembly.

- **Integration role**
  - Adapts Podman/Cobra-style completion protocol to zsh semantics:
    - trims `words` to `CURRENT` cursor position,
    - parses trailing `:<directive>` line,
    - maps completion descriptions (TAB to `:`),
    - decides between explicit candidates vs file/dir completion fallback.

- **Risks**
  - `eval ${requestComp}` can be fragile if unusual shell metacharacters appear in tokens.
  - `pushd` into completion-provided directory assumes safe/valid path; failures are mostly suppressed.
  - Generated file may be overwritten by regeneration; local manual edits are not durable.

- **Study notes**
  - This is effectively a generic Cobra zsh completion shim; Podman-specific intelligence lives in the CLI binary’s `__complete` implementation.
  - Behavior is heavily directive-driven; debugging should focus on raw `__complete` output plus parsed directive.

---

### FILE: `sources/virtualization-containers/podman/completions/zsh/_podman-remote`

- **Purpose**
  - Same completion bridge pattern as `_podman`, but for `podman-remote`.

- **Important symbols / configuration**
  - `#compdef podman-remote` and `compdef _podman-remote podman-remote`.
  - `__podman-remote_debug()` and `_podman-remote()` mirror local variant.
  - Same directive bitmask contract and ActiveHelp handling.
  - Same `flagPrefix`, `noSpace`, `keepOrder`, file-extension and directory filtering branches.

- **Dependencies**
  - External command behavior: `podman-remote __complete`.
  - Same zsh completion helpers/builtins as `_podman`.
  - Same `eval`-based command execution path.

- **Integration role**
  - Provides zsh-facing adapter for remote client completion responses, including fallback to `_files` when directives allow.
  - Maintains parity with local Podman completion UX while targeting `podman-remote` command surface.

- **Risks**
  - Same `eval` and directory-switching caveats as `_podman`.
  - Near-duplicate script creates maintenance drift risk if one generated source version changes and the other does not (outside automated regeneration workflows).

- **Study notes**
  - Practically a templated duplicate with symbol renaming (`podman` -> `podman-remote`), so comparative diffs should focus on command name and debug function naming, not algorithmic behavior.

