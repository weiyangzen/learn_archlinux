# Research: sources/virtualization-containers/runc/contrib/completions/bash/runc

Source group: `group-037023-30c0aadb6f6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/contrib/completions/bash/runc`

**Purpose**
- Bash completion script for `runc`, covering subcommands, flags, enum-like values (e.g., log format, cgroup mode), environment-variable completion, container IDs, signals, capabilities, and filesystem paths.

**Important Symbols / Configuration**
- `_runc`: entrypoint registered by `complete -F _runc runc`; parses current command line and dispatches to `_runc_<command>`.
- `_runc_runc`: handles top-level `runc` global options and first subcommand completion.
- Per-command handlers (`_runc_exec`, `_runc_run`, `_runc_restore`, etc.): define `boolean_options` and `options_with_args`, then branch by `prev`/`cur`.
- `__runc_pos_first_nonflag`, `__runc_to_alternatives`, `__runc_to_extglob`: helpers for positional parsing and pattern building.
- `__runc_list_all`: resolves container names/IDs dynamically via `runc list -q`.
- `__runc_complete_capabilities`: hardcoded Linux capability list (includes manually added `ALL`).
- Extglob handling: script snapshots and restores `shopt extglob` both globally and inside `_runc`.

**Dependencies**
- Bash completion environment (`_get_comp_words_by_ref`, `_filedir`, `compgen`, `complete`, optional `compopt`).
- External commands: `runc`, `kill`, `xargs`, `grep`.
- Runtime behavior depends on local shell version/features and current container runtime state.

**Integration Role**
- Ships under `contrib/completions/bash`; intended for installation into system/user bash-completion paths.
- Improves CLI ergonomics and reduces input errors by constraining valid options/values per subcommand.
- Acts as a manually maintained compatibility layer with evolving `runc` CLI flags.

**Risks / Gaps**
- Drift risk: many flag lists are hardcoded; changes in `runc` CLI can silently desync completion.
- Known parser limitation is documented: subcommand detection can false-match when option arguments equal subcommand names.
- Several handlers reference `$options_with_args` without defining it (`pause`, `delete`, `resume`, `state`, `start`), indicating copy/paste fragility.
- Typo risk in options (`--detatch` in `_runc_run` looks suspicious).
- `__runc_subcommands` exists but appears unused in this file, suggesting dead/legacy logic.
- Dynamic completion (`runc list -q`) can be slow or fail in broken runtime contexts.

**Study Notes**
- Validate against current `runc --help` output to identify stale/incorrect flags.
- Add automated checks (e.g., shellcheck + lightweight completion tests) to catch typos/undefined option groups.
- Consider generating option tables from source/help text to reduce manual maintenance burden.

