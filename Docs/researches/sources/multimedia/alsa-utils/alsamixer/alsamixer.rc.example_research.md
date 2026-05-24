# Research: sources/multimedia/alsa-utils/alsamixer/alsamixer.rc.example

Source group: `group-023221-1cc99cc8f9fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-utils/alsamixer/Makefile.am`
- **Purpose / integration:** Automake build recipe for `alsamixer` binary and manpage packaging.
- **Key symbols/config + deps:** `AM_CFLAGS` injects GNU/Curses flags; `LDADD=@CURSESLIB@`; `alsamixer_SOURCES` defines full TU list; `alsamixer_CPPFLAGS` adds project include path.
- **Risks / study notes:** Source list is manual (easy to desync when files are added/removed); commented debug/static flags indicate local-dev toggles not for release defaults.

## `sources/multimedia/alsa-utils/alsamixer/alsamixer.1`
- **Purpose / integration:** User-facing manpage covering CLI options, UI behavior, keybindings, config syntax, and theme elements.
- **Key symbols/config + deps:** Documents `-c/-D/-V/-B/-g` and config files in `$XDG_CONFIG_HOME` / `$HOME`; describes command names used by config parser/binding system.
- **Risks / study notes:** Some wording/paths can drift from code over time; treat as contract to cross-check when changing keys, config directives, or startup behavior.

## `sources/multimedia/alsa-utils/alsamixer/alsamixer.rc.example`
- **Purpose / integration:** Example rc file showing supported `color`, `bind`, and `set` directives.
- **Key symbols/config + deps:** Mirrors command vocabulary parsed in `configparser.c` and default bindings from `bindings.c`.
- **Risks / study notes:** Header comment includes legacy location (`~/alsamixer.rc`) while parser prefers XDG/`~/.config`/`~/.alsamixer.rc`; easy for docs/sample to diverge from parser behavior.

## `sources/multimedia/alsa-utils/alsamixer/bindings.c`
- **Purpose / integration:** Defines default keycode→command maps for textbox and mixer widgets.
- **Key symbols/config + deps:** `textbox_bindings[KEY_MAX]`, `mixer_bindings[]`, `CMD_WITH_ARG(...)`, `CNTRL()`; depends on curses key constants and command enums.
- **Risks / study notes:** Static designated-index tables are easy to miss during feature additions; key collisions and terminal-specific key semantics are primary regression surface.

## `sources/multimedia/alsa-utils/alsamixer/bindings.h`
- **Purpose / integration:** Central command encoding and command enums shared by input handling and config parser.
- **Key symbols/config + deps:** `command_enum` (`uint16_t`), `CMD_WITH_ARG`, `CMD_GET_COMMAND`, `CMD_GET_ARGUMENT`; mixer/textbox command enums with menu-request offset trick.
- **Risks / study notes:** Comment says “lower 7 bits” but implementation masks 9 bits (`0x1FF`), so comments are stale; command/argument bit budget is a hard compatibility constraint.

## `sources/multimedia/alsa-utils/alsamixer/card_select.c`
- **Purpose / integration:** Implements “select sound card” popup menu, including special “enter device name...” flow.
- **Key symbols/config + deps:** `struct card` linked list, `get_cards()`, `create_list_items()`, `create_card_select_list()`, `select_card_by_name()`, curses `MENU/ITEM`.
- **Risks / study notes:** ALSA enumeration/open failures are silently skipped per card; memory lifecycle is split across widget close path and selection path, so leaks/double-free risks need attention during refactors.

## `sources/multimedia/alsa-utils/alsamixer/card_select.h`
- **Purpose / integration:** Public interface for card selector widget lifecycle.
- **Key symbols/config + deps:** `create_card_select_list()`, `close_card_select_list()`.
- **Risks / study notes:** Minimal API; correctness depends on caller respecting widget stack ownership.

## `sources/multimedia/alsa-utils/alsamixer/cli.c`
- **Purpose / integration:** Program entrypoint: parse CLI, init locale/curses/mixer, load config, create UI, run loop, shutdown.
- **Key symbols/config + deps:** `parse_options()`, global toggles (`use_color`, `use_mouse`, `black_background`, `config_file`), ALSA `snd_mixer_selem_regopt`.
- **Risks / study notes:** `-g` toggles color state (not strict “disable”); `-V` falls back to `all` for unknown values; exits early when stdin not TTY, which affects scripted invocation expectations.

## `sources/multimedia/alsa-utils/alsamixer/colors.c`
- **Purpose / integration:** Initializes theme attributes and manages curses color-pair allocation.
- **Key symbols/config + deps:** `attrs` global, `get_color_pair()`, `init_colors()`, `reinit_colors()`; depends on curses color APIs.
- **Risks / study notes:** Uses runtime pair-content scanning and assumes pair availability; background reinit only touches selected pair IDs, so custom themes should be tested after `background` changes.

