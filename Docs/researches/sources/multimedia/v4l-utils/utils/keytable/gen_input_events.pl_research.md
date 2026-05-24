# Research: sources/multimedia/v4l-utils/utils/keytable/gen_input_events.pl

Source group: `group-026314-1df3eb75ff80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/v4l-utils/utils/keytable/50-rc_keymap.conf`
- **Purpose:** systemd drop-in for `systemd-udevd` to allow `ir-keytable` BPF decoder loading.
- **Important config:** `SystemCallFilter=bpf`.
- **Dependencies:** effective only when systemd + udev syscall filtering are active.
- **Integration role:** installed conditionally by Meson when BPF/systemd support is enabled.
- **Risks:** if missing, udev-triggered keymap/BPF loads can fail under restrictive syscall filters.
- **Study notes:** ties directly to `70-infrared.rules` execution path and `HAVE_BPF` builds.

### FILE: `sources/multimedia/v4l-utils/utils/keytable/70-infrared.rules`
- **Purpose:** auto-apply rc keymaps on input device creation.
- **Important config:** udev rule triggers on `ACTION=="add"`, `SUBSYSTEM=="input"`, `SUBSYSTEMS=="rc"`, runs `ir-keytable -a /etc/rc_maps.cfg -s <rc device>`.
- **Dependencies:** `ir-keytable` binary, `/etc/rc_maps.cfg`, udev env variable expansion.
- **Integration role:** operational glue from kernel device hotplug to user-space keymap loading.
- **Risks:** hardcoded config path; misconfigured `rc_maps.cfg` causes silent mismatch/no mapping.
- **Study notes:** this is why `--auto-load` and cfg parsing in `keytable.c` are critical.

### FILE: `sources/multimedia/v4l-utils/utils/keytable/bpf_load.c`
- **Purpose:** ELF/BPF loader for IR decoders; creates BPF maps, patches relocations, loads+attaches `BPF_PROG_TYPE_LIRC_MODE2`.
- **Important symbols/config:** `struct bpf_file`, `load_bpf_file()`, `load_maps()`, `parse_relo_and_apply()`, globals `max_length`/`trail_space` used for raw decoder patching.
- **Dependencies:** `libelf`, `libbpf`, kernel BPF + LIRC mode2 support, `bpf_param()` callback from `keytable.c`.
- **Integration role:** invoked by `attach_bpf()` in `keytable.c` to add custom protocol decoders.
- **Risks:** complex relocation/path handling; error cleanup is partial in some branches; range check `if (value < INT_MIN && value > UINT_MAX)` is logically impossible (likely bug).
- **Study notes:** key compatibility logic is in `load_elf_maps_section()` (struct-size forward/backward handling).

### FILE: `sources/multimedia/v4l-utils/utils/keytable/bpf_load.h`
- **Purpose:** public interface/types for BPF loader.
- **Important symbols/config:** `MAX_MAPS`, `struct bpf_load_map_def`, `struct bpf_map_data`, `load_bpf_file()`, `bpf_param()`.
- **Dependencies:** `protocol_param` and `raw_entry` from `keymap.h`.
- **Integration role:** contract between `keytable.c` (CLI/control) and `bpf_load.c` (loader internals).
- **Risks:** fixed map/prog limits may constrain future larger decoders.
- **Study notes:** comments document expected ELF layout and relocation semantics.

### FILE: `sources/multimedia/v4l-utils/utils/keytable/gen_input_events.pl`
- **Purpose:** generate C lookup tables (`events_type`, `key_events`, etc.) from Linux input header defines.
- **Important symbols/config:** regex extraction of `EV_*`, `MSC_*`, `KEY_*`, `BTN_*`, `REL_*`, `ABS_*`; emits `struct parse_event ...`.
- **Dependencies:** Perl; consumes preprocessed header text from stdin.
- **Integration role:** source-of-truth generator for `parse.h`.
- **Risks:** duplicate declaration `my @key;` appears twice; script does not deduplicate aliases robustly.
- **Study notes:** explains why `parse.h` is a large static generated table.

### FILE: `sources/multimedia/v4l-utils/utils/keytable/gen_keytables.pl`
- **Purpose:** generate TOML keymaps and `rc_maps.cfg` from Linux kernel RC keymap sources.
- **Important symbols/config:** `flush()`, `parse_file()`, `parse_rc_map_names()`, `@ir_files`; output dir `rc_keymaps`.
- **Dependencies:** Perl `File::Find`; Linux kernel source tree path passed as argument.
- **Integration role:** build-time/maintenance tooling that syncs bundled keymaps with kernel definitions.
- **Risks:** regex-based C parsing is brittle; assumes kernel source layout and naming conventions.
- **Study notes:** `legacy` mode covers older non-`drivers/media/rc/keymaps` files.

