# Folder Research: sources/base-system/bash/lib/readline

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 67
- Recursive files: 114
- Direct child folders: 2

## Direct Child Folders

- `sources/base-system/bash/lib/readline/doc`
- `sources/base-system/bash/lib/readline/examples`

## Direct File Signals

### `sources/base-system/bash/lib/readline/COPYING`

- Status: `OK`
- Contains the full GNU General Public License v3 text used to license the bundled Readline sources in this tree. It is the legal baseline for redistribution/modification terms.
- - No code symbols; this is policy/legal text.

### `sources/base-system/bash/lib/readline/ChangeLog`

- Status: `OK`
- Historical maintenance log for Readline/Bash-integrated Readline changes. Captures behavioral and portability decisions across many years.
- - Not code, but it references many API/function names used as historical breadcrumbs, e.g. `rl_parse_and_bind`, `rl_dispatch`, `rl_complete_internal`, `rl_set_signals`, history and vi-mode handlers.

### `sources/base-system/bash/lib/readline/Makefile.in`

- Status: `OK`
- Autoconf-substituted build recipe for Bash’s in-tree Readline and History static libraries (`libreadline.a`, `libhistory.a`).
- - Toolchain vars: `CC`, `AR`, `RANLIB`, `CFLAGS`, `CPPFLAGS`, `DEFS`, `LOCAL_DEFS`, `INCLUDES`.

### `sources/base-system/bash/lib/readline/README`

- Status: `OK`
- Very short orientation note for this Readline distribution snapshot.
- - Points readers to:

### `sources/base-system/bash/lib/readline/STANDALONE`

- Status: `OK`
- States packaging intent: this in-tree copy is not meant to be built/installed as a standalone public Readline library.
- - No code symbols.

### `sources/base-system/bash/lib/readline/ansi_stdlib.h`

- Status: `OK`
- Fallback minimal `stdlib.h` declaration header for environments lacking standard headers or needing compatibility declarations.
- - Header guard: `_STDLIB_H_`.

### `sources/base-system/bash/lib/readline/bind.c`

- Status: `OK`
- Primary implementation for Readline key binding, inputrc parsing, variable binding, keymap naming/selection, and dumping of functions/macros/variables.
- - Exported state/hooks:

### `sources/base-system/bash/lib/readline/callback.c`

- Status: `OK`
- Implements callback/event-loop mode for Readline so applications can drive line editing incrementally (e.g., from `select`/poll loops) instead of blocking `readline()`.
- - Global callback plumbing:

### `sources/base-system/bash/lib/readline/chardefs.h`

- Status: `OK`
- Central character and classification macro header for Readline, including control/meta transformations and safe ctype-domain checks.
- - Core bit/threshold constants:

### `sources/base-system/bash/lib/readline/colors.c`

- Status: `OK`
- Implements filename/prefix color rendering for Readline completion display, adapted from GNU `ls` style color logic.
- - Built under `COLOR_SUPPORT`.

### `sources/base-system/bash/lib/readline/colors.h`

- Status: `OK`
- Declares data types, enums, globals, and function prototypes for Readline colorized completion support.
- - Types:

### `sources/base-system/bash/lib/readline/compat.c`

- Status: `OK`
- Provides backward-compatible wrapper symbols for older Readline API names that now map to `rl_*` prefixed functions.
- - Wrapper exports include:

### `sources/base-system/bash/lib/readline/complete.c`

- Status: `OK`
- This file is Readline's core completion engine. It drives completion invocation (`TAB`, list, insert-all, menu complete), computes match sets, handles quoting/dequoting, applies filename-specific behavior, and optiona...
- - Completion behavior globals:

### `sources/base-system/bash/lib/readline/display.c`

- Status: `OK`
- This file is Readline's redisplay engine. It computes how prompt + edited buffer should appear on terminal lines, diffs visible vs desired state, and emits minimal terminal operations to keep screen and cursor synchro...
- - Primary display API / state:

