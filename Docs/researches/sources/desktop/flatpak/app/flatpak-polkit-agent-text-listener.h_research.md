# Research: sources/desktop/flatpak/app/flatpak-polkit-agent-text-listener.h

Source group: `group-009653-d6b24dcb671d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/flatpak/app/flatpak-cli-transaction.c`
- **Purpose:** Interactive `FlatpakTransaction` subclass for CLI installs/updates/uninstalls with prompts, progress UI, permission summaries, auth flows, and EOL/rebase handling.
- **Important symbols/config:** `FlatpakCliTransaction` state (`disable_interaction`, `stop_on_first_error`, `first_operation_error`, `eol_actions`, table/progress fields), callbacks wired in `class_init` (`ready_pre_auth`, `ready`, `new_operation`, `operation_error`, `webflow_start`, `basic_auth_start`, etc.), `flatpak_cli_transaction_run()`.
- **Dependencies:** Internal transaction/install APIs, `flatpak-table-printer`, TTY helpers, prompt helpers, metadata parsing via `GKeyFile`, i18n (`_()`).
- **Integration role:** Main “rich UI” transaction engine used by user-facing commands; coordinates preflight display, runtime/remote decisions, auth, live progress redraw, and final status/error propagation.
- **Risks:** Terminal-state sensitivity (raw mode/cursor handling), redraw complexity under resize/cursor-query failure, known dependent-app limitation noted in code (`issue #4832`), and many non-fatal/fatal branches that can diverge output/error behavior.
- **Study notes:** Trace callback order (`ready_pre_auth` → auth interactions → `ready` → per-op events → `run` post-processing). Permission diff helpers (`append_*`) and EOL reuse cache (`eol_actions`) are key logic hotspots.

