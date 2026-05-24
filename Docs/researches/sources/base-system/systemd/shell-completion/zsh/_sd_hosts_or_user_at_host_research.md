# Research: sources/base-system/systemd/shell-completion/zsh/_sd_hosts_or_user_at_host

Source group: `group-008573-68b24fb66c35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/shell-completion/zsh/_bootctl`
- **Purpose:** Zsh completion for `bootctl` commands/options plus entry ID/file completions.
- **Important symbols/config:** `__bootctl` wrapper (`--no-pager`), `_bootctl_comp_ids`, per-command handlers (`set-default`, `link`, `kernel-inspect`, etc.), `_arguments` option table.
- **Dependencies:** Runtime `bootctl`, Zsh completion helpers (`_wanted`, `_files`, `_directories`, `_describe`).
- **Integration role:** Provides command-aware arg completion for systemd-boot management workflows.
- **Risks:** ID extraction uses `__bootctl list | while ...` with array mutation in loop; pipeline scoping can make this brittle and potentially empty on some shells/settings.
- **Study notes:** Good minimal pattern for “global options + subcommand dispatcher + per-subcommand completers”.

## `sources/base-system/systemd/shell-completion/zsh/_busctl`
- **Purpose:** Rich contextual completion for D-Bus operations via `busctl`.
- **Important symbols/config:** `_busctl_commands`, dynamic resolvers (`_busctl_get_service_names`, `_busctl_get_objects`, `_busctl_get_interfaces`, `_busctl_get_members`, `_busctl_get_signature`), `__dbus_matchspec`.
- **Dependencies:** `busctl` introspection/calls, D-Bus runtime state, shared helpers (`_sd_hosts_or_user_at_host`, `_sd_machines`).
- **Integration role:** One of the most dynamic completers; maps argument positions to live bus metadata.
- **Risks:** Heavy runtime calls can be slow; parsing assumes stable `busctl` output shape; empty/error output silently degrades suggestions.
- **Study notes:** Strong reference for multi-stage completions keyed by `CURRENT`.

## `sources/base-system/systemd/shell-completion/zsh/_coredumpctl`
- **Purpose:** Completion for coredump querying and debugger/dump actions.
- **Important symbols/config:** `_coredumpctl_commands`, dynamic `_dumps` list built from `coredumpctl list -q --no-legend | awk`.
- **Dependencies:** `coredumpctl`, `awk`, available journal/coredump metadata.
- **Integration role:** Adds command and target coredump selection in a compact script.
- **Risks:** Field-based parsing (`$4`) is format-sensitive; no caching; expensive on large journals.
- **Study notes:** Simple “command list + positional entity completion” model.

## `sources/base-system/systemd/shell-completion/zsh/_hostnamectl`
- **Purpose:** Completion for hostname/chassis/deployment metadata commands.
- **Important symbols/config:** Per-command stubs (`_hostnamectl_hostname`, `_hostnamectl_chassis`, etc.), static chassis value list, `_hostnamectl_get_json`.
- **Dependencies:** `hostnamectl --json=help`, shared host/machine completers.
- **Integration role:** Mostly message-driven guidance with a few concrete enums.
- **Risks:** Limited depth (many args just `_message`); not much validation of value syntax.
- **Study notes:** Lightweight completion appropriate for mostly free-form setters.

## `sources/base-system/systemd/shell-completion/zsh/_journalctl`
- **Purpose:** Advanced completion for journal filters, fields, boot IDs, facilities, namespaces.
- **Important symbols/config:** `_journalctl_fields`, `_journalctl_field_values`, `_journalctl_boots`, mode parsing into `_sys_service_mgr`, final catch-all `_journalctl_none`.
- **Dependencies:** `journalctl` output, `_call_program`, shared `_sd_outputmodes`, `_sd_machines`.
- **Integration role:** Central completer for a high-option CLI; handles cross-option context (`--user/--system`, file/machine/root modes).
- **Risks:** Many dynamic queries can be slow; correctness depends on output parsing and field names; subtle typo-prone areas (e.g., cursor field naming) can break specific completions.
- **Study notes:** Good example of pre-parsing command line to build completion-time execution context.

## `sources/base-system/systemd/shell-completion/zsh/_kernel-install`
- **Purpose:** Completion for `kernel-install add/remove`.
- **Important symbols/config:** `_kernel-install_kernels` (from `/lib/modules` or `/boot/$MACHINE_ID`), `_kernel-install_images` (`/boot/vmlinuz-*`).
- **Dependencies:** `/etc/machine-id`, filesystem layout.
- **Integration role:** Minimal positional completion for version and kernel image paths.
- **Risks:** Assumes standard boot/module paths; weak behavior on custom layouts.
- **Study notes:** Straightforward filesystem-backed completer.

