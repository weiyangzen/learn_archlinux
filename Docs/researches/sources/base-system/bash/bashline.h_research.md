# Research: sources/base-system/bash/bashline.h

## Purpose
Public interface for Bash's Readline integration module (`bashline.c`). Declares runtime toggles and completion/editing API used by other Bash components.

## Important symbols/config
- Global state declarations:
  - `bash_readline_initialized`, `hostname_list_initialized`
  - shopt-controlled toggles: `perform_hostname_completion`, `no_empty_command_completion`, `force_fignore`, `dircomplete_spelling`, `dircomplete_expand`, `dircomplete_expand_relpath`, `complete_fullquote`
- Initialization/reset APIs:
  - `posix_readline_initialize`, `initialize_readline`, `bashline_reset`, `bashline_reinitialize`, `bash_re_edit`
- Event/signal hooks:
  - `bashline_set_event_hook`, `bashline_reset_event_hook`, `uw_rl_set_signals`
- `bind -x` support APIs:
  - `bind_keyseq_to_unix_command`, `bash_execute_unix_command`, `print_unix_command_map`, `unbind_unix_command`
- Completion helpers exposed outside module:
  - `bash_default_completion`, `command_word_completion_function`, `bash_groupname_completion_function`, `bash_servicename_completion_function`, `bash_directory_completion_matches`, `bash_dequote_text`
- Host list utilities:
  - `get_hostname_list`, `clear_hostname_list`

## Dependencies
- Includes `stdc.h` only; full dependency expansion happens in implementation.

## Integration role
- Acts as stable declaration boundary between line-editing subsystem and parser/builtin/completion consumers.
- Encodes which internal behavior is intentionally externally callable versus static implementation details.

## Risks
- Header-level globals encourage cross-module mutable state dependencies.
- Missing compile guards here for optional features means callers must still respect build-time feature availability elsewhere.

## Study notes
- Use this as the API index before navigating `bashline.c`.
- Symbols here map directly to interactive shell behavior switches (`shopt`/`bind` paths).
