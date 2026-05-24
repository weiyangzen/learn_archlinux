# Research: sources/virtualization-containers/podman/completions/powershell/podman-remote.ps1

Source group: `group-034594-62a017b1457d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/completions/powershell/podman-remote.ps1`
- **Purpose**: Registers PowerShell tab completion for `podman-remote` by delegating completion logic to `podman-remote __complete ...`, then converts returned candidates/directives into `CompletionResult` objects.
- **Important symbols/configuration**:
  - `__podman-remote_debug`: optional debug logger controlled by `BASH_COMP_DEBUG_FILE`.
  - `__podman-remote_escapeStringWithSpecialChars`: escapes shell-special characters before insertion.
  - `__podman_remoteCompleterBlock`: main completion scriptblock.
  - Directive bit flags: `Error(1)`, `NoSpace(2)`, `NoFileComp(4)`, `FilterFileExt(8)`, `FilterDirs(16)`, `KeepOrder(32)`.
  - `PODMAN_REMOTE_ACTIVE_HELP=0`: disables ActiveHelp during completion.
  - PS version handling for empty-argument forwarding (`"`"`"` vs `""`) across pre/post PS 7.2/7.3 argument-passing modes.
- **Dependencies**:
  - External executable: `podman-remote` with `__complete` support.
  - PowerShell runtime APIs: `Register-ArgumentCompleter`, `Invoke-Expression`, `Get-PSReadLineKeyHandler`, `CompletionResult`, `ExperimentalFeature`.
- **Integration role**: Shell UX adapter between PowerShell and Podman’s generated completion protocol; applies filtering/sorting/formatting and behavior differences for `Complete`, `MenuComplete`, and `TabCompleteNext`.
- **Risks / caveats**:
  - Uses `Invoke-Expression` on constructed command text; correctness depends on safe argument construction/escaping.
  - Assumes last output line is directive; malformed output could break parsing.
  - `FilterFileExt`/`FilterDirs` explicitly unsupported and returns early.
  - File is generated; manual edits are likely overwritten.
- **Study notes**:
  - Cursor truncation logic is important for mid-line completion.
  - Equal-sign flag path (`--flag=value`) is handled by split/rejoin around completion.
  - `NoFileComp` empty-string fallback prevents unwanted path completion when no matches.

### FILE: `sources/virtualization-containers/podman/completions/powershell/podman.ps1`
- **Purpose**: Same completion engine pattern as above, but for local `podman` command (`Register-ArgumentCompleter -CommandName 'podman'`).
- **Important symbols/configuration**:
  - `__podman_debug`, `__podman_escapeStringWithSpecialChars`, `__podmanCompleterBlock`.
  - Same shell-completion directive bitmask and parsing flow.
  - Sets `PODMAN_ACTIVE_HELP=0` (non-remote variant).
  - Same PS-version conditional behavior for passing a trailing empty argument.
- **Dependencies**:
  - External executable: `podman` implementing `__complete`.
  - Same PowerShell/PSReadLine and completion object dependencies as remote script.
- **Integration role**: Primary PowerShell completion entrypoint for Podman CLI; transforms Podman completion protocol into PowerShell-native completion behavior and display formatting.
- **Risks / caveats**:
  - Same `Invoke-Expression` execution and output-shape assumptions.
  - Unsupported file-extension/dir filter directives may reduce fidelity vs shells with native support.
  - Generated artifact; should be regenerated from Podman rather than hand-maintained.
- **Study notes**:
  - Script is nearly isomorphic to `podman-remote.ps1`; key diffs are command name, helper symbol names, and ActiveHelp env var.
  - Good candidate for comparative reading when debugging completion issues between local and remote Podman flows.

