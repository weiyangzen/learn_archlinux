# Research: sources/multimedia/v4l-utils/utils/libcecutil/cec-htng-funcs.h

Source group: `group-026318-4bc6bbdfb078`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/v4l-utils/utils/libcecutil/cec-gen.pl`
- **Purpose:** Perl code generator that scans CEC UAPI headers and emits four generated headers: `cec-parse-src-gen.h`, `cec-parse-gen.h`, `cec-log-gen.h`, and `cec-msgs-gen.h`.
- **Important symbols/configuration:** `process_func` is the core parser/emitter; `maxprefix` normalizes enum-name prefixes; feature tracking via `%feature_usage`/`%feature_also`; special handling flags for CDC and HTNG message spaces; skips pointer-heavy signatures it cannot map to CLI args.
- **Dependencies:** Input headers (`cec.h`, `cec-funcs.h`, `cec-htng.h`, `cec-htng-funcs.h`) and Perl runtime; output consumed by C++ sources.
- **Integration role:** Central schema bridge between low-level inline message helpers and CLI/logging metadata, keeping parse options and log decoding synchronized with message definitions.
- **Risks:** Heuristic text parsing is brittle to signature/comment format changes; generated output correctness depends on naming conventions (`cec_msg_*`/`cec_ops_*`); silent omission of unsupported signatures can hide coverage gaps.
- **Study notes:** Read this first to understand where enum tables, argument descriptors, and opcode-to-name tables originate.

## FILE: `sources/multimedia/v4l-utils/utils/libcecutil/cec-htng-funcs.h`
- **Purpose:** Inline encoder/decoder helpers for HTNG vendor-specific CEC messages.
- **Important symbols/configuration:** `cec_msg_htng_init` builds common vendor-command-with-id envelope; paired `cec_msg_htng_*` and `cec_ops_htng_*` functions pack/unpack payloads; conditional field packing for tuner/input and extended tune commands.
- **Dependencies:** `cec-htng.h` constants and `struct cec_msg`/CEC constants from Linux headers.
- **Integration role:** Canonical implementation used by parser/logging paths and by generator introspection (`cec-gen.pl`) to derive CLI/log metadata.
- **Risks:** Minimal runtime length validation when decoding; correctness relies on caller-provided message shape; many fixed-size `memcpy` string/date/time payloads assume valid input length.
- **Study notes:** Focus on variable-length commands (`*_set_wakeup_src`, `*_global_direct_tune_ext_freq`) since they drive parser/log complexity.

## FILE: `sources/multimedia/v4l-utils/utils/libcecutil/cec-htng.h`
- **Purpose:** HTNG vendor ID plus opcode/operand constants for hospitality-profile CEC extensions.
- **Important symbols/configuration:** `VENDOR_ID_HTNG`, `CEC_MSG_HTNG_*` opcodes, and grouped operand enums (`CEC_OP_HTNG_*`) for tuner/input/system/modulation/rate fields.
- **Dependencies:** `<linux/cec.h>` types and base CEC constants.
- **Integration role:** Shared symbolic contract for HTNG encode/decode, parse enum generation, and name mapping.
- **Risks:** Pure macro header, so no validation; semantic drift can occur if constants diverge from external HTNG spec versions.
- **Study notes:** Operand comments (`(htng_...)`) are meaningful because `cec-gen.pl` mines these sections for enum-value mapping.

## FILE: `sources/multimedia/v4l-utils/utils/libcecutil/cec-info.cpp`
- **Purpose:** Human-readable conversion helpers and adapter/device introspection utilities.
- **Important symbols/configuration:** `cec_opcode2s`/`cec_cdc_opcode2s`/`cec_htng_opcode2s`; enum-to-string helpers (`cec_version2s`, `cec_vendor2s`, logical/device type formatters); status formatters; `cec_driver_info`; `cec_device_find`.
- **Dependencies:** Generated `cec-msgs-gen.h`; Linux CEC ioctls/structs; POSIX dir/file/ioctl APIs.
- **Integration role:** Used by tools needing textual diagnostics and adapter discovery.
- **Risks:** `cec_device_find` opens `/dev/cec*` with `O_RDWR` (permission-sensitive); vendor table is static and incomplete by design; output parsing consumers are format-fragile if printf layout changes.
- **Study notes:** Generated message tables are only for known opcodes; unknowns intentionally return `nullptr`.

## FILE: `sources/multimedia/v4l-utils/utils/libcecutil/cec-info.h`
- **Purpose:** Public interface for CEC info/status/name helpers plus a few utility macros/constants.
- **Important symbols/configuration:** `cec_phys_addr_exp` nibble-expansion macro; SFT constants; declarations for opcode/name/status/device-info APIs.
- **Dependencies:** `<linux/cec.h>` and C++ `std::string` usage via function signatures.
- **Integration role:** Shared header consumed by logging/parsing and likely external utils linking `libcecutil`.
- **Risks:** Macro-style address expansion is convenient but untyped; callers must ensure physical-address semantics.
- **Study notes:** This is the stable façade; implementation details live in `cec-info.cpp` and generated tables.

## FILE: `sources/multimedia/v4l-utils/utils/libcecutil/cec-log.cpp`
- **Purpose:** Message logging/pretty-printing engine for standard CEC, CDC, and HTNG vendor traffic.
- **Important symbols/configuration:** Base arg descriptors (`arg_u8/u16/u32/string`); `log_arg` overloads; decoders for complex operands (`log_digital`, `log_rec_src`, `log_tuner_dev_info`, `log_ui_command`); unknown-message fallbacks; includes generated `cec-log-gen.h` for per-opcode dispatch and arg metadata.
- **Dependencies:** `linux/cec-funcs.h`, `cec-htng-funcs.h`, `cec-info.h`, generated tables from `cec-gen.pl`.
- **Integration role:** Runtime consumer of generated parse/log schema; provides `cec_log_msg_args`, `cec_log_msg`, UI command name lookup.
- **Risks:** Depends heavily on generated code consistency; some decode paths index message bytes directly with limited explicit bounds checks; static helper assumptions can break on malformed frames.
- **Study notes:** Understand unknown/vendor handling (`VENDOR_COMMAND_WITH_ID` + `VENDOR_ID_HTNG`) to trace how HTNG logging is dispatched.

## FILE: `sources/multimedia/v4l-utils/utils/libcecutil/cec-log.h`
- **Purpose:** Data model and API declarations for CEC argument typing and message logging.
- **Important symbols/configuration:** `cec_arg_enum_values`, `cec_arg_type`, `cec_arg`, `cec_msg_args`, `CEC_MAX_ARGS`, and logging/query function prototypes.
- **Dependencies:** Uses `__u8` and `struct cec_msg` types from included CEC headers in translation units.
- **Integration role:** Contract between generated metadata (`cec-log-gen.h`) and logger/parser call sites.
- **Risks:** `CEC_MAX_ARGS` is a hard ceiling; oversized future signatures require coordinated generator/runtime updates.
- **Study notes:** `arg_names` has `CEC_MAX_ARGS+1` slots while `args` has `CEC_MAX_ARGS`, an intentional asymmetry worth remembering when inspecting generated initializers.

## FILE: `sources/multimedia/v4l-utils/utils/libcecutil/cec-parse.cpp`
- **Purpose:** CLI suboption parsing and conversion into structured CEC message operands.
- **Important symbols/configuration:** `args2*` conversion helpers (digital service id, UI command, short audio descriptors/formats); `cec_parse_subopt`; `parse_enum`; `cec_parse_phys_addr`; `parse_latency`; includes generated `cec-parse-src-gen.h` for per-message switch/usage.
- **Dependencies:** `linux/cec-funcs.h`, `v4l-getsubopt`, `cec-log.h` arg schemas, `cec-htng-funcs.h`, generated parser source header.
- **Integration role:** Front-end from textual CLI args to message-construction calls generated from `cec_msg_*` signatures.
- **Risks:** Several helpers return pointers to static storage (not thread-safe/reentrant); invalid enum strings silently map to `0`; latency/unit parsing is permissive and clamps values.
- **Study notes:** Generator rewrites certain expanded argument lists back into structured pointer args via `args2*` helpers.

## FILE: `sources/multimedia/v4l-utils/utils/libcecutil/cec-parse.h`
- **Purpose:** Parser-facing public declarations and generated-option include point.
- **Important symbols/configuration:** Includes generated `cec-parse-gen.h`; declares usage printer, message-arg parser, suboption parser, physical-address parser.
- **Dependencies:** Generated header artifact and CEC/log structs via included headers in users.
- **Integration role:** Public parser API consumed by CLI utilities that construct/send CEC messages.
- **Risks:** Build depends on generated header existence/order; stale generation can break enum/options sync.
- **Study notes:** This header is intentionally thin; most behavior is generated or in `cec-parse.cpp`.

## FILE: `sources/multimedia/v4l-utils/utils/libcecutil/meson.build`
- **Purpose:** Build wiring for `libcecutil` and code-generation step.
- **Important symbols/configuration:** `libcecutil_sources`; dependencies (`dep_libdl`, `dep_threads`); include dirs; `cec_gen_sources`; `configure_file(... command: [prog_perl, ...])` to run `cec-gen.pl`; static library declaration and exported dependency.
- **Dependencies:** Perl tool availability, input header paths, Meson/Ninja build graph.
- **Integration role:** Ensures generated headers are created before compiling sources that include them; packages library as static dependency for other utils.
- **Risks:** Generator invocation via `configure_file` can be sensitive to path/layout changes; missing Perl or mismatched input list breaks downstream compile with missing generated headers.
- **Study notes:** If parse/log tables look stale, inspect this target first to verify regeneration triggers and input list completeness.

