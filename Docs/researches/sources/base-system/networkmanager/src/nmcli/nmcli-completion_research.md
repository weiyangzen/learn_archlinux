# Research: sources/base-system/networkmanager/src/nmcli/nmcli-completion

Source group: `group-004150-b412dfa2a59b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/nmcli/general.c`
- **Purpose:** Implements `nmcli` command handlers for `general`, `networking`, `radio`, `overview`, and `monitor` objects, including status rendering and state-changing DBus/libnm operations.
- **Important symbols/config:**
  - Field metadata tables: `metagen_general_status`, `metagen_general_permissions`, `metagen_general_logging`.
  - Field presets: `NMC_FIELDS_NM_STATUS_*`, `NMC_FIELDS_NM_CONNECTIVITY`, etc.
  - Command entrypoints: `nmc_command_func_general/networking/radio/overview/monitor`.
  - Async flow helpers: `reload_cb`, `_set_logging_cb`, `_do_networking_on_off_cb`, `_do_radio_wifi_cb`, timeout/permission handlers.
- **Dependencies:** Heavy use of `NMClient`/libnm (state, connectivity, radios, permissions, hostname, DNS, active connections/devices), GLib main loop/signals, `nmc_print_table`, polkit agent startup (`nmc_start_polkit_agent_start_try`), DBus helpers.
- **Integration role:** Core runtime dispatcher for top-level operational commands; feeds shared output/meta layer (`utils.c/h`) and command table dispatch (`nmcli.c`).
- **Risks/study notes:**
  - Many async commands rely on `nmc->should_wait++` + callback `quit()`; missing increments/callbacks would hang/exit early.
  - Permission printing waits on `NM_CLIENT_PERMISSIONS_STATE` with timeout; race-safe but timing-sensitive.
  - Deprecated WiMAX fields are intentionally omitted from output.
  - `device_overview()` prints `"autoconnect"` when `autoconnect` is false (string can be misread; check intent).
  - Duplicate `#include "common.h"` appears (harmless but noisy).

## `sources/base-system/networkmanager/src/nmcli/meson.build`
- **Purpose:** Build/install definition for `nmcli`, completion script, and metadata generator target.
- **Important symbols/config:**
  - `if enable_nmcli`: conditionally builds/install main `nmcli` executable and bash completion.
  - `gen-metadata-nm-settings-nmcli` executable always defined; XML generation path differs by `enable_docs`.
  - Documentation consistency test: `check-local-gen-metadata-nm-settings-nmcli`.
- **Dependencies:** Links `libnm` + GLib + readline/editline plus multiple internal libs (`libnmc_*`, `libnm_*`, `libc_siphash`), linker script args.
- **Integration role:** Wiring point between nmcli sources and NetworkManager build system; also enforces generated metadata drift checks in docs-enabled builds.
- **Risks/study notes:**
  - Feature flags (`enable_nmcli`, `enable_docs`) materially change outputs/tests.
  - Metadata XML is generated vs copied depending on docs mode; behavior differences can hide generator drift if docs disabled.

## `sources/base-system/networkmanager/src/nmcli/nmcli-completion`
- **Purpose:** Bash completion frontend that delegates completion intelligence to `nmcli --complete-args`.
- **Important symbols/config:**
  - `_nmcli_array_delete_at`: trims word arrays around cursor.
  - `_nmcli`: preprocesses tokenization/unquoting, invokes `command nmcli --complete-args`, escapes candidates safely.
  - Exit code handling: status `65` triggers filename completion fallback (`compopt -o default`).
- **Dependencies:** Bash completion framework (`_init_completion`, `compgen`, `COMPREPLY`), runtime `nmcli`.
- **Integration role:** Thin adapter around binary-provided completions; keeps shell-side logic mostly about quoting/escaping.
- **Risks/study notes:**
  - Complex quoting/escaping paths (`'`, `"`, backslash, spaces, `!`, `:`) are brittle; shell-version quirks likely.
  - Uses `xargs printf` unquoting trick; may behave unexpectedly with edge-case tokens.
  - Reliance on `command nmcli` avoids alias recursion, which is intentional.

