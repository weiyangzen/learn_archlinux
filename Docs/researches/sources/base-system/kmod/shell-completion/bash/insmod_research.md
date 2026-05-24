# Research: sources/base-system/kmod/shell-completion/bash/insmod

Source group: `group-003485-a4c018ca585e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/kmod/shell-completion/bash/insmod`
- **Purpose**: Bash completion for `insmod(8)` options and module file arguments.
- **Important symbols/config**:
  - `_insmod()`: main completion function.
  - `opts` associative array maps long options to short aliases (e.g., `force -> f`, `help -> h`).
  - Branching by token shape: `--*` (long opts), `-*` (short opts), otherwise file completion.
  - `_filedir '@(ko?(.gz|.xz|.zst))'`: suggests kernel module files (`.ko`, optional compression suffix).
- **Dependencies**:
  - Bash programmable completion vars (`COMP_WORDS`, `COMP_CWORD`, `COMPREPLY`).
  - `compgen`.
  - `_filedir` helper from bash-completion framework.
- **Integration role**: Attached via `complete -F _insmod insmod`; gives command-local completion behavior.
- **Risks / gaps**:
  - TODOs are unresolved: only file suggestion, no module parameter completion.
  - File completion may suggest multiple files although `insmod` effectively needs one module path.
  - Short-option path for combined flags (`-abc`) is only partially handled.
- **Study notes**:
  - Good example of compact long/short option generation from one mapping.
  - Compare with `rmmod` for argument completion strategy (dynamic list vs file glob).

### `sources/base-system/kmod/shell-completion/bash/kmod`
- **Purpose**: Completion for umbrella `kmod` command, including global opts and verb-specific completion (`help`, `list`, `static-nodes`).
- **Important symbols/config**:
  - `__contains_word()`: membership helper.
  - `__is_opt(short,long)`: detects whether current token is value for an option, including `--opt=value`; mutates global `cur` with `declare -g`.
  - `_kmod_static_nodes()`: subcommand-specific completion; supports:
    - `-o/--output` -> filename completion,
    - `-f/--format` -> `human|tmpfiles|devname`,
    - plus standard option lists with `--opt=` suffix behavior (`-S=`).
  - `_kmod()`: dispatcher:
    - blocks completions after standalone global opts (`-h/--help/-V/--version`),
    - detects verb,
    - dispatches to `_kmod_<verb>` by transforming `-` to `_`.
- **Dependencies**:
  - Bash completion builtins: `compgen`, `compopt`, `declare -F`.
  - Bash dynamic scoping (helpers rely on caller-local `cur`/`prev` variables).
- **Integration role**: Central completion entrypoint for `kmod`; pattern can scale to additional verbs.
- **Risks / gaps**:
  - `COMPREPLY=( $(compgen -W '${OPTS[*]} ${VERBS[*]}' -- "$cur") )` uses single quotes, so arrays likely do **not** expand; may return literal `${OPTS[*]}` text instead of options.
  - `__is_opt` relies on global/local variable coupling (`prev`, `cur`), making behavior fragile if refactored.
  - Only `static-nodes` has verb-specific arg completion currently.
- **Study notes**:
  - Strong reusable dispatcher pattern for multi-verb CLIs.
  - Worth validating the quoted `compgen -W` behavior in shell tests.

### `sources/base-system/kmod/shell-completion/bash/lsmod`
- **Purpose**: Simple option completion for `lsmod(8)`.
- **Important symbols/config**:
  - `_lsmod()` with `opts` associative array: `syslog`, `verbose`, `version`, `help` and short forms.
  - Supports long and short option completion patterns identical to `insmod`/`rmmod`.
- **Dependencies**:
  - Bash programmable completion variables and `compgen`.
- **Integration role**: Minimal completion hook for `lsmod` via `complete -F _lsmod lsmod`.
- **Risks / gaps**:
  - No positional argument completion path (by design, since command typically has no operands).
  - Same combined-short-option limitation pattern as sibling scripts.
- **Study notes**:
  - Useful as the smallest “options-only” completion template in this directory.

### `sources/base-system/kmod/shell-completion/bash/rmmod`
- **Purpose**: Completion for `rmmod(8)` options and module-name operands.
- **Important symbols/config**:
  - `_rmmod()` with `opts` mapping (`force/syslog/verbose/version/help`).
  - Non-option branch builds module candidates from live `lsmod` output:
    - `modules=( $(lsmod | cut -f1 -d' ') )`
    - `compgen -W "${modules[*]}"`.
- **Dependencies**:
  - Bash completion builtins.
  - External `lsmod` and `cut` commands; relies on current kernel module state/output format.
- **Integration role**: Adds practical operand completion for loaded module names, unlike option-only scripts.
- **Risks / gaps**:
  - Parsing `lsmod` via `cut -d' '` is brittle with variable spacing.
  - Header line (`Module`) may be included as a completion candidate.
  - Command substitution with unquoted splitting can mis-handle unusual whitespace.
- **Study notes**:
  - Dynamic completion tied to runtime system state; better UX but more parsing risk than static option tables.