## `sources/base-system/systemd/shell-completion/zsh/_localectl`
- **Purpose:** Completion for locale/keymap/X11-keymap management.
- **Important symbols/config:** `_localectl_set-locale` with `KEY=VALUE` behavior, `_localectl_set-keymap`, `_localectl_set-x11-keymap` parsing `xkeyboard-config` `base.lst`.
- **Dependencies:** `localectl`, `pkg-config`, `xkeyboard-config` data files.
- **Integration role:** Bridges locale and keyboard ecosystems into shell completion.
- **Risks:** X11 keymap parsing depends on file format conventions; no fallback messaging if `pkg-config` unavailable in that branch.
- **Study notes:** Useful reference for mixed static+dynamic completion and assignment-style args.

## `sources/base-system/systemd/shell-completion/zsh/_loginctl`
- **Purpose:** Completion for sessions, users, seats, and related control commands.
- **Important symbols/config:** Collectors (`_loginctl_all_sessions/users/seats`), loop-generated per-command completers, `zstyle`-aware verbose descriptions.
- **Dependencies:** `loginctl list-*`, zstyle settings, shared host/machine/output helpers.
- **Integration role:** Reuses common entity pools across many subcommands.
- **Risks:** Runtime queries on every completion can cost latency; parsing assumes `--no-legend` stable columns.
- **Study notes:** Good pattern for DRY command families via function-generation loops.

## `sources/base-system/systemd/shell-completion/zsh/_machinectl`
- **Purpose:** Completion for machine/image lifecycle, transfer, and file operations.
- **Important symbols/config:** `__machinectl_get_images`, `_machinectl_commands`, large `case` by command+position.
- **Dependencies:** `machinectl`, shared `_sd_machines`, filesystem path completion.
- **Integration role:** High-coverage completer for both runtime machines and stored images.
- **Risks:** Command mismatch bug risk: command list has `set-limits`, dispatcher checks `set-limit`; that path likely never triggers intended completion.
- **Study notes:** Large positional dispatcher with many subcommand-specific arg rules.

## `sources/base-system/systemd/shell-completion/zsh/_networkctl`
- **Purpose:** Completion for link-centric `networkctl` commands.
- **Important symbols/config:** `_networkctl_commands`, live link extraction from `networkctl list --no-legend`, JSON mode helper.
- **Dependencies:** `networkctl`, `_call_program`.
- **Integration role:** Supplies link names/descriptions for operational commands (`status`, `up`, `reconfigure`, etc.).
- **Risks:** Parsing based on word positions may break with format changes; limited per-command depth beyond link argument.
- **Study notes:** Practical “command gate + shared entity list” structure.

## `sources/base-system/systemd/shell-completion/zsh/_oomctl`
- **Purpose:** Basic completion for `oomctl` (`dump`, `help`) and common options.
- **Important symbols/config:** `_oomctl_commands`, simple dispatcher.
- **Dependencies:** Minimal; standard Zsh completion helpers.
- **Integration role:** Thin CLI coverage for a small command surface.
- **Risks:** No specialized argument completion for future command expansion.
- **Study notes:** Minimal baseline completion skeleton.

## `sources/base-system/systemd/shell-completion/zsh/_resolvectl`
- **Purpose:** Completion for resolver query/config commands and DNS query modifiers.
- **Important symbols/config:** Dynamic enum loaders (`_resolvectl_protocols/types/classes`), static `_resolvectl_commands`.
- **Dependencies:** `resolvectl`/`systemd-resolve` help outputs, `_net_interfaces`.
- **Integration role:** Primarily option completion; subcommand list exposed.
- **Risks:** `_resolvectl_commands` only actively describes at `CURRENT==1`; deep per-subcommand arg completion is largely absent.
- **Study notes:** Good for dynamic enum extraction from `--help` style command outputs.

## `sources/base-system/systemd/shell-completion/zsh/_run0`
- **Purpose:** Completion for `run0` transient execution/service options.
- **Important symbols/config:** `_run0_unit_properties`, `_run0_slices`, extensive `args` array with aliases and mutually exclusive options.
- **Dependencies:** `systemctl list-units -t slice`, user/group/env completers.
- **Integration role:** Exposes many systemd-run-like knobs for privilege/context changes.
- **Risks:** Static property list can drift from runtime capabilities; option matrix is complex and error-prone.
- **Study notes:** Strong example of dense `_arguments` specification with option conflict modeling.

