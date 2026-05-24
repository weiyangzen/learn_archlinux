# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/completion/completion.go

Source group: `group-035618-eada12f22027`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/completion/completion.go`

### Purpose
Provides reusable Cobra shell-completion helpers for Podman/common CLI flags and args, including generic directives, Linux capability completion, subuid/subgid name completion, platform/arch/OS lists, and simple format/arg behaviors.

### Important symbols and configuration
- `type FlagCompletions map[string]func(...)`: map of flag names to Cobra completion callbacks.
- `CompleteCommandFlags(cmd, flags)`: bulk-registers completion handlers via `cmd.RegisterFlagCompletionFunc`.
- `AutocompleteNone` / `AutocompleteDefault`: directive-only helpers to disable or allow default file/path completion.
- `AutocompleteCapabilities`:
  - Reads full capability set from `capabilities.AllCapabilities()`.
  - Case behavior: returns lowercase completions if user starts lowercase.
  - Prefix behavior: trims `CAP_` unless input starts with `CA`/`ca`.
  - Adds `capabilities.All` token (e.g., `ALL`) as valid completion.
- `autocompleteSubIDName(filename)`:
  - Reads `/etc/subuid` or `/etc/subgid`, splits each line at `:`, returns first field (name).
  - Returns `ShellCompDirectiveError` on open/scan failure.
- `AutocompleteSubgidName` / `AutocompleteSubuidName`: wrappers for `/etc/subgid` and `/etc/subuid`.
- Static completion lists:
  - `AutocompletePlatform` (`os/arch` combos),
  - `AutocompleteArch`,
  - `AutocompleteOS`,
  - `AutocompleteJSONFormat` (`json`).
- `AutocompleteOneArg`: allows default completion only after exactly one arg is present; otherwise disables file completion.

### Dependencies
- Stdlib: `bufio`, `os`, `strings`, `unicode`.
- External:
  - `github.com/spf13/cobra` (completion callback signatures/directives).
  - `go.podman.io/common/pkg/capabilities` (capability source + `All` constant).

### Integration role
This file is an adapter layer between Podman command definitions and Cobra completion plumbing. Commands can import these functions and wire them into `ValidArgsFunction` and flag completion registration to keep completion behavior consistent across the CLI.

### Risks / edge cases
- `CompleteCommandFlags` ignores registration errors (`_ = ...`), so mis-registered flags fail silently.
- Subuid/subgid completion depends on host files existing/readable; errors degrade completion with `ShellCompDirectiveError`.
- Hardcoded platform/arch/OS lists may drift from actual runtime/build support if upstream support changes.
- `AutocompleteOneArg` behavior is easy to misread: it re-enables default completion only at `len(args)==1`.

### Study notes
- Understand Cobra `ShellCompDirective*` semantics first; most behavior is directive-driven.
- Capability completion has subtle UX logic (case-preserving and `CAP_` trimming) worth preserving in refactors.
- If auditing CLI UX, check where these functions are assigned to flags/commands to verify intended argument count and file-completion behavior.

