# Research: sources/base-system/systemd/shell-completion/bash/systemd-cryptenroll

Source group: `group-008572-c34a6a085ae8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/shell-completion/bash/bootctl`
- **Purpose:** Bash completion for `bootctl`, including verbs, global options, and argument-value suggestions.
- **Important symbols/config:** `__get_entry_ids` parses `bootctl --no-pager list` for `id:` entries; `OPTS` split into `STANDALONE` vs `ARG`; `VERBS` grouped by argument shape (`BOOTENTRY`, `BOOLEAN`, `FILE`).
- **Dependencies/integration:** Calls `bootctl`, `compgen`, `compopt`; installed as `complete -F _bootctl bootctl`.
- **Risks/study notes:** Completion quality depends on `bootctl` output stability and runtime availability; dynamic boot entry lookup is useful but may be slow on each TAB.

### FILE: `sources/base-system/systemd/shell-completion/bash/busctl`
- **Purpose:** Context-aware completion for D-Bus navigation/actions (`list`, `introspect`, `call`, `wait`, property get/set).
- **Important symbols/config:** Helper pipeline family (`__get_busnames`, `__get_objects`, `__get_interfaces`, `__get_members`, `__get_signature`) drives positional completion by verb and `n=$((COMP_CWORD-i))`.
- **Dependencies/integration:** Uses `busctl` introspection heavily and `machinectl` for `--machine`; mode switches between `--system` and `--user`.
- **Risks/study notes:** Highly dependent on live bus state and introspection output format; network/remote latency can make completion sluggish.

### FILE: `sources/base-system/systemd/shell-completion/bash/coredumpctl`
- **Purpose:** Completion for `coredumpctl` options, verbs (`list/info/dump/debug`), and journal field filters.
- **Important symbols/config:** Large `__journal_fields` array; supports `FIELD=` style completion and dynamic value lookup via `coredumpctl -F`.
- **Dependencies/integration:** Uses `compgen`, `compopt`, `mapfile`, and live `coredumpctl` queries.
- **Risks/study notes:** Field-value completion may be expensive on big journals; correctness depends on journal field naming conventions.

### FILE: `sources/base-system/systemd/shell-completion/bash/homectl`
- **Purpose:** Completion for `homectl` user-home management commands and extensive option set.
- **Important symbols/config:** `__get_homes` from `homectl list`; very large `OPTS[ARG]` covering identity, storage, LUKS, resource limits, session fields.
- **Dependencies/integration:** Pulls hosts/machines/locales/shells/groups/users via `machinectl`, `localectl`, `/etc/shells`, `compgen`.
- **Risks/study notes:** Broad surface area means drift risk when CLI flags evolve; check option-value enums (`--session-type`, booleans, filesystem types) against current man page.

### FILE: `sources/base-system/systemd/shell-completion/bash/hostnamectl`
- **Purpose:** Completion for hostname metadata commands and selectors.
- **Important symbols/config:** Verbs grouped as `status`, `icon-name`, name-like setters, and `chassis` with fixed allowed values.
- **Dependencies/integration:** Uses `machinectl` for `--machine`, `hostnamectl --json=help` for JSON modes.
- **Risks/study notes:** Small and stable; main fragility is hardcoded chassis list potentially diverging from upstream additions.

### FILE: `sources/base-system/systemd/shell-completion/bash/importctl`
- **Purpose:** Completion for image import/export and transfer management in `importctl`.
- **Important symbols/config:** Verb classes distinguish path expectations (`FILE`, `FILE2`, `DIR`); positional checks enforce first/second operand behavior.
- **Dependencies/integration:** Uses `_init_completion`, `machinectl`-derived endpoints via `__get_machines`, `compgen`.
- **Risks/study notes:** Operand-position logic is strict; new subcommands/options can silently miss completions unless added to verb buckets.