### `sources/base-system/bash/lib/readline/emacs_keymap.c`

- Status: `OK`
- This file defines static Emacs-mode keymaps for Readline as compile-time tables. It maps byte values to command handlers or nested keymaps for standard, Meta, and `C-x` prefix behavior.
- - Keymap tables:

### `sources/base-system/bash/lib/readline/funmap.c`

- Status: `OK`
- Maintains Readline's command-function name registry (`FUNMAP`) so keybinding/config layers can resolve string names (e.g., `"kill-line"`) to callable `rl_command_func_t` function pointers.
- - Global registry state: `FUNMAP **funmap`, `funmap_program_specific_entry_start`.

### `sources/base-system/bash/lib/readline/histexpand.c`

- Status: `OK`
- Implements history expansion grammar (`!`, `!!`, `!n`, `!?pat?`, word designators, and modifiers like `:s`, `:p`, `:q`) and shell-like token slicing for GNU History.
- - Expansion controls (exported globals):

### `sources/base-system/bash/lib/readline/histfile.c`

- Status: `OK`
- Reads, writes, appends, truncates, and safely rotates history files (default `~/.history`), including optional timestamps and multiline history entry reconstruction.
- - Exported knobs/counters:

### `sources/base-system/bash/lib/readline/histlib.h`

- Status: `OK`
- Internal History-library header defining utility macros, internal error/flag constants, and cross-module private function declarations.
- - String/test helpers: `STREQ`, `STREQN`, `member`, `whitespace`, digit macros.

### `sources/base-system/bash/lib/readline/history.c`

- Status: `OK`
- Core in-memory history list implementation: storage, navigation, insertion, replacement, removal, stifling, and state snapshot/restore.
- - Core storage state:

### `sources/base-system/bash/lib/readline/history.h`

- Status: `OK`
- Public GNU History API and type definitions for embedding/managing command history and history expansion.
- - Primary types:

### `sources/base-system/bash/lib/readline/histsearch.c`

- Status: `OK`
- Implements line-by-line history search primitives: anchored/unanchored, directional, optional wildcard (`fnmatch`) and case-folding behavior.
- - Exported delimiter control: `history_search_delimiter_chars`.

### `sources/base-system/bash/lib/readline/input.c`

- Status: `OK`
- Provides Readline character intake pipeline: buffered/pushed input, file-descriptor polling, event hooks, timeout handling, and multibyte-aware key reading.
- - Hook function pointers:

### `sources/base-system/bash/lib/readline/isearch.c`

- Status: `OK`
- Implements incremental interactive history search (forward/reverse), including keymap-aware control flow, search-string editing, and callback-compatible operation.
- - Globals:

### `sources/base-system/bash/lib/readline/keymaps.c`

- Status: `OK`
- Allocates, clones, initializes, and frees Readline keymaps (command bindings indexed by input bytes plus catch-all slot).
- - Includes static keymap definitions via `emacs_keymap.c` and optional `vi_keymap.c`.

### `sources/base-system/bash/lib/readline/keymaps.h`

- Status: `OK`
- Public keymap structure and API declarations for Readline key binding infrastructure.
- - `KEYMAP_ENTRY { type, function }`, `Keymap`, `KEYMAP_SIZE` (257), `ANYOTHERKEY`.

### `sources/base-system/bash/lib/readline/kill.c`

- Status: `OK`
- Manages kill-ring storage and implements kill/yank editing commands, region operations, argument yanks from history, and bracketed paste text capture utilities.
- - Kill ring state:

### `sources/base-system/bash/lib/readline/macro.c`

- Status: `OK`
- Implements keyboard macro definition, nesting, playback, and input-source stacking for Readline.
- - Runtime macro input state:

### `sources/base-system/bash/lib/readline/mbutil.c`

- Status: `OK`
- Provides multibyte and locale-sensitive character utilities used by Readline and History for cursor movement, comparison, token search, and case-insensitive matching.
- - Global mode flags:

