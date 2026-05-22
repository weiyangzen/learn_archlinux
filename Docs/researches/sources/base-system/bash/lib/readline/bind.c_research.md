# Research: sources/base-system/bash/lib/readline/bind.c

## Purpose
Primary implementation for Readline key binding, inputrc parsing, variable binding, keymap naming/selection, and dumping of functions/macros/variables.

## Important Symbols / Config
- Exported state/hooks:
  - `Keymap rl_binding_keymap`
  - `rl_macro_print_func_t *rl_macro_display_hook`
  - `const char *rl_readline_name`
- Binding APIs:
  - `rl_bind_key`, `rl_bind_keyseq`, `rl_bind_key_in_map`, `rl_generic_bind`
  - unbind helpers: `rl_unbind_key`, `rl_unbind_function_in_map`, `rl_unbind_command_in_map`
- Translation/introspection:
  - `rl_translate_keyseq`, `rl_untranslate_keyseq`, `_rl_untranslate_macro_value`
  - `rl_function_of_keyseq(_len)`, `rl_trim_arg_from_keyseq`
- Inputrc parsing pipeline:
  - `rl_read_init_file`, `_rl_read_init_file`, `rl_parse_and_bind`
  - parser directives: `$if`, `$else`, `$endif`, `$include`
  - conditional operators support (`==`, `!=`, `<`, `<=`, `>`, `>=`) for `version` and equality checks for variables.
- Variable model:
  - boolean table `boolean_varlist[]` (e.g. `colored-stats`, `force-meta-prefix`, `show-mode-in-prompt`, etc.)
  - string/int table `string_varlist[]` with setters (`sv_editmode`, `sv_bell_style`, `sv_keymap`, `sv_seqtimeout`, etc.)
  - query/bind APIs: `rl_variable_value`, `rl_variable_bind`
- Keymap naming:
  - built-ins (`emacs*`, `vi*`) and runtime extension via `rl_set_keymap_name`.
- Dumpers:
  - `rl_dump_functions`, `rl_dump_macros`, `rl_dump_variables` and corresponding formatter helpers.

## Dependencies
- Internal headers: `rldefs.h`, `rlprivate.h`, `rlshell.h`, `xmalloc.h`, `readline.h`, `history.h`, `posixstat.h`.
- Environment/filesystem: `INPUTRC`, default inputrc paths, `open/read/fstat`.
- Indirect behavior coupling to mode/keymap globals and history configuration.

## Integration Role
This file is the policy and control center for user customization semantics. It bridges external config (`.inputrc`) to runtime key dispatch structures consumed by the core editor/dispatcher.

## Risks
- Parsing complexity: quoting/backslash/control/meta semantics are nuanced; regressions can break user keybindings silently.
- Memory ownership hazards in macro/keymap replacement paths (`ISMACR`, shadow map creation/removal).
- Conditional parser stack (`$if/$else/$endif`) is stateful and can mis-handle malformed files if changed carelessly.
- Feature toggles (`force-meta-prefix`, bracketed paste coupling, visible bell preference) can alter UX globally.

## Study Notes
- `rl_generic_bind` handles keymap shadowing via `ANYOTHERKEY`; important for subsequence behavior.
- `rl_translate_keyseq` supports Bash-like escapes plus Readline-specific `\d` -> RUBOUT and incomplete `\C-`/`\M-` tails.
- `rl_read_init_file` fallback chain: prior file -> `INPUTRC` -> user default -> system default.
- `equivalency` syntax (`:=`) is recognized but current branch returns without action in this snapshot.