### FILE: `sources/base-system/systemd/shell-completion/bash/journalctl`
- **Purpose:** Rich completion for `journalctl` including fields, units, identifiers, paths, priorities, and namespaces.
- **Important symbols/config:** Handles grouped short options (`-aefu` -> `-u`), redirect operators, `FIELD=VALUE` flow, `/dev` special case, and escaped unit names.
- **Dependencies/integration:** Heavy runtime querying (`journalctl --fields`, `-F ...`, `--output=help`), `machinectl`, `compopt`.
- **Risks/study notes:** Complex quoting/escaping path is sensitive; escaped-vs-unescaped unit handling is a key maintenance hotspot.

### FILE: `sources/base-system/systemd/shell-completion/bash/kernel-install`
- **Purpose:** Completion for `kernel-install add/remove` workflows.
- **Important symbols/config:** Position-based completion (`COMP_CWORD`): subcommand, kernel version, then kernel image path; supports `--entry-type` for `remove`.
- **Dependencies/integration:** Reads `/lib/modules`, `/etc/machine-id`, and `/boot/$MACHINE_ID`.
- **Risks/study notes:** Assumes filesystem layout conventions; nonstandard boot/module layouts may reduce completion relevance.

### FILE: `sources/base-system/systemd/shell-completion/bash/localectl`
- **Purpose:** Completion for locale/keymap/x11 keymap operations.
- **Important symbols/config:** `__locale_fields` excludes `LC_ALL` intentionally; `set-locale` supports `FIELD=` and value completion from `localectl list-locales`.
- **Dependencies/integration:** Calls `localectl` subcommands dynamically; basic host/machine options exist but are minimally completed.
- **Risks/study notes:** Locale list queries may be expensive remotely; verify host completion behavior if cross-machine use is important.

### FILE: `sources/base-system/systemd/shell-completion/bash/loginctl`
- **Purpose:** Completion for login/session/user/seat management commands.
- **Important symbols/config:** Helpers for sessions/users/seats map verbs to identifier classes; special handling for `attach` (seat first, then file).
- **Dependencies/integration:** Runtime data via `loginctl list-*`; uses `_signals` for signal arguments and `machinectl` for `--machine`.
- **Risks/study notes:** Dependent on output column positions in `loginctl --no-legend`; format shifts could break parsing.

### FILE: `sources/base-system/systemd/shell-completion/bash/machinectl`
- **Purpose:** Completion for machine/image lifecycle and file-transfer operations.
- **Important symbols/config:** Verb buckets (`MACHINES`, `MACHINE_ONLY`, `MACHINES_AND_FILES`, etc.) plus argument-count scanning to decide next operand class.
- **Dependencies/integration:** `_init_completion`, `machinectl` list/list-images, `compgen`, `_signals`.
- **Risks/study notes:** Argument-count parser is nuanced and easy to regress; good candidate for targeted completion tests per verb.

### FILE: `sources/base-system/systemd/shell-completion/bash/meson.build`
- **Purpose:** Build/install orchestration for all bash completion scripts in this directory.
- **Important symbols/config:** Resolves `bashcompletiondir` via option or `bash-completion` pkg-config fallback; generates `systemctl` from `systemctl.in` using Jinja.
- **Dependencies/integration:** Conditional install gated by feature macros (`ENABLE_*`, `HAVE_*`) from `conf`.
- **Risks/study notes:** Feature-gated install means missing completions can be build-config-related, not script bugs; check `conf.get()` and install dir resolution first.

### FILE: `sources/base-system/systemd/shell-completion/bash/networkctl`
- **Purpose:** Completion for link/file operations in `networkctl`.
- **Important symbols/config:** `__get_links`, `__get_links_with_prefix` (`@ifname` form), `__get_files` over network config dirs.
- **Dependencies/integration:** Uses `_init_completion`, live `networkctl list`, filesystem globbing.
- **Risks/study notes:** `__get_files` relies on `ls` glob expansion; missing dirs/pattern changes affect completions.