### `sources/base-system/bash/lib/readline/misc.c`

- Status: `OK`
- Collects miscellaneous bindable behaviors: numeric arguments, history line save/restore/revert workflows, history navigation commands, operate-and-get-next, and editing-mode toggles.
- - Numeric argument context:

### `sources/base-system/bash/lib/readline/nls.c`

- Status: `OK`
- Handles locale initialization/reset and Readline 8-bit/meta behavior defaults, with UTF-8 detection and fallback normalization when `setlocale`/`langinfo` are limited.
- - Locale state:

### `sources/base-system/bash/lib/readline/parens.c`

- Status: `OK`
- Implements matching-parenthesis blink behavior when inserting closing delimiters.
- - User-facing toggles:

### `sources/base-system/bash/lib/readline/parse-colors.c`

- Status: `OK`
- Implements Readline color parsing for `LS_COLORS` and populates runtime color tables used by colored completion/stat display.
- - `get_funky_string(...)`: escape-sequence parser (`\\`, octal, hex, caret escapes) used for `LS_COLORS` token decoding.

### `sources/base-system/bash/lib/readline/parse-colors.h`

- Status: `OK`
- Declares color parsing entrypoints and shared constants/tables for `LS_COLORS` handling in Readline.
- - `_rl_parse_colors(void)`: parser entrypoint.

### `sources/base-system/bash/lib/readline/posixdir.h`

- Status: `OK`
- Portability wrapper for directory entry APIs; normalizes `dirent` behavior and field availability across old/new Unix variants.
- - Include routing: `<dirent.h>` vs legacy `<sys/dir.h>/<ndir.h>`.

### `sources/base-system/bash/lib/readline/posixjmp.h`

- Status: `OK`
- Abstracts jump-buffer and longjmp APIs so Readline can choose signal-mask-preserving vs classic jump behavior.
- - `procenv_t`: alias to `sigjmp_buf` or `jmp_buf`.

### `sources/base-system/bash/lib/readline/posixselect.h`

- Status: `OK`
- Provides consistent `select`-related includes and microsecond-to-`timeval` helpers.
- - Conditional `HAVE_SELECT` inference when `FD_SET` exists.

### `sources/base-system/bash/lib/readline/posixstat.h`

- Status: `OK`
- Compatibility layer for missing/broken `stat` type/mode macros on non-conforming systems.
- - Rebuilds `S_IF*` and `S_IS*` sets when absent.

### `sources/base-system/bash/lib/readline/posixtime.h`

- Status: `OK`
- Time API compatibility wrapper for `time.h`/`sys/time.h`, plus helper macros and `getnow()`.
- - Fallback definitions for `CLK_TCK`, `struct timeval`, `gettimeofday` prototype.

### `sources/base-system/bash/lib/readline/readline.c`

- Status: `OK`
- Core Readline runtime: initialization, input loop, key dispatch, callback-mode flow, prompt/line state lifecycle.
- - Public entrypoints: `readline`, `rl_initialize`, `rl_set_prompt`, `rl_save_state`, `rl_restore_state`.

### `sources/base-system/bash/lib/readline/readline.h`

- Status: `OK`
- Primary public API and state contract for GNU Readline, including command bindings, hooks, completion API, and global state flags.
- - Version macros: `RL_READLINE_VERSION` (`0x0803`), major/minor.

### `sources/base-system/bash/lib/readline/rlconf.h`

- Status: `OK`
- Compile-time feature configuration defaults for Readline build.
- - Enabled features: `VI_MODE`, `VISIBLE_STATS`, `COLOR_SUPPORT`, `HANDLE_SIGNALS`, `PREFIX_META_HACK`, `READLINE_CALLBACKS`, `DISPLAY_TABS`.

### `sources/base-system/bash/lib/readline/rldefs.h`

- Status: `OK`
- System/portability definitions and utility macros shared by readline sources.
- - TTY-driver selection macros: `TERMIOS_TTY_DRIVER`, `TERMIO_TTY_DRIVER`, `NEW_TTY_DRIVER`, `NO_TTY_DRIVER`.

