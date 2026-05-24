# Research: sources/virtualization-containers/distrobox/completions/zsh/_distrobox_running_containers

Source group: `group-029493-afa9464dd231`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/distrobox/completions/zsh/_distrobox`
- **Purpose:** Top-level `distrobox` zsh completion dispatcher; defines supported subcommands and routes argument completion by first token.
- **Important symbols/config:** `_distrobox_commands`, `_arguments -C '1: :_distrobox_commands' '*:: :->args'`, `case $line[1]` dispatch.
- **Dependencies:** zsh completion builtins (`_arguments`, `_describe`), subcommand completion functions (`_distrobox-create`, `_distrobox-enter`, etc.) expected on `$fpath`.
- **Integration role:** Entry point for user typing `distrobox <TAB>`; delegates deeper completion to command-specific scripts.
- **Risks:** Command list can drift from actual CLI; missing handlers silently reduce completion quality; `version` intentionally has no extra args.
- **Study notes:** Central map of currently exposed subcommands (`assemble`, `create`, `enter`, `list/ls`, `rm`, `stop`, `upgrade`, `ephemeral`, `generate-entry`, `version`).

## `sources/virtualization-containers/distrobox/completions/zsh/_distrobox-assemble`
- **Purpose:** Completion for batch manifest operations (`distrobox-assemble`).
- **Important symbols/config:** Positional `1:command:(create rm)` and options `--file`, `--name`, `--replace`, `--dry-run`, `--verbose`, `--version`.
- **Dependencies:** `_arguments`, `_files`; no runtime container query.
- **Integration role:** Covers standalone `distrobox-assemble` binary, not subcommand routing from `_distrobox`.
- **Risks:** `--name` completion is free-text (no manifest entry extraction), so low guidance for large manifests.
- **Study notes:** Good reference for INI/manifest-oriented workflow and destructive toggle (`rm` + `--replace`).

## `sources/virtualization-containers/distrobox/completions/zsh/_distrobox-create`
- **Purpose:** Completion for creating persistent distroboxes with image, namespace, and setup options.
- **Important symbols/config:** `_distrobox-create` function, large `options` array, image completion via `_distrobox_images`, flags like `--unshare-*`, `--nvidia`, `--init-hooks`, long safety-bypass flag.
- **Dependencies:** zsh `_arguments`, `_files`, helper `_distrobox_images`.
- **Integration role:** Used both directly and through top-level `_distrobox` `create` dispatch.
- **Risks:** Broad option surface can diverge from CLI; some arguments are raw text (`flags`, `package`, hooks) with no validation.
- **Study notes:** Mirrors nearly full create API; useful source of documented flag semantics.

## `sources/virtualization-containers/distrobox/completions/zsh/_distrobox-enter`
- **Purpose:** Completion for entering containers and optionally executing command payloads.
- **Important symbols/config:** `_db_cc` runtime list extraction via `distrobox list | sed/awk`; options include `--name`, `--`, `--no-tty`, `--no-workdir`, `--root`.
- **Dependencies:** External commands `distrobox`, `sed`, `awk`; helper `_distrobox_containers`; zsh `_command_names`.
- **Integration role:** Provides container-aware completion when containers exist, fallback to options-only otherwise.
- **Risks:** Parsing table output is brittle to format changes/localization; completion executes shell pipeline on each invocation.
- **Study notes:** Demonstrates dynamic “existence-aware” behavior pattern reused by several scripts.

## `sources/virtualization-containers/distrobox/completions/zsh/_distrobox-ephemeral`
- **Purpose:** Completion for temporary auto-destroyed containers; largely create-like interface.
- **Important symbols/config:** `_distrobox-ephemeral` with option set nearly identical to `_distrobox-create`.
- **Dependencies:** `_distrobox_images`, `_files`, `_arguments`.
- **Integration role:** Bound to `distrobox ephemeral` path from main dispatcher.
- **Risks:** Duplication with create completion increases maintenance drift risk.
- **Study notes:** Candidate for shared option-definition refactor with `_distrobox-create`.

## `sources/virtualization-containers/distrobox/completions/zsh/_distrobox-export`
- **Purpose:** Completion for exporting applications/binaries from container to host.
- **Important symbols/config:** Mutually exclusive item selectors `--app` / `--bin`, deletion mode, labeling/path options, listing modes, `--sudo`.
- **Dependencies:** `_arguments`, `_files`.
- **Integration role:** Standalone completion for `distrobox-export`.
- **Risks:** No container-name argument handling here, implying context may come from command usage outside this snippet.
- **Study notes:** Highlights host-integration surface (`--export-path`, `--list-binaries`, enter/extra flags).

## `sources/virtualization-containers/distrobox/completions/zsh/_distrobox-generate-entry`
- **Purpose:** Completion for generating/removing desktop entries for containers.
- **Important symbols/config:** Dynamic `_db_cc` detection; options `--all`, `--delete`, `--icon`, `--root`.
- **Dependencies:** `distrobox list`, `sed`, `awk`, helper `_distrobox_containers`.
- **Integration role:** Used by top-level `generate-entry` subcommand to expose desktop integration workflow.
- **Risks:** `--icon` spec `(auto _files)` is unusual and may not complete file paths as intended.
- **Study notes:** Another example of conditional completion based on runtime container inventory.

## `sources/virtualization-containers/distrobox/completions/zsh/_distrobox-host-exec`
- **Purpose:** Completion for host command execution bridge from inside container.
- **Important symbols/config:** `*:command:_command`, plus `--yes` install-confirm bypass for `host-spawn`.
- **Dependencies:** zsh `_command`, `_arguments`.
- **Integration role:** Standalone helper command completion.
- **Risks:** Command completion is broad and host-context dependent; little guardrail on argument placement.
- **Study notes:** Small but important interoperability tool in distrobox UX.

## `sources/virtualization-containers/distrobox/completions/zsh/_distrobox-init`
- **Purpose:** Completion for internal init workflow (explicitly “not to be launched manually”).
- **Important symbols/config:** Identity/home parameters (`--name`, `--user`, `--group`, `--home`), upgrade/init toggles, trailing command passthrough `--: ... :_command`.
- **Dependencies:** `_arguments`, `_files`, `_command`.
- **Integration role:** Supports lower-level command invoked by distrobox internals/scripts.
- **Risks:** Exposing internal command in completions can encourage unsupported manual use.
- **Study notes:** Useful for understanding bootstrap contract fields passed into container setup.

## `sources/virtualization-containers/distrobox/completions/zsh/_distrobox-list`
- **Purpose:** Completion for listing containers.
- **Important symbols/config:** Minimal options: `--no-color`, `--root`, `--verbose`, `--version`.
- **Dependencies:** `_arguments`.
- **Integration role:** Used for `list` and `ls` aliases via top-level dispatcher.
- **Risks:** Very low; only static flags.
- **Study notes:** Baseline simple completion definition.

## `sources/virtualization-containers/distrobox/completions/zsh/_distrobox-rm`
- **Purpose:** Completion for container deletion.
- **Important symbols/config:** Dynamic container detection `_db_cc`; options `--all`, `--force`, `--rm-home`, `--root`.
- **Dependencies:** `distrobox list` + `sed/awk`; helper `_distrobox_containers`.
- **Integration role:** Enables target-container completion and safe fallback when no containers exist.
- **Risks:** Runtime parsing fragility; destructive command completion should stay accurate to avoid accidental deletions.
- **Study notes:** Consistent pattern with `generate-entry`/`upgrade` for conditional argument UX.

## `sources/virtualization-containers/distrobox/completions/zsh/_distrobox-stop`
- **Purpose:** Completion for stopping running containers.
- **Important symbols/config:** `_db_rcc` computed from `distrobox list` status column matching `/Up/`; options include `--all`, `--yes`.
- **Dependencies:** `distrobox`, `awk`; helper `_distrobox_running_containers`.
- **Integration role:** Narrows container targets to running set, improving correctness versus generic container completion.
- **Risks:** Depends on exact “Up” status text in list output; localization/format changes can break filtering.
- **Study notes:** Best example of state-filtered completion (running-only).

## `sources/virtualization-containers/distrobox/completions/zsh/_distrobox-upgrade`
- **Purpose:** Completion for package-manager upgrade across containers.
- **Important symbols/config:** `--all`, `--running`, `--root`, dynamic container presence check.
- **Dependencies:** `distrobox list` parsing and `_distrobox_containers`.
- **Integration role:** Supports scoped upgrades (explicit containers or global flags).
- **Risks:** Same table-parsing brittleness and repeated pipeline overhead.
- **Study notes:** “Upgrade all vs selected” behavior reflected cleanly in completion surface.

## `sources/virtualization-containers/distrobox/completions/zsh/_distrobox_containers`
- **Purpose:** Shared helper to complete all container names.
- **Important symbols/config:** `_distrobox_containers` collects names from `distrobox list` column 2 and `_describe`s them.
- **Dependencies:** `distrobox`, `sed`, `awk`, zsh `_describe`.
- **Integration role:** Reused by multiple command completion scripts to avoid duplicated completion listing logic.
- **Risks:** Core shared dependency; if parsing fails, many completions degrade at once.
- **Study notes:** Key abstraction point despite simple implementation.

## `sources/virtualization-containers/distrobox/completions/zsh/_distrobox_images`
- **Purpose:** Shared helper to complete compatible base images.
- **Important symbols/config:** Calls `distrobox-create --compatibility`, feeds non-empty lines into `_wanted ... compadd`.
- **Dependencies:** `distrobox-create`, `awk`, zsh `_wanted/compadd`.
- **Integration role:** Powers image suggestions in create/ephemeral flows.
- **Risks:** Executes external command on completion; slow or failing compatibility query impacts UX.
- **Study notes:** Better than static image list; reflects runtime-supported images.

## `sources/virtualization-containers/distrobox/completions/zsh/_distrobox_running_containers`
- **Purpose:** Shared helper to complete only running containers.
- **Important symbols/config:** Filters `distrobox list` where status column matches `/Up/`, then `_describe` if non-empty.
- **Dependencies:** `distrobox`, `awk`, `_describe`.
- **Integration role:** Used by stop-like commands needing live-state targets.
- **Risks:** Same status-text coupling risk; no explicit fallback output when empty.
- **Study notes:** Lightweight state-aware variant of `_distrobox_containers`; good candidate for centralizing status parsing logic.