### FILE: `sources/base-system/systemd/shell-completion/bash/oomctl`
- **Purpose:** Minimal completion for `oomctl` (`help`, `dump`) and global flags.
- **Important symbols/config:** Simple verb dispatch; no dynamic data sources.
- **Dependencies/integration:** Only bash completion primitives.
- **Risks/study notes:** Low complexity/low risk; ensure new verbs are added manually when CLI grows.

### FILE: `sources/base-system/systemd/shell-completion/bash/portablectl`
- **Purpose:** Completion for portable service image attach/detach/read-only flows.
- **Important symbols/config:** Verb groups distinguish image file operands vs image+boolean (`read-only`); supports `--profile`, `--copy`, `--extension`.
- **Dependencies/integration:** Uses `machinectl` for `--machine` and file completion for image arguments.
- **Risks/study notes:** Position checks (`n`) and option-skipping logic are subtle; verify behavior with mixed options between operands.

### FILE: `sources/base-system/systemd/shell-completion/bash/resolvectl`
- **Purpose:** Completion for DNS query and link-level DNS configuration commands.
- **Important symbols/config:** Verb groups (`DOMAIN`, `LINK`, `BOOLEAN`, `DNSSEC`, `DNSOVERTLS`, etc.) with two-stage completion (interface then mode value).
- **Dependencies/integration:** Reads interfaces from `/sys/class/net`; uses `resolvectl ... help` for type/class/protocol/json modes.
- **Risks/study notes:** Deep branch logic can be brittle; verify multi-argument verbs (`llmnr/mdns/default-route/dnssec/dnsovertls`) for ordering edge cases.

### FILE: `sources/base-system/systemd/shell-completion/bash/run0`
- **Purpose:** Completion for `run0` options and passthrough to target command completion after first non-option token.
- **Important symbols/config:** `opts_with_values` scanning to skip option arguments; `_command_offset` used to delegate completion to invoked command.
- **Dependencies/integration:** Uses `systemctl` slices and `machinectl`; supports user/group/dir and property key completion.
- **Risks/study notes:** Correctness depends on robust option scanning; unsupported new value-taking options can desynchronize passthrough behavior.

### FILE: `sources/base-system/systemd/shell-completion/bash/storagectl`
- **Purpose:** Basic completion for `storagectl` verbs and `--json` argument.
- **Important symbols/config:** Static verb set (`volumes/templates/providers/help`) and JSON mode lookup.
- **Dependencies/integration:** Calls `storagectl --json=help`.
- **Risks/study notes:** Very small surface; update verb list when CLI changes.

### FILE: `sources/base-system/systemd/shell-completion/bash/systemctl.in`
- **Purpose:** Primary, feature-rich completion logic for `systemctl`; Jinja-templated at build time.
- **Important symbols/config:** Extensive unit-state helpers (`__get_startable_units`, `__get_stoppable_units`, etc.), property filtering via `show`, verb taxonomy by semantic unit sets, and escaped unit-name handling (`cur` vs `cur_orig`).
- **Dependencies/integration:** Relies on `systemctl`, `machinectl`, generated `{{LIBEXECDIR}}/systemd --dump-bus-properties`; integrated via Meson `custom_target`.
- **Risks/study notes:** Most complex script here; key risk areas are escaping, performance (many subprocesses), and correctness of state-based filters across system/user/global modes.

### FILE: `sources/base-system/systemd/shell-completion/bash/systemd-analyze`
- **Purpose:** Completion for multi-tool `systemd-analyze` subcommands (security, verify, plot, syscall-filter, etc.).
- **Important symbols/config:** Large verb map and per-verb option subsets; helpers for machines, units, services, syscall sets, architectures, filesystems.
- **Dependencies/integration:** Calls `systemctl`, `systemd-analyze`, `machinectl`; mode inference from `--user`.
- **Risks/study notes:** Verb-specific logic is broad and manually curated; drift risk is high when new analyzer flags/subcommands land.

