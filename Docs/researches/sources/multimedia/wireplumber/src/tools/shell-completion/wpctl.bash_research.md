# Research: sources/multimedia/wireplumber/src/tools/shell-completion/wpctl.bash

Source group: `group-026388-248eb536d32d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/wireplumber/src/tools/shell-completion/wpctl.bash`

**Purpose**
- Bash completion handler for `wpctl`, providing command and argument suggestions.

**Important symbols / configuration**
- `_wpctl_pw_defaults()`: suggests PipeWire default aliases (`@DEFAULT_SINK@`, `@DEFAULT_AUDIO_SINK@`, `@DEFAULT_SOURCE@`, `@DEFAULT_AUDIO_SOURCE@`, `@DEFAULT_VIDEO_SOURCE@`).
- `_wpctl()`: main dispatcher; uses `_init_completion -n =` to initialize completion context and treat `=` specially.
- `commands` list includes: `status`, `get-volume`, `inspect`, `set-default`, `set-volume`, `set-mute`, `set-profile`, `set-route`, `clear-default`, `settings`, `set-log-level`, `list`.
- `complete -F _wpctl wpctl`: registers function.

**Dependencies**
- Bash programmable completion (`compgen`, `COMPREPLY`, `COMP_WORDS`, `COMP_CWORD`).
- `_init_completion` from `bash-completion` support scripts.

**Integration role**
- Lightweight static completion path in CLI UX pipeline.
- Encodes command grammar partly via `case $prev` and context check for `list audio|video`.

**Risks / gaps**
- Completion coverage is partial and static for many args (IDs/names not dynamically discovered).
- `clear-default` suggests `0 1 2`; meaning is opaque without matching CLI semantics.
- Drift risk vs real `wpctl` CLI options/subcommands as tool evolves.
- Context logic for `list` subtypes is positional and can break with added flags.

**Study notes**
- Compare this command list with current `wpctl --help` to detect stale entries.
- Check whether defaults aliases are expanded by `wpctl` runtime or only documented tokens.
- Validate behavior when options precede subcommands (may reduce match quality).

---

## `sources/multimedia/wireplumber/src/tools/shell-completion/wpctl.zsh`

**Purpose**
- Zsh completion definition (`#compdef wpctl`) with regex-based argument parsing and optional dynamic node discovery.

**Important symbols / configuration**
- `_wpctl_pw_nodes()`: builds node candidates from `pw-dump | jq` when both tools exist.
  - Filters `PipeWire:Interface:Node`.
  - Emits `id:name` and escapes `:` in names (`gsub(":"; "\\:")`).
  - Offers alternatives: defaults (`@DEFAULT_SINK@ @DEFAULT_SOURCE@`) or discovered node IDs.
- Pattern arrays:
  - `node_id`, `volume`, `toggle`, `set_volume`, `set_mute`.
- `_regex_words` / `_regex_arguments` define command grammar and bind completion.
- Command set here includes: `status`, `get-volume`, `set-default`, `set-volume`, `set-mute`, `set-profile`, `clear-default`.

**Dependencies**
- Zsh completion system (`_describe`, `_alternative`, `_regex_words`, `_regex_arguments`).
- Optional runtime tools for richer completion: `pw-dump`, `jq`.

**Integration role**
- More expressive than Bash variant for value shapes (volume/toggle patterns) and dynamic node lookup.
- Degrades gracefully to default aliases when `pw-dump`/`jq` are unavailable.

**Risks / gaps**
- Potential command drift: fewer subcommands than Bash file (missing e.g. `inspect`, `set-route`, `settings`, `set-log-level`, `list`).
- Defaults list is narrower than Bash (`@DEFAULT_AUDIO_*`, `@DEFAULT_VIDEO_SOURCE@` absent).
- Dynamic completion quality depends on `pw-dump`/`jq` availability and output stability.
- `set-default` description says “default sink”; may be too narrow if CLI supports other targets.

**Study notes**
- Audit parity between Bash and Zsh completion specs; they currently look inconsistent.
- Confirm regex patterns match accepted volume formats in current `wpctl`.
- Test fallback path on systems without `jq` to ensure no noisy errors and usable suggestions.