### `sources/base-system/bash/lib/readline/rlmbutil.h`

- Status: `OK`
- Multibyte/wide-character capability detection and helper API/macros for character navigation, width, and case behavior.
- - Capability switch: `HANDLE_MULTIBYTE` based on wide-char/locale API probes.

### `sources/base-system/bash/lib/readline/rlprivate.h`

- Status: `OK`
- Internal-only shared interface for readline modules: private structs, macros, pseudo-global variables, and internal function declarations.
- - Convenience predicates/macros: `EMACS_MODE`, `VI_COMMAND_MODE`, `RL_CHECK_SIGNALS`, etc.

### `sources/base-system/bash/lib/readline/rlshell.h`

- Status: `OK`
- Declares shell-utility functions that Readline expects when standalone (or imports from bash when linked inside bash).
- - `sh_single_quote`, `sh_set_lines_and_columns`, `sh_get_env_value`, `sh_get_home_dir`, `sh_unset_nodelay_mode`.

### `sources/base-system/bash/lib/readline/rlstdc.h`

- Status: `OK`
- Compatibility macros for ANSI/K&R function prototypes and compiler attributes.
- - `PARAMS(protos)` macro for dual-style declarations.

### `sources/base-system/bash/lib/readline/rltty.c`

- Status: `OK`
- TTY preparation/restoration and terminal mode control for interactive readline sessions.
- - Primary APIs: `rl_prep_terminal`, `rl_deprep_terminal`, `rl_tty_set_echoing`, `rl_tty_set_default_bindings`, `rl_tty_unset_default_bindings`.

### `sources/base-system/bash/lib/readline/rltty.h`

- Status: `OK`
- Header for tty-driver-specific includes, special-char struct, and window-size support used by tty code.
- - Driver includes selected by `TERMIOS_TTY_DRIVER`, `TERMIO_TTY_DRIVER`, `NEW_TTY_DRIVER`.

### `sources/base-system/bash/lib/readline/rltypedefs.h`

- Status: `OK`
- Defines function-pointer typedefs used throughout public Readline APIs.
- - Core command type: `rl_command_func_t(int,int)`.

### `sources/base-system/bash/lib/readline/rlwinsize.h`

- Status: `OK`
- Portability wrapper to locate `struct winsize` and `TIOCGWINSZ` definitions and declare winsize helper functions.
- - Conditional includes for `<sys/ioctl.h>`, `<termios.h>`, `<sys/ptem.h>`, etc.

### `sources/base-system/bash/lib/readline/savestring.c`

- Status: `OK`
- Provides function-form `savestring` for backward compatibility after macro/public-header changes.
- - `char *savestring(const char *s)`: allocates via `xmalloc`, copies via `strcpy`.

### `sources/base-system/bash/lib/readline/search.c`

- Status: `OK`
- Implements non-incremental history search and prefix/substring history search commands for emacs/vi editing modes.
- - Search context and lifecycle: `_rl_nsearch_init`, `_rl_nsearch_dispatch`, `_rl_nsearch_dosearch`, `_rl_nsearch_cleanup`, `_rl_nsearch_sigcleanup`.

### `sources/base-system/bash/lib/readline/shell.c`

- Status: `OK`
- Standalone implementations of shell-like utility functions Readline expects when not relying on bash-provided versions.
- - `sh_single_quote`: shell-safe single-quote escaping.

### `sources/base-system/bash/lib/readline/signals.c`

- Status: `OK`
- Implements Readline signal integration: installing handlers, deferring safe handling, tty cleanup/reset, and signal-character echo.
- - Public control APIs: `rl_set_signals`, `rl_clear_signals`, `rl_cleanup_after_signal`, `rl_reset_after_signal`, `rl_free_line_state`, `rl_check_signals`, `rl_pending_signal`, `rl_echo_signal_char`.

### `sources/base-system/bash/lib/readline/tcap.h`

