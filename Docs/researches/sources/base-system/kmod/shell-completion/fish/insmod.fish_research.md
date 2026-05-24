# Research: sources/base-system/kmod/shell-completion/fish/insmod.fish

Source group: `group-003486-441532c3349d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/kmod/shell-completion/fish/insmod.fish`
- **Purpose:** Fish shell completion definitions for `insmod(8)`; guides option discovery and narrows positional argument suggestions to kernel module files.
- **Important symbols/configuration:**
  - `complete -c insmod -f`: disables default file completion globally for this command.
  - Option completions: `-f/--force`, `--force-modversion`, `--force-vermagic`, `-s/--syslog`, `-v/--verbose`, `-V/--version`, `-h/--help`.
  - Positional arg completion: `complete -c insmod -x -ra "(__fish_complete_suffix .ko .ko.gz .ko.xz .ko.zst)" -k`.
  - Inline TODO/BUG notes document known quality gaps (single-file matching and fish suffix filtering/sorting behavior).
- **Dependencies:** Fish `complete` builtin; Fish helper `__fish_complete_suffix`; module artifacts with `.ko*` suffixes.
- **Integration role:** CLI UX layer for kmod tooling in fish; surfaces high-risk flags with explicit “DANGEROUS” warnings and improves discoverability of acceptable module file formats.
- **Risks/limitations:**
  - Known bug note says fish may over-list completions despite suffix constraints.
  - TODO indicates module parameter completion is missing (`modinfo`-based idea not implemented).
  - Force-related options can cause system instability; completion text warns but does not prevent misuse.
- **Study notes:** The `-x -r -a -k` combination is central here: exclusive argument position + required argument + dynamic candidates + top-priority ordering.

### `sources/base-system/kmod/shell-completion/fish/lsmod.fish`
- **Purpose:** Fish completion script for `lsmod(8)` focused on command flags only.
- **Important symbols/configuration:**
  - `complete -c lsmod -f`: disables generic file completion.
  - Exposed flags: `-s/--syslog`, `-v/--verbose`, `-V/--version`, `-h/--help`.
- **Dependencies:** Fish `complete` builtin; no external command pipelines in this file.
- **Integration role:** Minimal completion surface for a mostly non-argument command; keeps completion noise low while documenting available runtime/diagnostic switches.
- **Risks/limitations:**
  - No positional argument support by design (consistent with snippet).
  - No dynamic context logic; purely static options.
- **Study notes:** This file is a baseline/simple template compared with `insmod` and `rmmod`; useful for consistency checks across kmod fish completions.

### `sources/base-system/kmod/shell-completion/fish/rmmod.fish`
- **Purpose:** Fish completion definitions for `rmmod(8)` including dynamic module-name suggestions for unload targets.
- **Important symbols/configuration:**
  - `complete -c rmmod -f`: disable default file completion.
  - Option completions: `-f/--force`, `-s/--syslog`, `-v/--verbose`, `-V/--version`, `-h/--help`.
  - Dynamic argument list: `complete -c rmmod -x -ra "(lsmod | cut -f1 -d' ')"` to suggest loaded module names.
- **Dependencies:** Fish `complete`; external commands `lsmod` and `cut`; output format assumptions of `lsmod`.
- **Integration role:** Connects completion to live kernel module state so unload targets are practical and context-aware.
- **Risks/limitations:**
  - Parsing with `cut -d' ' -f1` is fragile if spacing is irregular; whitespace normalization assumptions may fail.
  - Includes `--force` with crash risk warning but no additional safety gating.
- **Study notes:** Dynamic completions here rely on shell pipeline execution at completion time; correctness depends on `lsmod` output stability and locale/format behavior.