### FILE: `sources/base-system/systemd/shell-completion/bash/systemd-cat`
- **Purpose:** Completion for `systemd-cat` identifiers, priorities, namespace, and level-prefix toggles.
- **Important symbols/config:** Priority enum and namespace lookup via `journalctl --list-namespaces`.
- **Dependencies/integration:** `_init_completion`, `journalctl`.
- **Risks/study notes:** Minimal but runtime namespace lookup may fail in constrained environments.

### FILE: `sources/base-system/systemd/shell-completion/bash/systemd-cgls`
- **Purpose:** Completion for `systemd-cgls` machine/unit/cgroup-id style selectors.
- **Important symbols/config:** `__get_units_have_cgroup` filters active units with cgroup-relevant suffixes.
- **Dependencies/integration:** Uses `machinectl` and `systemctl` queries.
- **Risks/study notes:** Unit suffix whitelist may need updates if new cgroup-backed unit types are introduced.

### FILE: `sources/base-system/systemd/shell-completion/bash/systemd-cgtop`
- **Purpose:** Completion for `systemd-cgtop` options and optional cgroup path targets.
- **Important symbols/config:** Completes `--order`, `--recursive`, `--machine`; appends `/sys/fs/cgroup` directories to replies.
- **Dependencies/integration:** Uses `machinectl`, filesystem access under `/sys/fs/cgroup`.
- **Risks/study notes:** Assumes cgroup filesystem path exists and is readable; behavior differs across cgroup setups.

### FILE: `sources/base-system/systemd/shell-completion/bash/systemd-confext`
- **Purpose:** Completion for `systemd-confext` merge lifecycle commands.
- **Important symbols/config:** Static verb set (`status/merge/unmerge/refresh/list`) and arg enums (`--json`, `--noexec`, `--mutable`).
- **Dependencies/integration:** Uses `_init_completion`, dynamic `--mutable=help`.
- **Risks/study notes:** Small script; keep enum values in sync with command help output.

### FILE: `sources/base-system/systemd/shell-completion/bash/systemd-creds`
- **Purpose:** Completion for credential listing/cat/encrypt/decrypt workflows.
- **Important symbols/config:** TPM2 device discovery (`--tpm2-device=list`), mode-sensitive credential listing (`--user/--system`), per-verb allowed options (`OPTS_FOR_VERB`).
- **Dependencies/integration:** Calls `systemd-creds` repeatedly for help/discovery.
- **Risks/study notes:** Security-sensitive domain; ensure completion never exposes secrets (it lists names/devices/options only here).

### FILE: `sources/base-system/systemd/shell-completion/bash/systemd-cryptenroll`
- **Purpose:** Completion for enrolling TPM2/FIDO2/PKCS#11 credentials to encrypted volumes.
- **Important symbols/config:** Device discovery via `/dev/hidraw*` and `/dev/tpmrm*`; many boolean/enumerated argument completions (`--wipe-slot`, `--fido2-*`, `--tpm2-*`).
- **Dependencies/integration:** Filesystem `/dev`, `systemd-cryptenroll --list-devices`.
- **Risks/study notes:** Hardware-dependent completions can vary widely; missing device nodes means sparse/empty suggestions by design.

### FILE: `sources/base-system/systemd/shell-completion/bash/systemd-delta`
- **Purpose:** Completion for `systemd-delta` options and type filters.
- **Important symbols/config:** Supports `--diff` boolean and `--type` enum.
- **Dependencies/integration:** `_init_completion` and static option maps.
- **Risks/study notes:** Tiny script; option-only completion, no dynamic entities.

### FILE: `sources/base-system/systemd/shell-completion/bash/systemd-detect-virt`
- **Purpose:** Minimal completion for virtualization/container detection flags.
- **Important symbols/config:** Single static option set, no verb parsing.
- **Dependencies/integration:** `_init_completion` only.
- **Risks/study notes:** Straightforward; update if new detection modes/flags are added.