## `sources/base-system/systemd/shell-completion/zsh/_sd_bus_address`
- **Purpose:** Value completer for `DBUS_*_BUS_ADDRESS` syntax components.
- **Important symbols/config:** `_values` state machine for `unix/tcp/unixexec/x-machine-unix`, `_sd_bus_get_guid`.
- **Dependencies:** `busctl call ... GetId`, helpers (`_hosts`, `_files`, `_pids`, `_sd_machines`).
- **Integration role:** Shared low-level completer for address-string environments.
- **Risks:** D-Bus call dependency at completion-time may fail/lag; escaping/format handling is subtle.
- **Study notes:** Useful for complex “key=value,key=value” protocol-style completions.

## `sources/base-system/systemd/shell-completion/zsh/_sd_hosts_or_user_at_host`
- **Purpose:** Shared helper combining `user@host` and host-only completions.
- **Important symbols/config:** `_alternative` with `_user_at_host` and `_hosts`.
- **Dependencies:** Standard Zsh host/user completers.
- **Integration role:** Reused by many `-H/--host` options across systemd tools.
- **Risks:** Very low; depends on user/host completion backends.
- **Study notes:** Small reusable abstraction point.

## `sources/base-system/systemd/shell-completion/zsh/_sd_machines`
- **Purpose:** Shared machine/container name completion.
- **Important symbols/config:** `__sd_machines_get_machines` from `machinectl list ...` plus `.host`.
- **Dependencies:** `machinectl`, `sort`.
- **Integration role:** Common backend for `--machine` options.
- **Risks:** Requires machined availability; output parsing assumptions.
- **Study notes:** Canonical shared completer consumed broadly.

## `sources/base-system/systemd/shell-completion/zsh/_sd_outputmodes`
- **Purpose:** Shared output mode enum completion.
- **Important symbols/config:** Static `_output_opts` list (`short`, `json`, `cat`, `with-unit`, etc.).
- **Dependencies:** None beyond `_describe`.
- **Integration role:** Centralizes repeated `--output=` mode suggestions.
- **Risks:** Static list can lag systemd additions/removals.
- **Study notes:** Good candidate for dynamic generation if drift becomes frequent.

## `sources/base-system/systemd/shell-completion/zsh/_sd_unit_files`
- **Purpose:** Shared completer for unit file paths by extension.
- **Important symbols/config:** `_files -g '*.(automount|...|timer)'`.
- **Dependencies:** Filesystem.
- **Integration role:** Reused where commands expect unit filenames rather than active unit names.
- **Risks:** Excludes newer/custom unit-like suffixes unless updated.
- **Study notes:** Clean reusable file-glob helper.

## `sources/base-system/systemd/shell-completion/zsh/_storagectl`
- **Purpose:** Basic completion for `storagectl` commands/options.
- **Important symbols/config:** `_storagectl_commands`, JSON/system/user mode options.
- **Dependencies:** Minimal.
- **Integration role:** Thin command surface exposure.
- **Risks:** No entity-level completion for volumes/providers/templates yet.
- **Study notes:** Skeleton likely intended for future expansion.

## `sources/base-system/systemd/shell-completion/zsh/_systemctl.in`
- **Purpose:** Full-featured `systemctl` completion template (rendered to `_systemctl` via Jinja).
- **Important symbols/config:** Command groups, `__systemctl` wrapper, caching (`_store_cache/_retrieve_cache`, `_systemctl_caching_policy`), many entity filters (`_filter_units_by_property`), shared completers.
- **Dependencies:** Live `systemctl` queries, `systemd-path`, generated `{{LIBEXECDIR}}/systemd --dump-bus-properties`, Zsh cache/zstyle.
- **Integration role:** Core completion logic for systemd unit/service administration.
- **Risks:** High complexity; many parse paths sensitive to output format; runtime cost on large systems; template substitution must be correct for install-time paths.
- **Study notes:** Key file for understanding completion architecture and performance/caching strategy.

## `sources/base-system/systemd/shell-completion/zsh/_systemd`
- **Purpose:** Multi-command completer for smaller systemd utilities (`systemd-cat`, `systemd-cgtop`, etc.).
- **Important symbols/config:** `case "$service"` dispatch, per-tool `_arguments`.
- **Dependencies:** Standard helpers, command-specific semantics.
- **Integration role:** Consolidates several related binaries into one completion script.
- **Risks:** Coverage varies per tool; generic placeholders for some args.
- **Study notes:** Practical pattern for grouped binaries with distinct option sets.