## `sources/multimedia/alsa-utils/alsamixer/colors.h`
- **Purpose / integration:** Declares theme attribute struct and color utility API.
- **Key symbols/config + deps:** `struct attributes` fields used across all draw code; `TRICOLOR_VOLUME_BAR` compile-time feature.
- **Risks / study notes:** Field order matters for `configparser.c`’s pointer-cast indexing trick; changing order can silently corrupt theme mapping.

## `sources/multimedia/alsa-utils/alsamixer/configparser.c`
- **Purpose / integration:** Parses rc files for key bindings, color theme overrides, and misc settings.
- **Key symbols/config + deps:** `cfg_bind/cfg_color/cfg_set`, word-token parser (`parse_words`), key parsing via `curskey_*`, writes into `mixer_bindings/textbox_bindings` and `attrs`.
- **Risks / study notes:** Dense string-table/index logic is compact but brittle; parsing is whitespace-token based only (no quoting), and `element_by_name` depends on `attrs` field layout.

## `sources/multimedia/alsa-utils/alsamixer/configparser.h`
- **Purpose / integration:** Config parser API and sentinel for default config lookup mode.
- **Key symbols/config + deps:** `CONFIG_DEFAULT`, `parse_config_file()`, `parse_default_config_file()`.
- **Risks / study notes:** `CONFIG_DEFAULT` is pointer sentinel, so callers must not treat it as a normal path string.

## `sources/multimedia/alsa-utils/alsamixer/curskey.c`
- **Purpose / integration:** Maps textual key definitions to curses keycodes, including Ctrl/Meta combinations.
- **Key symbols/config + deps:** keyname table generation (`create_ncurses_keynames`), `curskey_parse`, `curskey_define_meta_keys`, alias table.
- **Risks / study notes:** Meta support depends on ncurses `define_key` behavior and collision checks; bitmask math (`invalid_meta_char_mask`) is subtle and platform differences are common.

## `sources/multimedia/alsa-utils/alsamixer/curskey.h`
- **Purpose / integration:** Public key parsing/modifier interface and extra key aliases.
- **Key symbols/config + deps:** `CURSKEY_MOD_*`, `CURSKEY_MAX_META_CHAR`, `curskey_parse`, `curskey_mod_key`.
- **Risks / study notes:** Aliases like `KEY_PAGEUP`/`KEY_PAGEDOWN` are convenience macros; portability depends on curses headers and terminal capabilities.

## `sources/multimedia/alsa-utils/alsamixer/device_name.c`
- **Purpose / integration:** Pop-up form to manually input mixer device name and switch card/device.
- **Key symbols/config + deps:** curses `FORM/FIELD`, `dup_current_name()`, `create_device_name_form()`, integration with `select_card_by_name()` and card list close.
- **Risks / study notes:** Resize path notes a known ncurses limitation (field option update failure); careful with validation/trim behavior and modal close ordering.

## `sources/multimedia/alsa-utils/alsamixer/device_name.h`
- **Purpose / integration:** Declares manual device-name form creation API.
- **Key symbols/config + deps:** `create_device_name_form()`.
- **Risks / study notes:** Tiny surface; most behavior lives in implementation and widget stack interactions.

## `sources/multimedia/alsa-utils/alsamixer/die.c`
- **Purpose / integration:** Central fatal error handlers for generic and ALSA-specific failures.
- **Key symbols/config + deps:** `fatal_error()`, `fatal_alsa_error()` call `app_shutdown()` before printing and exiting.
- **Risks / study notes:** Any fatal path tears down curses state; callers should avoid using for recoverable UI-level errors.

## `sources/multimedia/alsa-utils/alsamixer/die.h`
- **Purpose / integration:** Fatal error API declarations.
- **Key symbols/config + deps:** `__noreturn__` annotations for control-flow correctness.
- **Risks / study notes:** Compiler attributes aid diagnostics; keep signatures in sync.

## `sources/multimedia/alsa-utils/alsamixer/go`
- **Purpose / integration:** Developer helper script to run local `alsamixer` against in-tree/custom ALSA libs.
- **Key symbols/config + deps:** exports `ALSA_MIXER_SIMPLE*`, `LD_PRELOAD`, optional `gdb --args`.
- **Risks / study notes:** Environment is highly machine-specific (`$HOME/hg/alsa-lib`); not production/runtime logic.

## `sources/multimedia/alsa-utils/alsamixer/mainloop.c`
- **Purpose / integration:** Event loop bridging curses input, ALSA poll descriptors, resize handling, and redraw scheduling.
- **Key symbols/config + deps:** `initialize_curses()`, `mainloop()`, `app_shutdown()`; uses `poll`, panel stack, mixer change flags.
- **Risks / study notes:** Mixed stdin+ALSA poll orchestration is critical path; subtle race/ordering bugs can cause stale UI or missed events.

