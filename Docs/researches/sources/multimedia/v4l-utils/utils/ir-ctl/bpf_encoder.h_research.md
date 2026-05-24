# Research: sources/multimedia/v4l-utils/utils/ir-ctl/bpf_encoder.h

Source group: `group-026312-525a5d76afb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/v4l-utils/utils/ir-ctl/bpf_encoder.c`
- **Purpose:** User-space IR encoders for keymaps that use BPF-side decoders (`pulse_distance`, `pulse_length`, `manchester`) when kernel scancode encoding is unavailable.
- **Important symbols/config:** `encode_pulse_distance`, `encode_pulse_length`, `encode_manchester`, `encode_bpf_protocol`; heavy use of `keymap_param()` defaults (`bits`, `reverse`, header/bit/trailer timings).
- **Dependencies:** `keymap.h` (`struct keymap`, `keymap_param`), `strcmp`.
- **Integration role:** Called from `convert_keycode()` in `ir-ctl.c` when `map->protocol` is not a built-in kernel encoder protocol.
- **Risks:** No internal buffer bounds checks (caller must size correctly); bit tests use `1 << i` with signed literal; Manchester helpers accumulate into `buf` without explicit initialization of the first element (fragile/possibly undefined if caller buffer is not zeroed).
- **Study notes:** Keep this aligned with BPF decoders in `utils/keytable/bpf_protocols/*.c` as comment states; parameter names/defaults are protocol contract.

### FILE: `sources/multimedia/v4l-utils/utils/ir-ctl/bpf_encoder.h`
- **Purpose:** Public declaration for BPF protocol encoding entrypoint.
- **Important symbols:** `bool encode_bpf_protocol(struct keymap *map, uint32_t scancode, int *buf, int *length);`
- **Dependencies:** `struct keymap` from `keymap.h`, integer types/bool from including unit.
- **Integration role:** Bridge between keymap conversion logic (`ir-ctl.c`) and encoder implementations (`bpf_encoder.c`).
- **Risks:** Header relies on includer to have required type headers in scope.
- **Study notes:** API returns `false` for unsupported protocol strings; caller must handle fallback/error.

### FILE: `sources/multimedia/v4l-utils/utils/ir-ctl/ir-ctl.1.in`
- **Purpose:** Man page template for `ir-ctl` CLI behavior and file formats.
- **Important symbols/config:** Documents options, defaults (`--gap` default `125000us`), receive/send formats, supported protocol names, wideband/narrowband behavior.
- **Dependencies:** Built into manpage via Meson (`@MAN_PACKAGE_VERSION@` substitution).
- **Integration role:** User-facing contract for CLI semantics implemented in `ir-ctl.c`.
- **Risks:** Can drift from code (protocol list appears narrower than encoder table in code; minor typos/format glitches exist).
- **Study notes:** Useful for expected raw file grammar (`pulse/space`, mode2 style, `scancode proto:code`) and global device-state caveat.

### FILE: `sources/multimedia/v4l-utils/utils/ir-ctl/ir-ctl.c`
- **Purpose:** Main executable: parse CLI, configure `/dev/lirc*`, send IR (raw/scancode/keycode), receive IR, print device features.
- **Important symbols/config:**  
  - `struct arguments`, `struct send`, `enum send_ty`  
  - Parsers: `read_file_raw`, `read_file_pulse_space`, `read_scancode`, `convert_keycode`  
  - Runtime: `open_lirc`, `lirc_options`, `lirc_send`, `lirc_receive`, `lirc_features`  
  - Constants: `LIRCBUF_SIZE=1024`, `IR_DEFAULT_TIMEOUT=125000`, `UNSET`.
- **Dependencies:** `linux/lirc.h` ioctls and mode constants; `argp`; `ir-encode.*`; `keymap.*`; `bpf_encoder.*`; optional NLS/gettext.
- **Integration role:** Central orchestrator joining keymap parsing + protocol encoding + kernel LIRC interface.
- **Risks:**  
  - Partial write check in `lirc_send` appears inverted (`if (size < ret)` likely intended `ret < size`).  
  - `add_to_send_list()` allocates gap node without NULL-check.  
  - Relies on global device state and feature flags; behavior varies by driver/kernel support.  
  - Fixed edge buffer size can truncate/deny large sends.
- **Study notes:** Execution flow is linear: parse args → open device/features → set options → process send list (including keymap conversion/BPF fallback) → receive/features mode.

### FILE: `sources/multimedia/v4l-utils/utils/ir-ctl/ir-encode.c`
- **Purpose:** Built-in userspace encoders for many IR protocols plus protocol metadata/normalization helpers.
- **Important symbols/config:** `protocols[]` table (`name`, `scancode_mask`, `max_edges`, `carrier`, encoder fn); `protocol_match`, `protocol_encode`, `protocol_scancode_valid`, `protocol_carrier`, `protocol_max_size`.
- **Dependencies:** `linux/lirc.h` (`enum rc_proto`), `ir-encode.h`.
- **Integration role:** Used by CLI scancode send path and scancode entries in raw files/keymaps.
- **Risks:**  
  - Bit operations frequently use `1 << n` with signed literal (edge-case UB at high bits).  
  - Caller must provide sufficient output buffer (`protocol_max_size`).  
  - Some listed protocols have no encoder (`encode == NULL`).
