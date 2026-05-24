# Research: sources/virtualization-containers/podman/completions/fish/podman-remote.fish

Source group: `group-034593-d92fdf64eaee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/completions/fish/podman-remote.fish`

### Purpose
Implements dynamic Fish shell completion for `podman-remote` by delegating completion logic to the CLI itself via `__complete`, then adapting Cobra-style directives to Fish behavior.

### Important symbols / configuration
- `__podman_remote_debug`: optional logging to `$BASH_COMP_DEBUG_FILE`.
- `__podman_remote_perform_completion`:
  - Collects current commandline context (`commandline -opc`, `-ct`).
  - Calls: `PODMAN_REMOTE_ACTIVE_HELP=0 <cmd> __complete ...`.
  - Strips trailing empty lines; splits completion payload vs directive line.
  - Handles `--flag=<TAB>` prefix behavior for Fish.
- Cached execution:
  - `__podman_remote_perform_completion_once`
  - `__podman_remote_clear_perform_completion_once_result`
- Directive processing:
  - `__podman_remote_requires_order_preservation` checks bit `32` (`KeepOrder`).
  - `__podman_remote_prepare_completions` parses directive bits:
    - `1` error
    - `2` nospace
    - `4` no file completion
    - `8` file extension filter (unsupported here)
    - `16` dir filter (unsupported here)
- Completion registration:
  - Removes existing completion handlers: `complete -c podman-remote -e`
  - Re-registers two handlers with/without `-k` based on keep-order.

### Dependencies
- Fish builtins: `commandline`, `complete`, `string`, `math`, `count`, `type`, `set`, `test`.
- External binary availability: `podman-remote` must exist for dynamic completion calls.
- Cobra-compatible `__complete` output format with directive suffix.

### Integration role
Acts as a generated adapter layer between Fish and Podman’s Cobra completion engine; ensures completion results and directive semantics are translated into Fish-compatible behavior and precedence over older completion definitions.

### Risks
- Uses `eval $requestComp`; quoting/escaping errors could break completion in edge input cases.
- If `podman-remote __complete` changes output format, parsing fails.
- Directive-based file filtering (`8`, `16`) is not implemented; falls back to broad file completion.
- Global cache variable may behave unexpectedly if completion lifecycle changes in future Fish versions.

### Study notes
- This is template-generated Cobra/Fish glue; behavior is mostly defined by directive bitmask handling.
- `nospace` workaround (injecting second completion with `.`) is a key Fish-specific hack.
- Good reference point for debugging dynamic completions: inspect `$BASH_COMP_DEBUG_FILE`.

---

## FILE: `sources/virtualization-containers/podman/completions/fish/podman.fish`

### Purpose
Provides the same dynamic Fish completion framework for local `podman` CLI, invoking `podman __complete` and mapping directives to Fish completion output and policy.

### Important symbols / configuration
- Same function structure as remote variant, renamed with `__podman_*`.
- Core invocation string:
  - `PODMAN_ACTIVE_HELP=0 <cmd> __complete ...`
- Same directive parsing and behaviors (`Error`, `NoSpace`, `NoFileComp`, `FilterFileExt`, `FilterDirs`, `KeepOrder`).
- Completion lifecycle:
  - Warm-load existing completion registry via `complete --do-complete "podman "`.
  - Clear old completions and install generated handlers.

### Dependencies
- Same Fish builtin set and Cobra `__complete` contract.
- Requires `podman` binary present for actual completion generation.
- Relies on Fish support for completion conditions (`-n`) and keep-order flag (`-k`).

### Integration role
Primary completion entrypoint for `podman` in Fish; supersedes pre-existing completion scripts and keeps shell-side logic minimal by deferring command intelligence to Podman itself.

### Risks
- Same `eval` and output-contract fragility as remote script.
- Unsupported filter directives force generic file fallback, potentially noisy UX.
- Generated file warning implies manual edits are ephemeral and will be overwritten.

### Study notes
- `podman.fish` and `podman-remote.fish` are near-identical; main deltas are command name and ActiveHelp env var.
- For maintenance/research, treat both as one generated pattern rather than independent custom implementations.
- If completion bugs occur in both files, root cause is likely shared generator/template or CLI `__complete` behavior.