## `sources/multimedia/alsa-utils/alsamixer/mainloop.h`
- **Purpose / integration:** Declares lifecycle functions for curses + app event loop.
- **Key symbols/config + deps:** `initialize_curses`, `mainloop`, `app_shutdown`.
- **Risks / study notes:** API is straightforward; behavior depends heavily on global state modules.

## `sources/multimedia/alsa-utils/alsamixer/mem.c`
- **Purpose / integration:** Checked allocation wrappers used throughout codebase.
- **Key symbols/config + deps:** `ccalloc`, `crealloc`, `cstrdup`, `casprintf`; failure funnels to `fatal_error`.
- **Risks / study notes:** Centralizes OOM semantics (immediate exit), simplifying callers but preventing graceful degradation.

## `sources/multimedia/alsa-utils/alsamixer/mem.h`
- **Purpose / integration:** Allocation wrapper declarations.
- **Key symbols/config + deps:** `casprintf` format attribute for compile-time checking.
- **Risks / study notes:** Keep wrappers consistently used to preserve fail-fast behavior assumptions.

## `sources/multimedia/alsa-utils/alsamixer/menu_widget.c`
- **Purpose / integration:** Shared menu widget key handling and rendering scaffold.
- **Key symbols/config + deps:** `menu_widget_handle_key()`, `menu_widget_create()`; integrates mouse wheel behavior and textbox command mappings.
- **Risks / study notes:** Mouse handling includes queue-drain workaround for `KEY_MOUSE` denial; edge cases around terminal mouse support are common.

## `sources/multimedia/alsa-utils/alsamixer/menu_widget.h`
- **Purpose / integration:** Menu-widget helper API.
- **Key symbols/config + deps:** two helper functions, depends on `widget.h` and `<menu.h>`.
- **Risks / study notes:** Thin abstraction; correctness mainly in implementation.

## `sources/multimedia/alsa-utils/alsamixer/mixer_clickable.c`
- **Purpose / integration:** Maintains clickable rectangular hotspots for mouse-driven mixer interactions.
- **Key symbols/config + deps:** dynamic `clickable_rects`, `clickable_set`, `clickable_clear`, `clickable_find`.
- **Risks / study notes:** On realloc failure it drops all clickables (graceful degradation but UX loss); clear-by-corner-overlap logic is simple and can miss partial-overlap cases.

## `sources/multimedia/alsa-utils/alsamixer/mixer_clickable.h`
- **Purpose / integration:** Clickable-rectangle data model and API.
- **Key symbols/config + deps:** `struct clickable_rect` carries screen bounds + command + optional arg.
- **Risks / study notes:** Coordinates are `short`; extreme terminal sizes could stress assumptions.

## `sources/multimedia/alsa-utils/alsamixer/mixer_controls.c`
- **Purpose / integration:** Builds logical UI controls from ALSA simple elements, respecting view mode and channel topology.
- **Key symbols/config + deps:** `controls[]`, `create_controls()`, `get_*_controls_count()`, `create_controls_for_elem()`, `has_merged_cswitch()`.
- **Risks / study notes:** Flag/channel synthesis is complex and branch-heavy; this is a high-risk area for regressions in unusual hardware channel layouts or merged capture-switch semantics.

## `sources/multimedia/alsa-utils/alsamixer/mixer_controls.h`
- **Purpose / integration:** Defines `struct control` and bitflags consumed by render and input logic.
- **Key symbols/config + deps:** TYPE/HAS/IS flags, channel arrays, `enum_channel_bits`, global `controls` state.
- **Risks / study notes:** Bitfield contract is implicit across modules; adding flags requires auditing all flag arithmetic and masks (`MULTICH_MASK`).

## `sources/multimedia/alsa-utils/alsamixer/mixer_display.c`
- **Purpose / integration:** Full curses rendering pipeline for header/info, controls, bars, switches, focus, and fallback messages.
- **Key symbols/config + deps:** layout globals (`visible_controls`, `control_width`, etc.), `display_controls()`, `compute_controls_layout()`, clickable hotspot creation.
- **Risks / study notes:** Large stateful renderer with many geometry calculations; multibyte width handling and hotspot coordinates are key regression points on resize/localized strings.

## `sources/multimedia/alsa-utils/alsamixer/mixer_display.h`
- **Purpose / integration:** Rendering/layout API used by mixer widget and control lifecycle.
- **Key symbols/config + deps:** init, card/view info draw, controls draw, layout compute.
- **Risks / study notes:** Stable façade; most risk in implementation state coupling.