- Status: `OK`
- Termcap header adapter: includes available termcap headers or declares fallback termcap symbols/functions.
- - Include selection: `<termcap.h>`, `<ncurses/termcap.h>`, or manual extern declarations.

### `sources/base-system/bash/lib/readline/terminal.c`

- Status: `OK`
- Implements Readline terminal capability discovery and terminal I/O control. It initializes termcap strings, determines screen geometry, binds terminal key sequences, and exposes helpers for bell/cursor/meta/keypad/reg...
- - Global behavior toggles: `rl_prefer_env_winsize`, `rl_change_environment`, `_rl_enable_meta`, `_rl_enable_keypad`, `_rl_term_isansi`.

### `sources/base-system/bash/lib/readline/text.c`

- Status: `OK`
- Implements core line-editing operations for Readline: insert/delete/replace text, cursor movement, word motion, case conversion, transpose, mark/region state, character search, and command-name execution support.
- - Data mutation primitives: `rl_insert_text`, `rl_delete_text`, `_rl_replace_text`, `rl_replace_line`.

### `sources/base-system/bash/lib/readline/tilde.c`

- Status: `OK`
- Provides tilde expansion (`~`, `~user`) for Readline/Bash-style consumers, including custom prefix/suffix matching and application hooks for custom expansion logic.
- - Public entry points: `tilde_expand`, `tilde_expand_word`.

### `sources/base-system/bash/lib/readline/tilde.h`

- Status: `OK`
- Declares the external API and configuration hooks for the tilde-expansion subsystem.
- - Hook type: `typedef char *tilde_hook_func_t (char *);`

### `sources/base-system/bash/lib/readline/undo.c`

- Status: `OK`
- Implements Readline undo infrastructure: recording edit actions, undo grouping, applying undo operations, and synchronizing undo pointers with history entries.
- - Global state: `_rl_doing_an_undo`, `_rl_undo_group_level`, `rl_undo_list`.

### `sources/base-system/bash/lib/readline/util.c`

- Status: `OK`
- Holds assorted utility functions used across Readline: character classification, abort/reset path, text copying and buffer growth, tilde-expand command binding, case-insensitive string utilities, tracing, and optional...
- - Character/word classification: `rl_alphabetic`, `_rl_walphabetic`, `_rl_allow_pathname_alphabetic_chars`.

### `sources/base-system/bash/lib/readline/vi_keymap.c`

- Status: `OK`
- Defines static vi-mode keymap tables for Readline command mode (`vi_movement_keymap`) and insert mode (`vi_insertion_keymap`).
- - Keymap arrays: `vi_movement_keymap`, `vi_insertion_keymap`.

### `sources/base-system/bash/lib/readline/vi_mode.c`

- Status: `OK`
- Implements vi emulation behavior on top of Readline: mode switching, motions, operators (`c/d/y`), redo (`.`), replace mode (`R`), vi searches/marks/matching, and command-specific undo semantics.
- - State globals: `_rl_vi_last_command`, `_rl_vi_redoing`, `_rl_vi_doing_insert`, `_rl_vimvcxt`, `vi_insert_buffer`, mark table `vi_mark_chars[]`.

### `sources/base-system/bash/lib/readline/xfree.c`

- Status: `OK`
- Implements `xfree`, a small wrapper around `free` that ignores null pointers.
- - Function: `void xfree (PTR_T string)`.

### `sources/base-system/bash/lib/readline/xmalloc.c`

- Status: `OK`
- Provides allocation wrappers (`xmalloc`, `xrealloc`) that fail-fast with error output and process exit when memory allocation fails.
- - Internal helper: `memory_error_and_abort` prints `"<func>: out of virtual memory"` and exits with status `2`.

### `sources/base-system/bash/lib/readline/xmalloc.h`

- Status: `OK`
- Declares memory wrapper APIs used across Readline and defines the common pointer typedef used by those wrappers.
- - Header guard: `_XMALLOC_H_`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