## `sources/base-system/systemd/shell-completion/zsh/_systemd-analyze`
- **Purpose:** Completion for broad `systemd-analyze` subcommands and relevant arg types.
- **Important symbols/config:** Per-subcommand handlers (`verify`, `critical-chain`, `syscall-filter`, etc.), `_systemd-analyze_commands`.
- **Dependencies:** `systemd-analyze`, `systemctl`, `_sd_unit_files`, shared host/machine helpers.
- **Integration role:** Supports analysis/debug workflows with targeted arg suggestions.
- **Risks:** Dynamic command output parsing (grep/while) can be brittle; only first positional arg deeply handled for many commands.
- **Study notes:** Combines static command catalog with selected live-data completions.

## `sources/base-system/systemd/shell-completion/zsh/_systemd-delta`
- **Purpose:** Completion for `systemd-delta` override-type filtering.
- **Important symbols/config:** `_systemd-delta_types` enum and suffix choices.
- **Dependencies:** Minimal.
- **Integration role:** Simple filter/suffix completion for delta inspection.
- **Risks:** Static type/suffix sets may drift.
- **Study notes:** Compact and clear option enum completer.

## `sources/base-system/systemd/shell-completion/zsh/_systemd-hwdb`
- **Purpose:** State-machine completion for `systemd-hwdb` (`update`, `query`).
- **Important symbols/config:** `opt_common`, `hwdb_commands`, `_arguments ... ->state` dispatch.
- **Dependencies:** `_directories`, command-specific args.
- **Integration role:** Handles shared/global options plus per-subcommand argument shape.
- **Risks:** Small command set, low risk; relies on correct `state` transitions.
- **Study notes:** Good example of `_arguments` multi-pass parsing (`command` vs `option-or-argument`).

## `sources/base-system/systemd/shell-completion/zsh/_systemd-id128`
- **Purpose:** Completion for ID generation/show commands in `systemd-id128`.
- **Important symbols/config:** `opt_common`, `id128_commands`, `_systemd-id128_names` dynamic name list from `systemd-id128 show`.
- **Dependencies:** `systemd-id128` runtime, standard user/group/path completers where needed.
- **Integration role:** Provides mode/format options and subcommand-specific args.
- **Risks:** Dynamic `show` parsing assumes predictable output.
- **Study notes:** Similar command-state structure as `_systemd-hwdb`, with focused dynamic lookup.

## `sources/base-system/systemd/shell-completion/zsh/_systemd-inhibit`
- **Purpose:** Completion for inhibition options and wrapped command execution.
- **Important symbols/config:** `_systemd-inhibit_what` (`shutdown:sleep:...`), `_systemd-inhibit_commands` for post-option command/file completion.
- **Dependencies:** `_normal`, `_files`.
- **Integration role:** Bridges option parsing and delegated command completion.
- **Risks:** Position detection (`words[(b:2:i)[^-]*]`) is subtle and may mis-handle unusual option ordering.
- **Study notes:** Useful pattern for tools that forward to arbitrary commands.

## `sources/base-system/systemd/shell-completion/zsh/_systemd-nspawn`
- **Purpose:** Completion for container run options in `systemd-nspawn`.
- **Important symbols/config:** `_systemd-nspawn_caps`, extensive `_arguments` including many network/bind/security options.
- **Dependencies:** `_directories`, `_users`, `_net_interfaces`, filesystem.
- **Integration role:** High-option CLI coverage for container execution configuration.
- **Risks:** Mostly static enums/messages; limited semantic validation for complex option payloads.
- **Study notes:** Large option-only completer; few positional subcommand concerns.

## `sources/base-system/systemd/shell-completion/zsh/_systemd-path`
- **Purpose:** Completion for known `systemd-path` keys.
- **Important symbols/config:** `typeset -A sdpath=( ${$(systemd-path)/:/} )`, then `compadd -k sdpath`.
- **Dependencies:** `systemd-path` output.
- **Integration role:** Auto-discovers available path identifiers from runtime command.
- **Risks:** Assumes output is key:value tokenizable by `:` splitting.
- **Study notes:** Elegant dynamic-key completion from command output.

## `sources/base-system/systemd/shell-completion/zsh/_systemd-run`
- **Purpose:** Completion for transient unit execution via `systemd-run`.
- **Important symbols/config:** `__systemctl` wrapper honoring `--user/--system`, slice/property resolvers, property lists from `systemd-analyze transient-settings`.
- **Dependencies:** `systemctl`, `systemd-run --job-mode=help`, `systemd-analyze`, shared host/machine helpers.
- **Integration role:** Deep option completion for service/scope/timer/path/socket transient unit creation.
- **Risks:** Runtime calls on completion path can be expensive; property lists depend on local systemd version.
- **Study notes:** Strong integration between analyzer metadata and interactive command UX.