## `sources/multimedia/alsa-utils/alsamixer/mixer_widget.c`
- **Purpose / integration:** Core controller: mixer object lifecycle, command dispatch, key/mouse behavior, view switching, and top-level widget creation.
- **Key symbols/config + deps:** globals (`mixer`, `mixer_device_name`, `view_mode`, focus indices, change flags), `on_handle_key()`, `select_card_by_name()`, ALSA callbacks.
- **Risks / study notes:** Heavy global mutable state; command decode/encode contract with `bindings.h` is critical, and mouse-command synthesis adds another complex path.

## `sources/multimedia/alsa-utils/alsamixer/mixer_widget.h`
- **Purpose / integration:** Exposes global mixer/UI state and core control APIs to other modules.
- **Key symbols/config + deps:** `enum view_mode`, `enum channel_mask`, extern globals, lifecycle/select/refocus functions.
- **Risks / study notes:** Broad global exposure simplifies module coupling but increases hidden dependencies and testability cost.

## `sources/multimedia/alsa-utils/alsamixer/proc_files.c`
- **Purpose / integration:** “System information” popup listing readable `/proc/asound/*` files and opening them in textbox.
- **Key symbols/config + deps:** fixed item list, `create_proc_files_list()`, shared `menu_widget_handle_key()`, `show_textfile()`.
- **Risks / study notes:** Hardcoded proc paths and fixed array size (7) are simple but inflexible; behavior varies when files are absent.

## `sources/multimedia/alsa-utils/alsamixer/proc_files.h`
- **Purpose / integration:** Proc-file list UI entrypoint declaration.
- **Key symbols/config + deps:** `create_proc_files_list()`.
- **Risks / study notes:** Minimal surface area.

## `sources/multimedia/alsa-utils/alsamixer/textbox.c`
- **Purpose / integration:** Generic scrollable text modal for help/errors/file content.
- **Key symbols/config + deps:** `show_error`, `show_alsa_error`, `show_textfile`, internal scroll state and textbox command handling via `textbox_bindings`.
- **Risks / study notes:** Horizontal/vertical scroll math and multibyte slicing are delicate; ownership of duplicated lines/title must be preserved to avoid leaks.

## `sources/multimedia/alsa-utils/alsamixer/textbox.h`
- **Purpose / integration:** Textbox display API.
- **Key symbols/config + deps:** error/text/file display entrypoints.
- **Risks / study notes:** Straightforward declarations.

## `sources/multimedia/alsa-utils/alsamixer/utils.c`
- **Purpose / integration:** Utility helpers for multibyte display-width calculations and small-file loading.
- **Key symbols/config + deps:** `mbs_at_width`, `get_mbs_width`, `get_max_mbs_width`, `read_file`.
- **Risks / study notes:** `read_file` has a hard 1 MiB cap pattern and newline-append behavior; width logic depends on locale/wcwidth correctness.

## `sources/multimedia/alsa-utils/alsamixer/utils.h`
- **Purpose / integration:** Utility function declarations and `ARRAY_SIZE` macro.
- **Key symbols/config + deps:** shared across most modules.
- **Risks / study notes:** `ARRAY_SIZE` assumes true arrays (not pointers), so misuse is a potential pitfall.

## `sources/multimedia/alsa-utils/alsamixer/volume_mapping.c`
- **Purpose / integration:** Psychoacoustic-ish normalization layer mapping ALSA raw/dB ranges to `[0,1]` and back.
- **Key symbols/config + deps:** `get/set_normalized_*`, dB vs raw fallback, cubic-root-like loudness mapping and linear-dB shortcut for small ranges.
- **Risks / study notes:** Numerical edge handling (`mute`, tiny volume floor, rounding dir) is subtle and central to perceived UX consistency.

## `sources/multimedia/alsa-utils/alsamixer/volume_mapping.h`
- **Purpose / integration:** Public API for normalized playback/capture volume operations.
- **Key symbols/config + deps:** four getters/setters used by control handlers/rendering.
- **Risks / study notes:** API assumes caller passes valid element/channel combos.

## `sources/multimedia/alsa-utils/alsamixer/widget.c`
- **Purpose / integration:** Generic widget/panel stack management and terminal resize propagation.
- **Key symbols/config + deps:** `widget_init`, `widget_free`, `get_active_widget`, `window_size_changed`; globals `screen_lines/screen_cols`.
- **Risks / study notes:** Panel iteration during resize drives all modal rebuilds; cursor visibility synchronization and term capability checks are shared infrastructure risks.

## `sources/multimedia/alsa-utils/alsamixer/widget.h`
- **Purpose / integration:** Widget abstraction definition and APIs for all UI components.
- **Key symbols/config + deps:** `struct widget` with callbacks, flags (`WIDGET_BORDER`, etc.), screen globals.
- **Risks / study notes:** Callback contract is core architecture; every widget implementation must correctly implement `close`/resize behavior to keep stack consistent.