### FILE: `sources/base-system/systemd/shell-completion/bash/systemd-dissect`
- **Purpose:** Completion for image attach/mount/list/copy/validate workflows.
- **Important symbols/config:** Two-level previous-token logic (`prev_1`, `prev_2`) to complete follow-up path operands; handles boolean/enum options like `--discard`, `--json`, `--fsck`.
- **Dependencies/integration:** `_init_completion`, file/dir/command completion.
- **Risks/study notes:** Multi-token option semantics are complex; regression-prone around mount/copy operand positions.

### FILE: `sources/base-system/systemd/shell-completion/bash/systemd-hwdb`
- **Purpose:** Completion for `systemd-hwdb update/query` and root override.
- **Important symbols/config:** Simple verb split (`update` standalone, `query` arg-taking) with `--root` dir completion.
- **Dependencies/integration:** `_init_completion`, `compgen`.
- **Risks/study notes:** Very small; mostly resilient.

### FILE: `sources/base-system/systemd/shell-completion/bash/systemd-id128`
- **Purpose:** Completion for ID generation/display commands and JSON/app-specific options.
- **Important symbols/config:** Verbs include `show`, `new`, `machine-id`, etc.; `show` completion pulls available names from `systemd-id128 show --no-legend`.
- **Dependencies/integration:** Runtime command invocation for dynamic IDs.
- **Risks/study notes:** Script is small; dynamic `show` list may vary by build/runtime capabilities.

### FILE: `sources/base-system/systemd/shell-completion/bash/systemd-nspawn`
- **Purpose:** Broad completion for `systemd-nspawn` container runtime options.
- **Important symbols/config:** Large option map with many typed completions (users, slices, capabilities, interfaces, settings, rlimits, files, enums).
- **Dependencies/integration:** `loginctl`, `systemctl`, `machinectl`, `/sys/class/net`, environment variables, `systemd-nspawn ...=help`.
- **Risks/study notes:** High-maintenance due option volume; capability lists are hardcoded and can drift.

### FILE: `sources/base-system/systemd/shell-completion/bash/systemd-path`
- **Purpose:** Completion for `systemd-path` variable names and `--suffix`.
- **Important symbols/config:** `__get_names` parses `systemd-path` key/value output.
- **Dependencies/integration:** `_init_completion`, live `systemd-path`.
- **Risks/study notes:** Parsing assumes `name:value` format; format changes would break key extraction.

### FILE: `sources/base-system/systemd/shell-completion/bash/systemd-resolve`
- **Purpose:** Legacy completion for `systemd-resolve` query/config flags.
- **Important symbols/config:** Interface/type/class/protocol/raw completions plus `--set-*` enums.
- **Dependencies/integration:** Reads interfaces from `/sys/class/net`; uses `systemd-resolve ... help`.
- **Risks/study notes:** Appears partially stale (e.g., `--set-dnsovertls` handled in case but not listed in `OPTS[ARG]`), indicating potential drift vs current CLI.

### FILE: `sources/base-system/systemd/shell-completion/bash/systemd-run`
- **Purpose:** Completion for transient unit execution with command passthrough.
- **Important symbols/config:** Option scanner skips value-taking flags then delegates to `_command_offset` after first non-option token; rich completion for properties/slices/modes/json/job-mode.
- **Dependencies/integration:** Uses `systemctl`, `systemd-analyze transient-settings`, `machinectl`, user/group completion.
- **Risks/study notes:** Scanner correctness is critical; new value options must be added to `opts_with_values` to avoid passthrough misparsing.

### FILE: `sources/base-system/systemd/shell-completion/bash/systemd-sysext`
- **Purpose:** Completion for `systemd-sysext` extension merge lifecycle.
- **Important symbols/config:** Mirrors `systemd-confext` structure; supports `--always-refresh`, `--mutable`, `--json`.
- **Dependencies/integration:** `_init_completion`, optional runtime `--mutable=help`.
- **Risks/study notes:** Keep boolean strings (`no/yes`) aligned with command parser expectations.