## `sources/base-system/systemd/shell-completion/zsh/_systemd-sysinstall`
- **Purpose:** Completion for `systemd-sysinstall` installation toggles and target devices.
- **Important symbols/config:** `_systemd-sysinstall_devices` from `systemd-repart --list-devices`, many boolean options.
- **Dependencies:** `systemd-repart`, filesystem/path completers.
- **Integration role:** Assists interactive install command composition.
- **Risks:** Device list requires tool availability/permissions; many args are free-form strings with limited validation.
- **Study notes:** Direct mapping from installer flags to completion candidates.

## `sources/base-system/systemd/shell-completion/zsh/_systemd-tmpfiles`
- **Purpose:** Completion for tmpfiles create/clean/remove/purge operations.
- **Important symbols/config:** Option exclusivity groups (`--cat-config/--tldr/--dry-run`), repeatable `--prefix/--exclude-prefix`.
- **Dependencies:** Directory/file completers.
- **Integration role:** Covers operational and targeting flags for tmpfiles management.
- **Risks:** Several free-text policy/image args are minimally constrained.
- **Study notes:** Good use of `_arguments` for mutual exclusion constraints.

## `sources/base-system/systemd/shell-completion/zsh/_timedatectl`
- **Purpose:** Completion for time/timezone/NTP control commands.
- **Important symbols/config:** `_timedatectl_set-timezone` dynamic list, simple enums for `set-local-rtc`/`set-ntp`, command dispatcher.
- **Dependencies:** `timedatectl list-timezones`, shared host/machine completers.
- **Integration role:** Moderate-depth completion for common timedatectl operations.
- **Risks:** `set-time` is only message hint, no structured date-time validation.
- **Study notes:** Balanced dynamic/static approach.

## `sources/base-system/systemd/shell-completion/zsh/_udevadm`
- **Purpose:** Broad subcommand completion for `udevadm` (info/trigger/test/control/etc.).
- **Important symbols/config:** Many per-subcommand functions, `_udevadm_mounts`, `_udevadm_commands` dispatcher.
- **Dependencies:** `/sys`, `/dev`, `/proc/self/mounts`, command-specific options and enums.
- **Integration role:** Comprehensive completion across a complex admin CLI.
- **Risks:** High maintenance surface; multiple parsers and static enums can drift with upstream option changes.
- **Study notes:** Large but modular; per-subcommand split keeps complexity manageable.

## `sources/base-system/systemd/shell-completion/zsh/_userdbctl`
- **Purpose:** Completion for user/group database inspection commands.
- **Important symbols/config:** Shared `opt_common`, `opt_user_group`, stateful command dispatch, special chain handling in `ssh-authorized-keys`.
- **Dependencies:** `_users`, `_groups`, filesystem completers.
- **Integration role:** Structured command-mode completion with filters (disposition, UID ranges, JSON output).
- **Risks:** Behavior depends on accurate state routing and command-specific option sets; no deep validation for some IDs/UUIDs.
- **Study notes:** Good example of reusable option groups plus command-specialized branches.

## `sources/base-system/systemd/shell-completion/zsh/_varlinkctl`
- **Purpose:** Completion for varlink service/interface/method workflows.
- **Important symbols/config:** `_regex_words`/`_regex_arguments` grammar, dynamic `_varlinkctl_interfaces` and `_varlinkctl_methods`.
- **Dependencies:** `varlinkctl list-interfaces/list-methods`, `_call_program`, filesystem for socket/IDL files.
- **Integration role:** More grammar-like positional completion than typical `_arguments`.
- **Risks:** Regex-state setup is harder to maintain; dynamic interface/method lookups depend on reachable varlink service.
- **Study notes:** Useful advanced pattern for command grammars not easily expressed with plain `_arguments`.

## `sources/base-system/systemd/shell-completion/zsh/meson.build`
- **Purpose:** Build/install wiring for all Zsh completion scripts.
- **Important symbols/config:** `zshcompletiondir` option handling, `custom_target` for templating `_systemctl.in` -> `_systemctl`, conditional `install_data` by feature flags (`ENABLE_*`).
- **Dependencies:** Meson, `jinja2_cmdline`, `conf` feature toggles, install layout.
- **Integration role:** Single manifest controlling which completion files ship for enabled systemd components.
- **Risks:** Feature-flag mismatches can silently omit completers; templating path/tool issues can break `_systemctl` generation.
- **Study notes:** This file defines deployment truth; review here first when a completer is “missing after build”.