## `sources/desktop/flatpak/app/flatpak-cli-transaction.h`
- **Purpose:** Public declaration of the CLI transaction type and constructor.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE(FlatpakCliTransaction, ...)`, `flatpak_cli_transaction_new(dir, disable_interaction, stop_on_first_error, non_default_arch, error)`.
- **Dependencies:** `flatpak-transaction.h`, `flatpak-dir-private.h`.
- **Integration role:** Interface boundary for commands creating interactive transactions.
- **Risks:** Constructor flags strongly alter behavior; callers must choose correctly.
- **Study notes:** Compare with quiet transaction header to understand policy split.

## `sources/desktop/flatpak/app/flatpak-complete.c`
- **Purpose:** Shell-completion engine for Flatpak commands/options/refs/columns.
- **Important symbols/config:** `FlatpakCompletion` parsing (`flatpak_completion_new`), token picking (`pick_word_at`), option filtering (`should_filter_out_option_from_completion`), ref completion (`flatpak_complete_partial_ref`), output via `g_print`.
- **Dependencies:** `flatpak-installation`, dir/ref query helpers, `GOptionEntry`, Ostree repo refs.
- **Integration role:** Used by `flatpak main` `complete` subcommand path to emit completion candidates.
- **Risks:** Completion correctness depends on shell tokenization assumptions; partial-ref/subref logic is subtle; parse failure intentionally disables completion.
- **Study notes:** `shell_cur` vs parsed `cur` reconciliation in `flatpak_complete_word()` is central for bash behavior compatibility.

## `sources/desktop/flatpak/app/flatpak-complete.h`
- **Purpose:** Completion data structure and function declarations.
- **Important symbols/config:** `struct FlatpakCompletion` (line/cursor/argv state), completion API set, autoptr cleanup macro.
- **Dependencies:** Ostree, dir internals, builtins utils (`Column`, kinds).
- **Integration role:** Shared contract for command-specific `flatpak_complete_*` functions.
- **Risks:** Carries both original and working argv; misuse can desync parsing state.
- **Study notes:** Header reveals which completion primitives are intended for builtins.

## `sources/desktop/flatpak/app/flatpak-main.c`
- **Purpose:** CLI entrypoint: command registry, global option parsing, dispatch, completion mode, environment warnings, and error presentation.
- **Important symbols/config:** `commands[]`, `extract_command()`, `flatpak_option_context_parse()`, `flatpak_run()`, `complete()`, signal handler restoring terminal state, global option flags.
- **Dependencies:** Builtin command functions, completion module, dir/install discovery, optional polkit agent, GLib option/logging/i18n.
- **Integration role:** Orchestrates entire executable behavior, including special top-level flags (`--version`, `--default-arch`, `--print-updated-env`).
- **Risks:** Global mutable option state; complex dir-selection matrix; behavior differs in completion mode (suppressed help/logging); authentication/dbus paths vary by command.
- **Study notes:** `extract_command` rewrites `argv` to separate global options and command token; read with `flatpak_option_context_parse` to understand option flow.

## `sources/desktop/flatpak/app/flatpak-polkit-agent-text-listener.c`
- **Purpose:** Text-mode Polkit agent listener for authentication on terminals.
- **Important symbols/config:** `FlatpakPolkitAgentTextListener` (active session, tty, cancellable), `initable_init()` opens controlling TTY, async auth callbacks (`on_request`, `on_completed`, etc.).
- **Dependencies:** Polkit agent/listener/session APIs, termios/TTY I/O, Flatpak ANSI helpers.
- **Integration role:** Optional fallback auth UX used when system helper auth is needed and GUI agent may be unavailable.
- **Risks:** Uses deprecated `GSimpleAsyncResult`; EOF paths call `g_error()/abort`; termios error handling is minimal; direct terminal manipulation can misbehave on unusual TTYs.
- **Study notes:** Identity selection and password entry are fully manual TTY flows; cancellation funnels through `polkit_agent_session_cancel`.

## `sources/desktop/flatpak/app/flatpak-polkit-agent-text-listener.h`
- **Purpose:** Type and constructor declaration for text polkit listener.
- **Important symbols/config:** Type macros, `flatpak_polkit_agent_text_listener_new()`, required polkit headers and API guard macro.
- **Dependencies:** `polkit` + `polkitagent`.
- **Integration role:** Small interface used by `flatpak-main.c` auth-agent installation path.
- **Risks:** Exposes changing polkit-agent API surface (`POLKIT_AGENT_I_KNOW_API_IS_SUBJECT_TO_CHANGE`).
- **Study notes:** Only compiled/used when helper/polkit support is enabled.

## `sources/desktop/flatpak/app/flatpak-quiet-transaction.c`
- **Purpose:** Non-interactive, low-verbosity transaction subclass for automation/internal flows.
- **Important symbols/config:** `FlatpakQuietTransaction` with `got_error`; simple callbacks that auto-accept remotes, choose first runtime remote, print concise op lines, and auto-rebase on EOL when possible.
- **Dependencies:** Same transaction/install internals as CLI transaction, but no table/TTY UI.
- **Integration role:** Headless/quiet alternative to interactive transaction.
- **Risks:** Silent policy choices (e.g., remote index `0`, auto-adding remotes) may be surprising; error handling intentionally suppresses duplicate stderr via `got_error`.
- **Study notes:** Compare `operation_error` and `run` with CLI variant to understand user-visible behavior differences.

## `sources/desktop/flatpak/app/flatpak-quiet-transaction.h`
- **Purpose:** Declaration of quiet transaction type and constructor.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE(FlatpakQuietTransaction, ...)`, `flatpak_quiet_transaction_new(dir, error)`.
- **Dependencies:** Base transaction + dir internals.
- **Integration role:** Minimal API for callers needing non-interactive transactions.
- **Risks:** No behavioral flags; policy is fixed in implementation.
- **Study notes:** Intended as policy object, not just UI flavor.

## `sources/desktop/flatpak/app/flatpak-table-printer.c`
- **Purpose:** Generic table formatter/printer with alignment, wrapping, ellipsizing, expansion, row mutation, sorting, and JSON output.
- **Important symbols/config:** Core structs `Cell`, `Row`, `TableColumn`, `FlatpakTablePrinter`; rendering engine `flatpak_table_printer_print_full`; mutation APIs `set_cell`, append variants; skip-unique columns.
- **Dependencies:** GLib containers/strings, locale decimal-point handling, tty/cell-width helpers, json-glib.
- **Integration role:** Shared presentation component used heavily by transaction UIs and list/info-style outputs.
- **Risks:** Complex width/shrink math can create edge-case formatting bugs; row-key hash indices can become stale after row reordering; output differs in fancy vs non-fancy mode.
- **Study notes:** `print_full(skip, columns, ...)` supports partial redraw (critical for progress UI) and is worth stepping through with small synthetic tables.

## `sources/desktop/flatpak/app/flatpak-table-printer.h`
- **Purpose:** Public API for table construction, rendering, and in-place cell updates.
- **Important symbols/config:** Column setup (`set_column_*`), row lifecycle (`add_*`, `finish_row`), render variants (`print`, `print_full`, `print_json`), update APIs for dynamic UIs.
- **Dependencies:** `gio`, builtins utils for `Column`/ellipsize mode.
- **Integration role:** Contract consumed across CLI app sources.
- **Risks:** Caller must obey row/column existence assumptions before `set_cell`/append updates.
- **Study notes:** API is stateful; calling order matters.