## `sources/base-system/networkmanager/src/nmcli/nmcli.c`
- **Purpose:** Main program entry: global CLI state, option parsing, color/palette handling, signal handling, dispatch to object command handlers, lifecycle cleanup.
- **Important symbols/config:**
  - Global state: static `NmCli nm_cli`, global `loop`.
  - Dispatch table: `nmcli_cmds` mapping objects (`general`, `networking`, `radio`, `connection`, etc.).
  - Option parser: `process_command_line()` with completion-aware behavior.
  - Color system: `_NMC_COLOR_PALETTE_INIT`, `check_colors*`, `parse_color_scheme`, `set_colors`.
  - Signal path: `signal_handler`, `nmcli_sigint` helpers.
- **Dependencies:** GLib main loop/signals, libnm client, readline/editline, shared helpers from `utils/common/*`, command handlers from other modules.
- **Integration role:** Central orchestrator; sets runtime policy (timeouts, print modes, fields, color policy, offline/overview flags) consumed by all subcommands.
- **Risks/study notes:**
  - `matches_arg()` mutates argv progression and supports `--opt=value`; subtle parser logic merits careful tests.
  - Color config searches user + system `terminal-colors.d`; malformed scheme logs debug and falls back silently.
  - Completion mode rewrites argv (`--complete-args`) and suppresses normal error codes.
  - Cleanup handles pager child synchronization and resource release; failures here can leak fds/processes.

## `sources/base-system/networkmanager/src/nmcli/nmcli.h`
- **Purpose:** Public internal header defining `nmcli` core types, enums, command interface, shared globals/prototypes.
- **Important symbols/config:**
  - Exit codes `NMCResultCode` (notably `NMC_RESULT_COMPLETE_FILE = 65`).
  - Output model: `NMCPrintOutput`, `NmcConfig`, `NmcColorPalette`, output field structs.
  - Runtime context: `NmCli` struct (client, timeout, flags, palette buffer, offline data, etc.).
  - Command contract: `NMCCommand` with capability flags (`needs_client`, `needs_nm_running`, `supports_offline`, `needs_offline_conn`).
- **Dependencies:** libnm/meta-setting APIs, GLib types.
- **Integration role:** Contract boundary across all `src/nmcli/*.c` compilation units.
- **Risks/study notes:**
  - `NmCli` uses immutable/mutable union pattern for config; misuse can be confusing.
  - Bitfield flags in `NMCCommand` drive runtime checks in dispatcher; correctness depends on each command table entry.

## `sources/base-system/networkmanager/src/nmcli/polkit-agent.c`
- **Purpose:** Optional interactive polkit listener for privileged operations.
- **Important symbols/config:**
  - Prompt callback: `polkit_read_passwd()` prints action/message and requests hidden password input.
  - Initialization: `nmc_polkit_agent_init()` attaches listener to existing NMClient DBus connection or system bus.
  - Lifecycle: `nmc_polkit_agent_fini()`, `nmc_start_polkit_agent_start_try()`.
- **Dependencies:** `nm-polkit-listener` helper library, GLib DBus, `nmc_readline_echo`/printing utilities.
- **Integration role:** Invoked by command handlers before privileged operations (only when `--ask`/interactive mode enabled).
- **Risks/study notes:**
  - Non-interactive mode intentionally skips registration; privileged ops may fail without prompt.
  - Error path is warning-only in `start_try`, so caller must tolerate missing agent.

## `sources/base-system/networkmanager/src/nmcli/polkit-agent.h`
- **Purpose:** Interface for polkit agent init/fini/start helpers.
- **Important symbols/config:** `nmc_polkit_agent_init`, `nmc_polkit_agent_fini`, `nmc_start_polkit_agent_start_try`.
- **Dependencies:** `nmcli.h` for `NmCli`.
- **Integration role:** Small API surface used by command modules and cleanup.
- **Risks/study notes:** Minimal; main concern is consistent lifecycle calls around `NmCli.pk_listener`.