### FILE: `sources/multimedia/v4l-utils/utils/keytable/ir-encode.c`
- **Purpose:** encode scancodes into raw pulse/space edge buffers for many IR protocols.
- **Important symbols/config:** protocol-specific encoders (`nec_encode`, `rc5_encode`, `rc6_encode`, etc.), `protocols[]` metadata table, `protocol_scancode_valid()`.
- **Dependencies:** `linux/lirc.h`, enum `rc_proto`, `ir-encode.h`.
- **Integration role:** shared encode logic used by tools needing transmit/test generation semantics (not just keytable mapping).
- **Risks:** timing constants and bit-layout logic are protocol-sensitive; mistakes cause non-interoperable IR frames.
- **Study notes:** `str_like()` normalizes spaces/hyphens/underscores and case for protocol name matching.

### FILE: `sources/multimedia/v4l-utils/utils/keytable/ir-encode.h`
- **Purpose:** public API for protocol matching/validation/encoding helpers.
- **Important symbols/config:** `protocol_match`, `protocol_encode`, `protocol_name`, `protocol_scancode_valid`, `ARRAY_SIZE`.
- **Dependencies:** expects `enum rc_proto` from included kernel/LIRC headers at call sites.
- **Integration role:** interface consumed by `keytable.c` and related IR tooling.
- **Risks:** no explicit bounds checks in header-level contract; callers must pass valid `rc_proto`.
- **Study notes:** minimal, stable wrapper around `ir-encode.c`.

### FILE: `sources/multimedia/v4l-utils/utils/keytable/ir-keytable.1.in`
- **Purpose:** man page for `ir-keytable` CLI behavior.
- **Important symbols/config:** documents options (`-a/-c/-p/-e/-w/...`), BPF protocol handling, config/keymap semantics.
- **Dependencies:** substituted `@MAN_PACKAGE_VERSION@` during build.
- **Integration role:** user-facing contract for what `keytable.c` implements.
- **Risks:** doc/runtime drift (especially around newer protocols/BPF behavior) can mislead users.
- **Study notes:** explicitly states fallback: unknown `--protocol` token treated as BPF decoder path/name.

### FILE: `sources/multimedia/v4l-utils/utils/keytable/keymap.c`
- **Purpose:** parse keymap files (modern TOML and legacy plain-text) into linked structures.
- **Important symbols/config:** `parse_keymap()`, `parse_toml_protocol()`, `parse_toml_raw_part()`, `parse_rawir_string()`, `free_keymap()`, `keymap_param()`.
- **Dependencies:** local `toml.c` parser, `keymap.h`, libc parsing/tokenization.
- **Integration role:** front-door for `--write` and auto-load workflows in `keytable.c`; also feeds BPF raw/protocol parameters.
- **Risks:** heavy `strtok`/manual parsing; malformed input can hit many error branches; subtle ordering from linked-list prepends.
- **Study notes:** raw-protocol validation is strict: cannot mix raw/scancodes and requires odd pulse/space pattern semantics.

### FILE: `sources/multimedia/v4l-utils/utils/keytable/keymap.h`
- **Purpose:** shared data model for keymaps, scancode entries, raw entries, protocol parameters.
- **Important symbols/config:** `struct keymap`, `struct protocol_param`, `struct scancode_entry`, `struct raw_entry`.
- **Dependencies:** stdint types; `error_t`/`bool` expected from includers.
- **Integration role:** common ABI across parser (`keymap.c`), loader (`bpf_load.c`), and controller (`keytable.c`).
- **Risks:** flexible/embedded raw array (`raw[1]`) requires careful allocation discipline.
- **Study notes:** linked-list organization drives merge/append behavior in caller logic.

### FILE: `sources/multimedia/v4l-utils/utils/keytable/keytable.c`
- **Purpose:** main `ir-keytable` program: device discovery, protocol selection, keymap load/write/read/test, BPF attach/detach.
- **Important symbols/config:** CLI parser (`argp` + `parse_opt()`), sysfs protocol handling (`v1_*`, `v2_*`, `set_proto()`), key I/O (`add_keys`, `display_table`), BPF path (`attach_bpf`, `show_bpf`, `clear_bpf`).
- **Dependencies:** Linux input/lirc ioctls, sysfs layout under `/sys/class/rc`, optional `libbpf` (`HAVE_BPF`), generated `parse.h`, parser modules.
- **Integration role:** orchestrator tying config files, parsed keymaps, kernel interfaces, and optional BPF decoders.
- **Risks:** large global mutable state; many manual allocations; parsing with `strtok`/`errno` patterns can be fragile; behavior depends on sysfs version and kernel capabilities.
- **Study notes:** has fallback path to BPF for unsupported kernel protocol (`xbox-dvd`) and auto-load mode via `rc_maps.cfg`.

