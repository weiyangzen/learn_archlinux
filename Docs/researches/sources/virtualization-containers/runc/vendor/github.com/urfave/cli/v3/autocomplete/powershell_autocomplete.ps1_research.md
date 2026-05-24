# Research: sources/virtualization-containers/runc/vendor/github.com/urfave/cli/v3/autocomplete/powershell_autocomplete.ps1

Source group: `group-037132-bc69328119c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/urfave/cli/v3/autocomplete/bash_autocomplete`

- **Purpose**
  - Bash completion shim/template for `urfave/cli v3` apps. It asks the target CLI to emit candidates via `--generate-shell-completion`, then converts output into `COMPREPLY`.
  - Script is template-based (`%[1]s` placeholder) and gets command-specific names during generation.

- **Important symbols / behavior**
  - `__<cmd>_init_completion`: compatibility wrapper; uses `_comp_initialize` when available, otherwise `_get_comp_words_by_ref` (Bash 3 fallback path).
  - `__<cmd>_build_completion_request`: builds command string with `--generate-shell-completion`; includes current token when token starts with `-` (flag completion context).
  - `__<cmd>_find_description_for`: linear lookup in parallel arrays (`__cli_completion_tokens`, `__cli_completion_descriptions`) to avoid associative arrays (Bash 3 constraint).
  - `__<cmd>_bash_autocomplete`: main completer; parses `token:description` lines, computes aligned display for listing mode (`COMP_TYPE=63`), otherwise returns raw token matches.
  - `complete -o bashdefault -o default -o nospace -F __<cmd>_bash_autocomplete <cmd>` registers completion.

- **Dependencies**
  - Bash completion internals: `COMP_WORDS`, `COMP_CWORD`, `COMPREPLY`, `compgen`, and optionally `_comp_initialize` / `_get_comp_words_by_ref`.
  - Target CLI must support `--generate-shell-completion` and emit predictable line format.

- **Integration role**
  - Acts as shell-side adapter between bash completion protocol and CLI-generated completions.
  - Vendor location indicates this is reused infra for tools in `runc` dependency tree, not `runc`-specific logic.

- **Risks / edge cases**
  - Uses `eval "${request_comp}"`; malformed or hostile token content may create quoting/injection risk if command line data is not safely represented.
  - Splitting on first `:` means tokens/descriptions containing `:` can be ambiguous.
  - `matches=( $(compgen ... ) )` relies on word splitting; unusual whitespace in candidates may break.
  - Global arrays (`__cli_completion_*`) are not namespaced per invocation beyond script scope.

- **Study notes**
  - Key compatibility design: Bash 3 support drives array strategy and helper fallback.
  - Completion UX enhancement is explicit: second-tab listing pads token and appends description.

---

### FILE: `sources/virtualization-containers/runc/vendor/github.com/urfave/cli/v3/autocomplete/fish_autocomplete`

- **Purpose**
  - Fish completion template invoking the CLI’s `--generate-shell-completion` output and translating it into fish `complete` candidates.

- **Important symbols / behavior**
  - `function __<cmd>_perform_completion`: gathers current command args (`commandline -opc`) and current token (`commandline -ct`), executes completion request, strips trailing empty lines, filters out lines matching `<cmd>*`, and formats `token:description` as `token<TAB>description`.
  - `complete -c <cmd> -e`: clears existing completions.
  - `complete -c <cmd> -f -a '(__<cmd>_perform_completion)'`: registers dynamic provider.

- **Dependencies**
  - Fish builtins: `commandline`, `string`, `complete`, list slicing semantics.
  - CLI support for `--generate-shell-completion`.

- **Integration role**
  - Fish-native wrapper around a shared backend completion contract (same token/description protocol used by other shells).

- **Risks / edge cases**
  - Command execution uses positional reconstruction (`$args[1] $args[2..-1] ...`); assumptions about tokenization and quoting may fail for exotic argument content.
  - Prefix filter `if not string match -q -- "%[1]s*" $line` may accidentally drop valid completions starting with command name.
  - Same colon-splitting ambiguity as other scripts.

- **Study notes**
  - Fish output format uses tab-delimited description, matching fish completion display conventions.
  - The script explicitly cleans previous completion definitions to avoid duplicate registration conflicts.

---

### FILE: `sources/virtualization-containers/runc/vendor/github.com/urfave/cli/v3/autocomplete/powershell_autocomplete.ps1`

- **Purpose**
  - PowerShell native argument completer registration script derived from script filename (`<cmd>.ps1`).

- **Important symbols / behavior**
  - `$name = $fn -replace "(.*)\.ps1$", '$1'`: derives command name.
  - `Register-ArgumentCompleter -Native -CommandName $name -ScriptBlock { ... }`: installs completion handler.
  - Inside handler:
    - Builds `$other = "$wordToComplete --generate-shell-completion"`.
    - `Invoke-Expression $other` to fetch candidates.
    - Splits each line on first `:` and returns `CompletionResult` with description where available.

- **Dependencies**
  - PowerShell completion APIs (`Register-ArgumentCompleter`, `CompletionResult`).
  - CLI support for `--generate-shell-completion`.

- **Integration role**
  - Bridges CLI-generated suggestions into PowerShell’s native completion model (`ParameterValue` type).

- **Risks / edge cases**
  - `Invoke-Expression` on constructed string is injection-prone if completion input is untrusted or contains special PS syntax.
  - Only uses `$wordToComplete`; may ignore fuller argument context needed for context-aware completion.
  - Colon parsing ambiguity remains.

- **Study notes**
  - Compared to bash/fish/zsh, this script is minimal and may provide less context fidelity for complex subcommand trees.

---

### FILE: `sources/virtualization-containers/runc/vendor/github.com/urfave/cli/v3/autocomplete/zsh_autocomplete`

- **Purpose**
  - Zsh completion template (`#compdef`) that executes CLI completion backend and feeds `_describe` or `_files`.

- **Important symbols / behavior**
  - `compdef _<cmd> <cmd>` binds completer.
  - `_<cmd>()`:
    - Uses `words[-1]` as current token.
    - If token starts `-`, invokes completion with current token included; otherwise requests subcommand-style completions.
    - Captures multiline results into array via `"${(@f)$(...)}"`.
    - `_describe 'values' opts` when candidates exist, fallback `_files`.
  - Guard:
    - `if [ "$funcstack[1]" = "_<cmd>" ]; then _<cmd>; fi`
    - Avoids running completer when script is sourced/eval’ed (issue-linked behavior).

- **Dependencies**
  - Zsh completion system (`compdef`, `_describe`, `_files`, special arrays like `words`, `funcstack`).
  - CLI support for `--generate-shell-completion`.

- **Integration role**
  - Zsh-specific frontend for the same cross-shell completion protocol.

- **Risks / edge cases**
  - Dynamic command execution with `${words[@]...}` can be fragile with quoting/special characters.
  - Uses generic `_describe 'values' opts`; less structured grouping than richer zsh completion specs.
  - Colon-delimited candidate protocol may still be lossy if payload contains colons.

- **Study notes**
  - Includes explicit anti-footgun guard for sourcing behavior; this is a practical integration fix tied to upstream issue history.