### FILE: `sources/base-system/systemd/shell-completion/bash/systemd-sysinstall`
- **Purpose:** Completion for installer toggles, paths, credentials, and target device selection.
- **Important symbols/config:** Most flags are tri/bi-state (`yes/no[/auto]`); terminal operand completion pulls devices from `systemd-repart --list-devices`.
- **Dependencies/integration:** `_init_completion`, `systemd-repart`, file/dir completion.
- **Risks/study notes:** Device enumeration depends on `systemd-repart` availability; output format changes could affect final `compgen -W`.

### FILE: `sources/base-system/systemd/shell-completion/bash/systemd-vmspawn`
- **Purpose:** Completion for VM spawning options (image, firmware, networking, security, credentials).
- **Important symbols/config:** Option classes by value type (`BOOL`, `TRISTATE`, `PATH`, enums like `--console`, `--image-format`, `--coco`).
- **Dependencies/integration:** `_init_completion`, file completion; mostly static enums.
- **Risks/study notes:** No verb layer, only option-driven; maintainability concern is keeping long option taxonomy in sync with fast-evolving VM features.

### FILE: `sources/base-system/systemd/shell-completion/bash/systemd-vpick`
- **Purpose:** Completion for version-picking utility options.
- **Important symbols/config:** Supports `--print` field enum and `--resolve yes/no`.
- **Dependencies/integration:** `_init_completion`; no dynamic data sources.
- **Risks/study notes:** Minimal script; functionality depends entirely on static option list completeness.

### FILE: `sources/base-system/systemd/shell-completion/bash/timedatectl`
- **Purpose:** Completion for time/date/NTP commands.
- **Important symbols/config:** Verb buckets for booleans, timezone setter, status/list commands, interface-related verbs (`ntp-servers`, `revert`).
- **Dependencies/integration:** Uses `machinectl` and `timedatectl list-timezones`, interface discovery via `/sys/class/net`.
- **Risks/study notes:** Final branch appears inconsistent (`TIMEZONES` checked twice; likely intended `IFNAME`), so `ntp-servers/revert` completion may be incorrect.

### FILE: `sources/base-system/systemd/shell-completion/bash/udevadm`
- **Purpose:** Large, verb-specific completion for `udevadm` subcommands (`info`, `trigger`, `test`, `verify`, `cat`, etc.).
- **Important symbols/config:** Rich helper set for sysfs/devnodes/device units/rules files; subcommand-specific option maps (`OPTS[...]`) and builtins list for `test-builtin`.
- **Dependencies/integration:** Heavy reliance on live system state (`/sys`, `/dev`, `systemctl`, `udevadm` help outputs).
- **Risks/study notes:** Very parsing-heavy and environment-dependent; best studied per subcommand path due diverse completion semantics.

### FILE: `sources/base-system/systemd/shell-completion/bash/userdbctl`
- **Purpose:** Completion for user/group database queries and related flags.
- **Important symbols/config:** Dynamic user/group fetchers from `userdbctl ... --no-legend`; verb classes map to user- or group-name completion.
- **Dependencies/integration:** Calls `userdbctl` for users/groups/output/json help.
- **Risks/study notes:** Depends on backend/userdb service responsiveness; empty results are possible in minimal environments.

### FILE: `sources/base-system/systemd/shell-completion/bash/varlinkctl`
- **Purpose:** Completion for Varlink registry/interface/method introspection and calls.
- **Important symbols/config:** Dynamic interface/method discovery from target address; positional behavior for `call` includes `'{}'` stub and `--exec --` command completion.
- **Dependencies/integration:** Uses `varlinkctl list-interfaces/list-methods`, file and command completion.
- **Risks/study notes:** Strongly stateful/runtime-dependent (address must be valid); positional `n` logic should be regression-tested for `call` with optional switches.

