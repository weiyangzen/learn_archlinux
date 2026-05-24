# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/completion/completion.go

Source group: `group-027912-374ae6ed950f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/completion/completion.go`

### Purpose
Utility layer for Cobra shell completion in Podman/Buildah CLI code. It centralizes reusable completion handlers for common flags/args (capabilities, subuid/subgid names, platform/arch/OS, JSON format) and a helper to register flag completion functions in bulk.

### Important symbols / configuration
- `type FlagCompletions map[string]func(...)`: registry shape for per-flag completion callbacks.
- `CompleteCommandFlags(cmd, flags)`: iterates map and registers each function via `cmd.RegisterFlagCompletionFunc`; errors are intentionally ignored (`_ =`).
- `AutocompleteNone` / `AutocompleteDefault`: explicit completion directives to disable file completion or allow default shell behavior.
- `AutocompleteCapabilities`:
  - pulls values from `capabilities.AllCapabilities()`.
  - preserves user-typed case style (lowercase input yields lowercase suggestions).
  - trims `CAP_` prefix unless input starts with `CA`/`ca`.
  - appends special token `capabilities.All`.
- `autocompleteSubIDName(filename)`: shared parser for `/etc/subuid` and `/etc/subgid`; returns first `:`-separated field per line (name).
- `AutocompleteSubgidName` / `AutocompleteSubuidName`: fixed-path wrappers.
- Static option completers: `AutocompletePlatform`, `AutocompleteArch`, `AutocompleteOS`, `AutocompleteJSONFormat`.
- `AutocompleteOneArg`: allows default behavior after first arg exists; otherwise disables file completion.

### Dependencies
- Stdlib: `bufio`, `os`, `strings`, `unicode`.
- External:
  - `github.com/spf13/cobra` (completion API + `ShellCompDirective`).
  - `go.podman.io/common/pkg/capabilities` (capability list and `ALL` token).

### Integration role
Vendored shared component likely consumed by many command packages to keep completion behavior consistent. It reduces duplication and standardizes completion directives/values across CLI flags in container tooling.

### Risks / edge cases
- Registration errors from `RegisterFlagCompletionFunc` are swallowed; misconfigured flag names may fail silently.
- `autocompleteSubIDName` trusts file format and does not filter empty/comment lines, so completions may include empty or invalid entries if files are malformed.
- Hardcoded platform/arch/OS lists can drift from actual runtime support over time.
- Capability prefix trimming assumes all capability names begin with `CAP_` (currently true for Linux caps).
- On systems without readable `/etc/subuid` or `/etc/subgid`, completion returns `ShellCompDirectiveError`.

### Study notes
- This file is about UX/completion behavior, not enforcement/validation; command handlers must still validate inputs.
- Key Cobra concept here: return `([]string, ShellCompDirective)` to control both candidate values and shell fallback behavior.
- For extending completions, follow the pattern: pure function + `ShellCompDirectiveNoFileComp` unless path completion is desired.