- **Study notes:** `protocol_scancode_valid()` may rewrite protocol/scancode and emits warnings (not purely validation).

### FILE: `sources/multimedia/v4l-utils/utils/ir-ctl/ir-encode.h`
- **Purpose:** Public API for protocol matching/encoding utilities.
- **Important symbols:** `ARRAY_SIZE`, `protocol_*` function declarations.
- **Dependencies:** `enum rc_proto` from `linux/lirc.h` must be visible to includers.
- **Integration role:** Shared contract between `ir-encode.c` and `ir-ctl.c`.
- **Risks:** Global `ARRAY_SIZE` macro may collide with other headers.
- **Study notes:** Use `protocol_encoder_available()` before `protocol_encode()`.

### FILE: `sources/multimedia/v4l-utils/utils/ir-ctl/keymap.c`
- **Purpose:** Parse keymaps (legacy plain-text and TOML), store protocol/scancode/raw mappings, provide cleanup and protocol-parameter lookup.
- **Important symbols/config:** `parse_keymap`, `parse_plain_keymap`, `parse_toml_keymap`, `parse_toml_protocol`, `parse_rawir_string`, `free_keymap`, `keymap_param`.
- **Dependencies:** `toml.h` parser API; `keymap.h`; optional NLS/gettext.
- **Integration role:** Supplies keycode→(raw/scancode/protocol params) data used by `convert_keycode()` and BPF encoding path.
- **Risks:**  
  - `parse_rawir_string()` checks `errno` after `strtoll` without resetting it per token (can misreport).  
  - Multiple protocol/keymap chaining order is non-obvious (insertion patterns differ between parsers).  
  - Scancode numeric range is loosely accepted here and normalized later.
- **Study notes:** TOML validation is strict on raw protocol rules: raw entries require `protocol="raw"` and are exclusive with `[scancodes]`.

### FILE: `sources/multimedia/v4l-utils/utils/ir-ctl/keymap.h`
- **Purpose:** Data model + function declarations for parsed keymaps.
- **Important symbols:** `struct keymap`, `protocol_param`, `scancode_entry`, `raw_entry`; `parse_keymap`, `free_keymap`, `keymap_param`.
- **Dependencies:** `<stdint.h>`, `error_t`/`bool` types via includers.
- **Integration role:** Shared schema across parser (`keymap.c`), encoder fallback (`bpf_encoder.c`), and CLI conversion (`ir-ctl.c`).
- **Risks:** Flexible array style (`raw[1]`) requires careful allocation arithmetic.
- **Study notes:** `raw_entry` stores pulse/space edges directly, enabling keycode send without protocol encoder.

### FILE: `sources/multimedia/v4l-utils/utils/ir-ctl/meson.build`
- **Purpose:** Build definition for `ir-ctl` executable and manpage install metadata.
- **Important symbols/config:** `ir_ctl_sources`, `ir_ctl_deps` (`dep_argp`, `dep_intl`), `executable('ir-ctl', ...)`, `man_pages += ...`.
- **Dependencies:** Meson project-level deps/include dirs (`v4l2_utils_incdir`).
- **Integration role:** Binds all local modules (`ir-ctl`, encoders, keymap, bundled TOML parser) into one tool.
- **Risks:** Build portability depends on availability of argp/gettext deps on target platform.
- **Study notes:** TOML parser is vendored source, not external library linkage.

### FILE: `sources/multimedia/v4l-utils/utils/ir-ctl/toml.c`
- **Purpose:** Embedded `tomlc99` parser implementation plus raw→typed conversion helpers used by keymap TOML loading.
- **Important symbols/config:** Parse entrypoints `toml_parse`, `toml_parse_file`; tokenizer/parser (`next_token`, `parse_keyval`, `parse_array`, `parse_select`); converters (`toml_rtos/rtoi/rtod/rtots`); table/array lookup APIs.
- **Dependencies:** Standard C libs; `toml.h`; uses `setjmp/longjmp` for parse error unwinding.
- **Integration role:** Underpins `keymap.c` TOML path.
- **Risks:**  
  - Complex manual parser and heavy dynamic allocation; fuzz/hostile input may stress stack/memory.  
  - Hard-coded table path depth limit (`10`).  
  - UTF conversion helpers support legacy 5/6-byte UTF-8 forms (non-modern Unicode practice).
- **Study notes:** Internals store raw TOML tokens first; typed interpretation happens through public `toml_rt*` functions.

### FILE: `sources/multimedia/v4l-utils/utils/ir-ctl/toml.h`
- **Purpose:** Public API for TOML parse tree access and type conversion.
- **Important symbols:** Opaque `toml_table_t`/`toml_array_t`, parse/free APIs, lookup APIs, `toml_rt*` converters, `toml_timestamp_t`.
- **Dependencies:** stdio/stdint headers.
- **Integration role:** Consumed by `keymap.c` to parse and read TOML keymaps.
- **Risks:** API exposes raw-string conversion model; callers must manage allocation lifetimes (`toml_free`, `free` for `toml_rtos` output).
- **Study notes:** Keep usage at API level; avoid relying on internal structs from `toml.c` for maintainability.