## `sources/desktop/flatpak/app/flatpak-tty-utils-private.h`
- **Purpose:** Private TTY/ANSI/prompt/progress interface and constants.
- **Important symbols/config:** ANSI escape macros, raw-mode/cursor/window APIs, prompt helpers, fuzzy-match policy check, PTY progress setters.
- **Dependencies:** `libglnx`, `flatpak-utils-private.h`.
- **Integration role:** Shared terminal behavior layer for CLI UX and auth flows.
- **Risks:** Private header exposes many side-effecting calls; misuse can leave terminal in bad state.
- **Study notes:** Macros and function names map directly to `flatpak-tty-utils.c` implementations.

## `sources/desktop/flatpak/app/flatpak-tty-utils.c`
- **Purpose:** Implementation of terminal capability detection, prompts, numeric parsing, cursor control, raw mode, and shell progress escape updates.
- **Important symbols/config:** `flatpak_fancy_output()` one-time policy (`FLATPAK_FANCY_OUTPUT`, TTY checks, debug env), prompt functions (`yes/no`, password, number/range), `flatpak_get_cursor_pos()`, `flatpak_pty_set_progress()`.
- **Dependencies:** termios/ioctl/select/unistd + GLib.
- **Integration role:** Foundation for interactive CLI behavior and live progress display.
- **Risks:** Raw-mode helpers toggle canonical/echo bits without full state snapshot restoration; cursor query reads stdin with timing assumptions; non-TTY fallbacks auto-return negative answers/zero.
- **Study notes:** Understand env overrides (`FLATPAK_FANCY_OUTPUT`, `FLATPAK_TTY_PROGRESS`, `FLATPAK_FORCE_ALLOW_FUZZY_MATCHING`) when debugging UX behavior.

## `sources/desktop/flatpak/app/meson.build`
- **Purpose:** Build graph for Flatpak app-side static lib and `flatpak` executable.
- **Important symbols/config:** `libflatpak_app` static library, `parse_datetime` bison `custom_target`, gdbus codegen for permission store interface, conditional inclusion of `flatpak-polkit-agent-text-listener.c` under `build_system_helper`.
- **Dependencies:** GLib stack, appstream, json-glib, libostree, libsystemd, libglnx, polkit agent dep, internal common libs.
- **Integration role:** Defines source grouping and final link composition for CLI binary.
- **Risks:** Generated sources (`parse-datetime.c`, gdbus outputs) are build-time dependencies; feature flags alter source set and auth capabilities.
- **Study notes:** Transaction/completion/main/quiet sources are all linked directly into `flatpak` executable.

## `sources/desktop/flatpak/app/parse-datetime.h`
- **Purpose:** Public declaration for GNU-style date/time string parser.
- **Important symbols/config:** `bool parse_datetime(struct timespec *, char const *, struct timespec const *)`.
- **Dependencies:** `stdbool.h`, `time.h`.
- **Integration role:** Reusable parser API for commands needing flexible datetime input.
- **Risks:** Parser semantics are broad and locale/timezone-sensitive.
- **Study notes:** Generated implementation comes from `parse-datetime.y` via bison target.

## `sources/desktop/flatpak/app/parse-datetime.y`
- **Purpose:** Bison grammar and implementation for rich human/ISO datetime parsing with relative expressions and timezone handling.
- **Important symbols/config:** Reentrant parser (`%define api.pure`), accepted conflicts (`%expect 31`), `parser_control` state, token tables (months/days/units/timezones/military zones), main `parse_datetime()` algorithm with `mktime`/timezone adjustment/overflow checks.
- **Dependencies:** Bison-generated parser, libc time APIs (`localtime`, `mktime`, `gmtime`, `setenv("TZ")`), GLib allocation helpers.
- **Integration role:** Core parsing backend used where user-provided datetime expressions must be interpreted.
- **Risks:** Temporarily mutates process `TZ` (global, not thread-safe), timezone abbreviations are intentionally incomplete/ambiguous, comments acknowledge incomplete overflow coverage in some paths.
- **Study notes:** Key behavior gates are counters in `parser_control` (`times_seen`, `dates_seen`, `zones_seen`, etc.) that restrict contradictory inputs; inspect this before changing accepted syntax.

