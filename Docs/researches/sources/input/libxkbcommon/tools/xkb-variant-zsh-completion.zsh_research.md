# Research: sources/input/libxkbcommon/tools/xkb-variant-zsh-completion.zsh

Source group: `group-022793-03d43cea6159`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libxkbcommon/tools/messages.c`
- Purpose: Generated registry mapping `enum xkb_message_code` to stable human-readable labels.
- Important symbols/config: `xkb_messages[]`, `xkb_message_get_all()`, `xkb_message_get()`, `_XKB_LOG_MESSAGE_MIN_CODE/_MAX_CODE`, `ARRAY_SIZE`.
- Dependencies: `messages-codes.h`, `messages.h`, `utils.h`.
- Integration role: Central lookup used by tools for consistent diagnostics text.
- Risks: Generated artifact can drift from template/script if not regenerated; lookup is linear (fine at current size, but O(n)).
- Study notes: Range check first, then exact-code scan; `NULL` return is explicit “unknown code”.

## `sources/input/libxkbcommon/tools/messages.c.jinja`
- Purpose: Jinja source template that generates `messages.c`.
- Important symbols/config: `entries` loop, `entry.message_code_constant(visibility)`, emitted `xkb_messages[]`; explicit comment that binary search is intentionally skipped.
- Dependencies: Generation pipeline/script (`update-message-registry.py` referenced in output header).
- Integration role: Single source of truth for emitted message table format.
- Risks: Template/output divergence if script or entry schema changes; whitespace/format coupling for review diffs.
- Study notes: Mirrors runtime API exactly (`xkb_message_get_all`, `xkb_message_get`), minimizing manual edits.

## `sources/input/libxkbcommon/tools/messages.h`
- Purpose: Public interface for message registry access in tools.
- Important symbols/config: `struct xkb_message_entry { code, label }`, `xkb_message_get_all`, `xkb_message_get`.
- Dependencies: `messages-codes.h`, `stddef.h`.
- Integration role: Shared contract between generated table and callers.
- Risks: ABI/API break if struct fields/order change.
- Study notes: API supports both iteration (`get_all`) and point lookup (`get`).

## `sources/input/libxkbcommon/tools/registry-list.c`
- Purpose: CLI program to parse XKB registry and print models/layouts/options as YAML-like text.
- Important symbols/config: `usage()`, `main()`, options `--verbose --ruleset --skip-default-paths --load-exotic`; `RXKB_CONTEXT_*` flags.
- Dependencies: `xkbcommon/xkbregistry.h`, libc getopt/locale APIs.
- Integration role: Backend for `xkbcli list`-style listing workflows and completion scripts consuming YAML.
- Risks: Uses `assert()` for non-empty model/layout/option lists (can abort on malformed/minimal registries); output formatting must stay stable for downstream parsers.
- Study notes: Verbosity maps to `ERROR/INFO/DEBUG`; positional args become include paths and can disable defaults.

## `sources/input/libxkbcommon/tools/tools-common.c`
- Purpose: Shared implementation utilities for xkb tools: state/event printing, option parsing, backend selection, command dispatch helpers.
- Important symbols/config: `tools_print_*` family, `tools_parse_controls`, `tools_parse_modifiers_mappings`, `tools_parse_shortcuts_*`, `xkb_machine_builder_new_from_options`, `tools_exec_command`, `select_backend`.
- Dependencies: libxkbcommon core/compose APIs, internal headers (`src/keymap.h`, `src/utf8-decoding.h`, etc.), platform APIs (`termios`/Win32), `darray`.
- Integration role: Core glue used by interactive/dump/compile tools for consistent UX, parsing semantics, and machine-builder setup.
- Risks: Complex string parsing paths (comma/plus/colon grammars) are error-prone; many static_assert bit assumptions require enum stability; platform-conditional behavior differences; formatting changes can break scripts/tests.
- Study notes: Supports both verbose multiline and compact single-line output; compose handling is stateful and reset on composed/cancelled; careful cleanup helpers exist for dynamic arrays.

## `sources/input/libxkbcommon/tools/tools-common.h`
- Purpose: Shared declarations/types/macros for tool binaries.
- Important symbols/config: `print_state_options` bitflags, `xkb_machine_options` structure, parser/build API declarations, `ARRAY_SIZE`.
- Dependencies: libxkbcommon headers, internal `src/keymap.h`, `darray.h`.
- Integration role: Common contract across all tool sources; encodes CLI feature model (controls, modifier remap, shortcut mapping).
- Risks: Flag semantics are tightly coupled to tool docs and output behavior; macro-based defaults can hide init mistakes.
- Study notes: `xkb_machine_options_new()` provides safe zero-initialized baseline for optional CLI tweaks.

## `sources/input/libxkbcommon/tools/xkb-layout-zsh-completion.zsh`
- Purpose: Zsh completion for `XKB_DEFAULT_LAYOUT`/layout values.
- Important symbols/config: Calls `xkbcli list`; primary `yq` query plus `sed` fallback.
- Dependencies: `xkbcli`, `yq` (preferred), `sed` fallback, zsh completion helpers.
- Integration role: User shell UX layer consuming YAML output from list tool.
- Risks: Parsing depends on exact YAML text shape; fallback regexes are brittle.
- Study notes: Filters only base layouts (`variant == ""`), emitting `layout:description`.

## `sources/input/libxkbcommon/tools/xkb-model-zsh-completion.zsh`
- Purpose: Zsh completion for model values.
- Important symbols/config: `yq_prog='.models[] | "\(.name):\(.description)"'`; `sed` fallback.
- Dependencies: `xkbcli list`, `yq`, `sed`.
- Integration role: Completion frontend for model selection options/env vars.
- Risks: Same YAML-shape fragility; fallback assumes predictable indentation.
- Study notes: Straight mapping model name to description.

## `sources/input/libxkbcommon/tools/xkb-options-zsh-completion.zsh`
- Purpose: Zsh completion for options, including grouped/second-stage option expansion.
- Important symbols/config: Builds `_values` state machine with `->option-*`; dynamic subgroup fetch via `yq`.
- Dependencies: `xkbcli list`, `yq`, `sed` fallback, zsh completion framework.
- Integration role: Rich completion for `--options` and `XKB_DEFAULT_OPTIONS`.
- Risks: Multi-stage parsing has many quoting/escaping paths; option names containing `:` are specially escaped.
- Study notes: Fallback path directly describes full options if `yq` missing.

## `sources/input/libxkbcommon/tools/xkb-variant-zsh-completion.zsh`
- Purpose: Zsh completion for layout variants.
- Important symbols/config: Detects current `--layout` in `opt_args` and scopes variant candidates accordingly.
- Dependencies: `xkbcli list`, `yq`, zsh helpers.
- Integration role: Context-aware completion improving variant correctness.
- Risks: Complex quoting in injected `yq` expressions; dependency on `opt_args` calling context.
- Study notes: Exposes both `layout(variant)` and bare `variant` completion forms.

## `sources/input/libxkbcommon/tools/xkbcli-bash-completion.sh`
- Purpose: Bash completion for `xkbcli` and subcommands by parsing help output at runtime.
- Important symbols/config: `___xkbcli_main`, `___xkbcli_subcommand`, `_parse_help`, `_parse_usage`, special file-arg cases.
- Dependencies: bash-completion API (`_init_completion`, `_parse_help`, etc.), `xkbcli --help`.
- Integration role: Auto-adapting completion with low manual maintenance when help text is authoritative.
- Risks: Strong coupling to help text format/indentation; command execution in completion path can be slow/fail.
- Study notes: Supports root-command completion and subcommand-specific option completion.

## `sources/input/libxkbcommon/tools/xkbcli-compile-compose.1`
- Purpose: Man page for compose compilation tool.
- Important symbols/config: Options `--file` (deprecated), `--locale`, `--test`, `--verbose`.
- Dependencies: Tool behavior/docs consistency.
- Integration role: User-facing contract for `xkbcli compile-compose`.
- Risks: Deprecated `--file` must remain documented until removal; docs drift vs implementation.
- Study notes: Supports stdin via `-` and positional file argument.

## `sources/input/libxkbcommon/tools/xkbcli-compile-keymap.1`
- Purpose: Man page for keymap compile/serialize tool.
- Important symbols/config: Input/output format controls, include path controls, RMLVO options, output modes (`--kccgst`, `--rmlvo`, `--modmaps`), strictness/serialization flags.
- Dependencies: CLI parser implementation and keymap pipeline.
- Integration role: Comprehensive spec for one of the primary xkbcli subcommands.
- Risks: Large option surface increases doc/code mismatch risk.
- Study notes: Clearly defines mutual influence of environment-name defaults via `--enable-environment-names`.

## `sources/input/libxkbcommon/tools/xkbcli-dump-keymap-wayland.1`
- Purpose: Man page for dumping compositor keymap on Wayland.
- Important symbols/config: Format/strict/serialization flags; `--raw`.
- Dependencies: Wayland runtime availability.
- Integration role: Debug workflow documentation.
- Risks: Output explicitly unstable; consumers should not assume strict machine-readable stability.
- Study notes: Emphasizes debugging use and compositor requirement.

## `sources/input/libxkbcommon/tools/xkbcli-dump-keymap-x11.1`
- Purpose: Man page for dumping keymap from X server.
- Important symbols/config: Format/strict/serialization flags, help/verbose.
- Dependencies: X11 runtime.
- Integration role: X11 counterpart to Wayland dump tool.
- Risks: Same stability caveat for debugging output.
- Study notes: Slightly smaller option set than Wayland variant (`--raw` absent).

## `sources/input/libxkbcommon/tools/xkbcli-how-to-type.1`
- Purpose: Man page for finding key sequences for a Unicode code point or keysym.
- Important symbols/config: Input interpretation rules, `--keysym`, compose toggle, keymap/RMLVO options.
- Dependencies: Keymap resolution and optional compose support.
- Integration role: Documents conversion/query behavior and ambiguity handling.
- Risks: Argument interpretation edge cases (e.g., digits as keysym name vs numeric value) can confuse users.
- Study notes: Examples section is important for disambiguation (`97`, `0x61`, `U+0061`, `a`).

## `sources/input/libxkbcommon/tools/xkbcli-info.1`
- Purpose: Man page for `xkbcli info`.
- Important symbols/config: Output promise: YAML 1.2.
- Dependencies: Info subcommand implementation.
- Integration role: Minimal top-level reference.
- Risks: Sparse docs can under-specify fields/compat guarantees.
- Study notes: Treat as schema-lite; inspect implementation for exact keys.

## `sources/input/libxkbcommon/tools/xkbcli-interactive-evdev.1`
- Purpose: Man page for evdev interactive debugger.
- Important symbols/config: Device permission requirements; state/machine options (`--legacy-state-api`, controls/modifier/shortcut mappings), compose, consumed mode, report style flags.
- Dependencies: `/dev/input/event*`, privileges/group membership.
- Integration role: Documents richest interactive mode and advanced remapping features.
- Risks: Many inter-option implications (`implies` rules) are easy to misuse; typo `.Ppr` indicates doc quality issue.
- Study notes: Supports stdin/keymap file and RMLVO path; includes X11 offset toggle with warning.

## `sources/input/libxkbcommon/tools/xkbcli-interactive-wayland.1`
- Purpose: Man page for Wayland interactive debugger.
- Important symbols/config: `--local-state`, `--legacy-state-api`, controls/remap options implying local state, keymap override, compose/output style flags.
- Dependencies: Running Wayland compositor.
- Integration role: Wayland-specific interactive contract.
- Risks: Option implication complexity; behavior depends on compositor state updates unless local state enabled.
- Study notes: `--legacy-state-api=false` explicitly implies local-state mode.

## `sources/input/libxkbcommon/tools/xkbcli-interactive-x11.1`
- Purpose: Man page for X11 interactive debugger.
- Important symbols/config: Similar to Wayland interactive set; overlay docs limited to `overlay1-2`.
- Dependencies: Running X server.
- Integration role: X11-specific interactive contract.
- Risks: Divergence risk vs wayland/evdev docs if options evolve unevenly.
- Study notes: Shares same machine/remap concepts and consumed-mode toggles.

## `sources/input/libxkbcommon/tools/xkbcli-list.1`
- Purpose: Man page for listing MLVO data from registry.
- Important symbols/config: Positional xkb base paths; `--ruleset`, `--skip-default-paths`, `--load-exotic`, verbosity.
- Dependencies: Registry parser/data availability.
- Integration role: Documents output source for completion scripts and automation.
- Risks: YAML format stability matters to downstream parsers.
- Study notes: Declares YAML 1.2 output and positional include-path semantics.

## `sources/input/libxkbcommon/tools/xkbcli-zsh-completion.zsh`
- Purpose: Full zsh completion dispatcher for `xkbcli` and `xkbcli-*` binaries.
- Important symbols/config: Command tables, reusable option arrays (`interactive_common`, `dump_common`, `rmlvo_opts_common`), helper completers for modifiers/layout mappings/controls/keysyms.
- Dependencies: zsh completion system, helper scripts `_xkb_model/_xkb_layout/_xkb_variant/_xkb_options`, `/usr/include/...xkbcommon-keysyms.h` for keysym completion.
- Integration role: Primary zsh UX layer mirroring CLI/manpage capabilities.
- Risks: Several typos likely bugs (`latch-simulations`, `xkb conbtrols`) can degrade UX; tight coupling to option names and supported formats.
- Study notes: Handles both top-level `xkbcli` and direct `xkbcli-*` service forms; enforces some mutual exclusions via `_arguments`.

## `sources/input/libxkbcommon/tools/xkbcli.1`
- Purpose: Top-level man page for `xkbcli` umbrella command.
- Important symbols/config: Global `--help/--version`; command catalog with per-subcommand references.
- Dependencies: Availability of compiled subcommands.
- Integration role: Entry point documentation and command discovery.
- Risks: Must stay synchronized with compile-time feature flags and `xkbcli.c` usage text.
- Study notes: Explicitly warns not all tools are available on every system.

## `sources/input/libxkbcommon/tools/xkbcli.c`
- Purpose: Main dispatcher binary for `xkbcli`; parses global flags and execs subcommand executables.
- Important symbols/config: `usage()`, `main()`, `getopt_long("+hV", ...)`, `LIBXKBCOMMON_VERSION`, compile-time command blocks under `HAVE_XKBCLI_*`.
- Dependencies: `tools-common.h` (`tools_exec_command`), libc getopt/locale.
- Integration role: Front door routing to `xkbcli-<subcommand>` binaries in tool path.
- Risks: Help text format is intentionally parsed by bash completion, so indentation/string changes are compatibility-sensitive; runtime failure if expected subcommand binary missing.
- Study notes: Command availability in help is compile-time gated; dispatch is runtime via constructed executable path.