## `sources/base-system/networkmanager/src/nmcli/settings.c`
- **Purpose:** Setting-level behavior helpers: interactive consistency prompts, property get/set adapters via metadata layer, validation/coercion, and environment callbacks.
- **Important symbols/config:**
  - Notify handlers for coupled properties:
    - IPv4/IPv6 addresses ↔ method (`manual`/`auto`) sync.
    - Proxy `method=none` clears PAC fields.
    - Wireless band/channel warning for infra mode.
    - Connection controller warning/removal of IP settings.
  - Meta access helpers: `nmc_setting_get_property*`, `nmc_setting_set_property`, `nmc_setting_get_valid_properties`, allowed values, descriptions.
  - Environment singleton: `nmc_meta_environment` with warning and device/connection providers.
  - Special coercion: `_set_fcn_precheck_connection_secondaries()` resolves IDs to UUIDs and enforces VPN-only secondaries.
- **Dependencies:** libnm setting objects, meta-setting access APIs, nmcli I/O helpers, connection lookup helpers.
- **Integration role:** Backbone for `nmcli connection edit/modify/show` behavior and user-facing property semantics.
- **Risks/study notes:**
  - Several callbacks use `static` function-local state (`answered`, `answer`, `old_value`), which is simple but globally shared per process and not per-object.
  - Code comments acknowledge signal/notify ordering limitations in IPv6 edit flow.
  - Freezing/thawing notify around property set is crucial for consistent side-effect handling.

## `sources/base-system/networkmanager/src/nmcli/settings.h`
- **Purpose:** Declarations for setting handlers and property/meta helper APIs.
- **Important symbols/config:** handler connect functions, get/set/describe/property name translation APIs, `setting_details()`.
- **Dependencies:** `nm-meta-setting-desc.h`, `nmcli.h`.
- **Integration role:** Shared header for modules that inspect/edit connection settings.
- **Risks/study notes:** API breadth implies many callsites depend on consistent prop-name mapping (`dhcp-send-hostname*` aliases).

## `sources/base-system/networkmanager/src/nmcli/utils.c`
- **Purpose:** Core utility layer for argument parsing, metadata-driven output selection/rendering, color handling at print-time, pager management, and misc CLI helpers.
- **Important symbols/config:**
  - Meta type implementation: `nmc_meta_type_generic_info`.
  - Argument walkers: `next_arg`, `nmc_parse_args`, option/help checks.
  - Output engine:
    - Field selection parser (`_output_selection_parse`, `parse_output_fields`).
    - Table model build (`_print_fill`) and renderer (`_print_do`).
    - Public `nmc_print_table`.
  - Terminal helpers: `nmc_colorize`, color stripping, UTF-8 width calculation, progress animation.
  - Pager: `nmc_terminal_spawn_pager()` with secure-mode checks and fallback.
- **Dependencies:** GLib containers/utf8, libnm metadata selection APIs, POSIX process/syscall APIs (`fork`, `execvpe`, `pipe`, `prctl`), nmcli config/types.
- **Integration role:** Shared infrastructure used by virtually every command path for parsing and display.
- **Risks/study notes:**
  - Output pipeline is complex; bugs likely around nested field selections and multiline/tabular branch differences.
  - Pager code modifies stdout/stderr to pipe; cleanup must wait child correctly (handled in `nmc_cleanup` in `nmcli.c`).
  - `nmc_string_screen_width` subtracts ANSI escape chars; correctness depends on escape parser assumptions.

## `sources/base-system/networkmanager/src/nmcli/utils.h`
- **Purpose:** Public utility declarations/macros/types and large enum catalog of generic info IDs used by metadata getters.
- **Important symbols/config:**
  - `nmc_arg_t`, parser/printing helper prototypes.
  - `NmcGenericInfoType` enum families (general status/permissions/logging, IP config, connection/device detail sets, etc.).
  - `NMC_HANDLE_COLOR` macro for dual text/color accessor paths.
  - `NmcMetaGenericInfo` struct and helper macros (`NMC_META_GENERIC*`).
  - Global print macros `nmc_print`/`nmc_printerr`.
- **Dependencies:** `nmcli.h`, libnm meta types/localization.
- **Integration role:** Glue contract between command-specific metadata definitions (e.g., `general.c`, `devices.c`, `connections.c`) and generic table renderer.
- **Risks/study notes:**
  - Enum ordering and `_NUM` sentinels are ABI-like internal contracts for metadata arrays; mismatches can cause out-of-bounds logic bugs.
  - Macro-heavy API improves brevity but reduces debuggability; careful expansion tracing is needed during maintenance.