### FILE: `sources/multimedia/v4l-utils/utils/keytable/meson.build`
- **Purpose:** build/install wiring for keytable utility, keymaps, udev rules, docs, optional BPF/systemd pieces.
- **Important symbols/config:** `ir_bpf_enabled`, `-DHAVE_BPF`, `IR_KEYTABLE_*_DIR` macros, install paths for `rc_maps.cfg`, `rules.d`, `protocols`.
- **Dependencies:** `dep_argp`, `dep_intl`, optional `dep_libbpf`, `dep_libelf`, `dep_systemd`.
- **Integration role:** defines feature gates that change runtime capabilities in `keytable.c`.
- **Risks:** feature mismatch between build environment and target runtime (e.g., built without BPF unexpectedly).
- **Study notes:** conditional install of `50-rc_keymap.conf` is tightly coupled to BPF-enabled udev workflow.

### FILE: `sources/multimedia/v4l-utils/utils/keytable/parse.h`
- **Purpose:** static lookup tables from event/key names to numeric Linux input codes.
- **Important symbols/config:** `events_type`, `msc_events`, massive `key_events`, `rel_events`, `abs_events`.
- **Dependencies:** consumed directly by `keytable.c` for parsing and display.
- **Integration role:** translates human key names in keymaps/CLI and prints readable event names during `--test`.
- **Risks:** large generated table can become stale vs kernel `input-event-codes.h`; duplication/aliases may create ambiguity.
- **Study notes:** likely generated via `gen_input_events.pl`, not meant for manual edits.

### FILE: `sources/multimedia/v4l-utils/utils/keytable/rc_keymap.5.in`
- **Purpose:** spec/man page for TOML `rc_keymap` format and BPF protocol parameters.
- **Important symbols/config:** `[[protocols]]`, `protocol`, `variant`, `[protocols.scancodes]`, `raw` array, numeric BPF parameter fields.
- **Dependencies:** build-time version substitution; aligns with `keymap.c` parser and BPF decoder expectations.
- **Integration role:** authoritative file-format contract used by packagers/users.
- **Risks:** parser behavior and docs can diverge, especially for edge cases and parameter validation.
- **Study notes:** includes practical guidance for generic BPF decoders (`manchester`, `pulse_distance`, `pulse_length`).

### FILE: `sources/multimedia/v4l-utils/utils/keytable/rc_maps.cfg`
- **Purpose:** default driver/table-to-keymap mapping used by `--auto-load`.
- **Important symbols/config:** 3-column format (`driver table file`), many `* rc-... <file>.toml` mappings.
- **Dependencies:** installed to `/etc`; keymap files must exist in configured keymap dirs.
- **Integration role:** consumed by `parse_cfgfile()` + matching logic in `keytable.c`, triggered by udev rule.
- **Risks:** stale mappings or missing keymap files break automatic configuration silently except logs.
- **Study notes:** tail comments show legacy/generated candidates not actively mapped.

### FILE: `sources/multimedia/v4l-utils/utils/keytable/toml.c`
- **Purpose:** bundled TOML parser library (`tomlc99`) with parse tree + scalar conversion helpers.
- **Important symbols/config:** `toml_parse[_file]()`, `toml_free()`, `toml_*_in/at` accessors, converters (`toml_rtos`, `toml_rtoi`, `toml_rtod`, `toml_rtots`).
- **Dependencies:** libc, setjmp/longjmp error handling; MIT-licensed third-party code.
- **Integration role:** core parser backend used by `keymap.c` for TOML keymaps.
- **Risks:** complex hand-written parser; longjmp-based control flow can complicate maintenance; partial TOML support nuances may surprise users.
- **Study notes:** includes UTF-8/UCS helpers and strict number normalization (underscore/format validation).

### FILE: `sources/multimedia/v4l-utils/utils/keytable/toml.h`
- **Purpose:** public header for TOML parser API and timestamp struct definitions.
- **Important symbols/config:** opaque `toml_table_t`/`toml_array_t`, parse/access/convert function declarations, `toml_timestamp_t`.
- **Dependencies:** C/C++ compatibility via `extern "C"`.
- **Integration role:** compile-time API contract for `keymap.c` and any future TOML consumers in-tree.
- **Risks:** API is low-level and pointer-heavy; caller memory ownership (`free` after `toml_rtos`) must be respected.
- **Study notes:** clean separation of raw-value access and typed conversion functions enables strict validation in callers.

