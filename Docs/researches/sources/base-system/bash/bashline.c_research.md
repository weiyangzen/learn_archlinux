# Research: sources/base-system/bash/bashline.c

## Purpose
Implements Bash's full Readline integration layer (interactive editing, completion routing, quoting/dequoting, history/alias expansion hooks, and keymap-bound shell command execution). This is the central adapter between Bash parser/runtime state and Readline callback APIs.

## Important symbols/config
- Compile gate: `#if defined (READLINE)`.
- Exported globals:
  - `int bash_readline_initialized`
  - `int perform_hostname_completion`
  - `int no_empty_command_completion`
  - `int force_fignore`
  - `int dircomplete_spelling`
  - `int dircomplete_expand`
  - `int dircomplete_expand_relpath`
  - `int complete_fullquote`
  - `int hostname_list_initialized`
- Exported functions matching `bashline.h`:
  - initialization/reset: `initialize_readline`, `bashline_reset`, `bashline_reinitialize`, `posix_readline_initialize`
  - event/signal hooks: `bashline_set_event_hook`, `bashline_reset_event_hook`, `uw_rl_set_signals`
  - unix-command key binding path: `bind_keyseq_to_unix_command`, `bash_execute_unix_command`, `print_unix_command_map`, `unbind_unix_command`
  - completion/public helpers: `bash_default_completion`, `command_word_completion_function`, `bash_directory_completion_matches`, `bash_dequote_text`, `bash_groupname_completion_function`, `bash_servicename_completion_function`, `get_hostname_list`, `clear_hostname_list`
- Major internal completion entry points:
  - `attempt_shell_completion` (top-level dispatcher)
  - `bash_filename_stat_hook` / `bash_directory_completion_hook`
  - `bash_quote_filename` / `bash_dequote_filename`
  - `variable_completion_function`, `hostname_completion_function`, `command_subst_completion_function`
- Optional feature gates with significant behavior changes:
  - `ALIAS`, `BANG_HISTORY`, `PROGRAMMABLE_COMPLETION`, `SPECIFIC_COMPLETION_FUNCTIONS`, `VI_MODE`, `EXTENDED_GLOB`, `BRACE_COMPLETION`.

## Dependencies
- Core Bash runtime: `shell.h`, `parser.h`, `execute_cmd.h`, `findcmd.h`, `trap.h`, `flags.h`, `timer.h`, `input.h`, `bashhist.h`.
- Command model/builtins: `builtins.h`, `builtins/common.h`, `builtins/builtext.h`.
- Completion/path helpers: `pathexp.h`, `shmbutil.h`, `chartypes.h`.
- Readline/history APIs: `<readline/readline.h>`, `<readline/history.h>`, `<readline/rlmbutil.h>`.
- Optional programmable completion: `pcomplete.h`.
- System facilities: network/group DB (`netdb.h`, `grp.h`) for service/group completion.

## Integration role
- Installs Readline command names and key bindings in `initialize_readline` and links them to shell-aware behavior.
- Mediates completion context:
  - determines command-position semantics (`attempt_shell_completion`),
  - invokes programmable completion when configured,
  - falls back to Bash-native default completion (`bash_default_completion`).
- Enforces Bash-specific quoting and expansion semantics in filename completion (tilde/parameter/command-subst aware handling).
- Handles `bind -x` style key sequence -> shell command execution via shadow keymaps, exporting `READLINE_LINE/POINT/MARK/ARGUMENT` and syncing results back into edit buffer.
- Uses event hook (`bash_event_hook`) to safely bridge signal/timeout/trap state from Readline interrupt context back to shell top-level flow.

## Risks
- High global-state coupling: many static/global completion mode toggles and hook pointers can drift if interrupted mid-completion.
- Signal/timing sensitivity: correctness depends on careful ordering of `rl_*signal*`, parser state save/restore, and unwind handlers.
- Complex quoting path: interactions among `complete_fullquote`, directory expansion flags, and quote-character state can cause edge-case misquoting.
- Host parsing uses fixed 256-byte buffers (`snarf_hosts_from_file`), which may truncate very long lines/tokens.
- Behavior matrix explosion across compile-time feature macros and runtime shell options complicates regression testing.

## Study notes
- Best read path:
  1. `initialize_readline` (wiring),
  2. `attempt_shell_completion` -> `bash_default_completion` (dispatch chain),
  3. `command_word_completion_function` (PATH/aliases/functions/builtins scanning),
  4. quoting/dequoting (`bash_quote_filename`, `bash_dequote_filename`),
  5. signal path (`bash_event_hook`).
- This file is architectural glue code more than pure algorithmic logic; most defects are integration-state bugs, not isolated function bugs.
