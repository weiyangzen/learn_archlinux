# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/common/pkg/completion/completion.go

Source group: `group-037463-456f74dbd329`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/common/pkg/completion/completion.go`

### Purpose
Utility layer for Cobra shell completion in Podman/common CLI code. It centralizes reusable completion handlers (flags, capabilities, IDs, platform/arch/OS enums) and standard completion directives.

### Important symbols / configuration
- `type FlagCompletions map[string]func(...)`: map of flag name -> Cobra completion function.
- `CompleteCommandFlags(cmd, flags)`: bulk-registers flag completion callbacks with `cmd.RegisterFlagCompletionFunc`.
- `AutocompleteNone`, `AutocompleteDefault`: wrappers for directive-only behavior (disable file completion vs default shell behavior).
- `AutocompleteCapabilities`:
  - Pulls values from `capabilities.AllCapabilities()`.
  - Case behavior depends on first typed rune (`unicode.IsLower`): lowercases suggestions if user starts lowercase.
  - Trims `CAP_` prefix unless input starts with `CA`/`ca`.
  - Appends special token `capabilities.All` (likely `ALL`).
- `autocompleteSubIDName(filename)`: shared reader for `/etc/subuid` or `/etc/subgid`; parses first `:`-delimited field per line.
- `AutocompleteSubgidName`, `AutocompleteSubuidName`: wrappers over the helper.
- Static enum completers:
  - `AutocompletePlatform` (os/arch tuples),
  - `AutocompleteArch`,
  - `AutocompleteOS`,
  - `AutocompleteJSONFormat` (`json`).
- `AutocompleteOneArg`: allows normal completion for first arg, then blocks with `NoFileComp`.

### Dependencies
- Stdlib: `bufio`, `os`, `strings`, `unicode`.
- External:
  - `github.com/spf13/cobra` (completion API + directives),
  - `go.podman.io/common/pkg/capabilities` (capability lists/constants).

### Integration role
This file is a shared completion toolkit likely imported by multiple commands in the vendored Podman/Skopeo CLI surface. It standardizes completion UX and keeps per-command code smaller by reusing these handlers.

### Risks / edge cases
- `CompleteCommandFlags` ignores registration errors (`_ = ...`), so mis-typed/unknown flag names fail silently.
- `autocompleteSubIDName` returns `ShellCompDirectiveError` if files are unreadable; in restricted/minimal environments completion may degrade.
- SubID parsing does no validation/deduplication and accepts empty/odd lines.
- Static platform/arch/OS lists may drift from real engine support over time.
- `AutocompleteCapabilities` assumes capability names start with `CAP_` (`offset = 4`), which is safe only while that invariant holds.

### Study notes
- Good example of directive-driven Cobra completion design.
- The capability case/prefix adaptation is a small but useful UX pattern for tolerant CLI completion.
- If extending, prefer shared helpers like `autocompleteSubIDName` to avoid duplicated parsing logic.

