# Research: sources/multimedia/sof/tools/logger/CMakeLists.txt

Source group: `group-026148-bb10a8c40641`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/tools/logger/CMakeLists.txt`
- **Purpose:** Builds `sof-logger`, prepares generated config, and wires include paths for SOF headers and tooling.
- **Key config/symbols:** `CHECK_INCLUDE_FILES(sys/inotify.h HAS_INOTIFY)` drives feature detection; `CONFIGURE_FILE(.../config.h.in .../config.h)` emits compile-time flag.
- **Dependencies:** `logger.c`, `convert.c`, `filter.c`, `misc.c`; shared CMake includes `misc.cmake` and `uuid-registry.cmake`; SOF include trees (`src/include`, `tools/rimage/src/include`, `xtos/include`).
- **Integration role:** Produces installable host utility (`install ... DESTINATION bin`) for decoding SOF traces/log dictionaries.
- **Risks:** Windows/MSYS include handling is environment-variable dependent; `xtos/include` TODO indicates layering leak (host logger depends on RTOS headers).
- **Study notes:** `HAS_INOTIFY` is the main platform capability toggle; warning policy is strict (`-Wall -Werror`).

## FILE: `sources/multimedia/sof/tools/logger/config.h.in`
- **Purpose:** Template for generated config header.
- **Key config/symbols:** `#cmakedefine01 HAS_INOTIFY` becomes `0` or `1`.
- **Dependencies:** Set by CMake platform check.
- **Integration role:** Gates runtime file-wait logic in `logger.c`.
- **Risks:** None by itself; correctness depends on CMake probe environment.
- **Study notes:** Single-flag bridge between build-system detection and C source conditional compilation.

## FILE: `sources/multimedia/sof/tools/logger/convert.c`
- **Purpose:** Core conversion engine: reads `.ldc` dictionary + runtime trace stream, resolves metadata/UUIDs, formats and prints decoded log lines.
- **Key config/symbols:** `global_config`; `ldc_entry_header`, `ldc_entry`, `proc_ldc_entry`; `TRACE_MAX_*` limits; UUID formatting (`%pU*`) and entry-text indirection (`%pQ`); `convert()` orchestration.
- **Dependencies:** SOF ABI/types from `user/abi_dbg.h`, `user/trace.h`, `sof/lib/uuid.h`, `smex/ldc` structs via headers; `filter_update_firmware()` from `filter.c`; helpers in `misc.c`.
- **Integration role:** Called once from `main()`, validates dictionary/version compatibility, loads UUID dictionary, optionally updates firmware filters, then runs continuous decode loop (`logger_read` / serial mode).
- **Risks:**  
  - Format-string handling mutates dictionary text in-place (`process_params`) and relies on max 4 params.  
  - `fprintf(out_fd, proc_entry.text, ...)` uses dictionary-provided format strings (intended design but hostile/corrupt `.ldc` can still be dangerous).  
  - Raw-output color expression appears suspicious and may not reflect intended logic.  
  - Time conversion assumes fixed clock semantics unless user overrides (`global_config->clock`).
- **Study notes:** Good place to trace end-to-end flow: `convert()` → `logger_read()` → `fetch_entry()` → `read_entry_from_ldc_file()` + `print_entry_params()`.

## FILE: `sources/multimedia/sof/tools/logger/convert.h`
- **Purpose:** Public interface and shared runtime state for conversion/logger modules.
- **Key config/symbols:** `struct convert_config` (all runtime options, streams, mode flags, loaded headers); ANSI color macros; `extern struct convert_config * const global_config`.
- **Dependencies:** Pulls SOF IPC/info and LDC/UUID structures.
- **Integration role:** Central contract used by `logger.c`, `convert.c`, `filter.c`, `misc.c`.
- **Risks:** Global mutable process state simplifies wiring but complicates isolation/testing and thread-safety.
- **Study notes:** Review this first to understand option plumbing and which subsystems consume which fields.

## FILE: `sources/multimedia/sof/tools/logger/filter.c`
- **Purpose:** Parses `-F` filter expressions and writes trace filter commands to kernel debugfs.
- **Key config/symbols:** `log_level_dict`; `filter_element`; parser pipeline `filter_parse_entry()` / `filter_parse_component()` / `filter_parse_component_name()`; `filter_update_firmware()`.
- **Dependencies:** UUID dictionary from `global_config->uids_dict`; SOF list macros (`sof/list.h`); kernel path from `filter.h`.
- **Integration role:** Optional pre-logging step from `convert()` when `filter_config` exists.
- **Risks:**  
  - Parser is strict and fragile for malformed input; errors abort full update.  
  - Mutates input buffer in place (expects writable config string).  
  - Writes to fixed debugfs path requiring proper privileges and mounted debugfs.
- **Study notes:** Syntax supports wildcard component/instance selectors and short/long level names; output format is semicolon-separated filter tuples.

## FILE: `sources/multimedia/sof/tools/logger/filter.h`
- **Purpose:** Minimal filter module interface.
- **Key config/symbols:** `FILTER_KERNEL_PATH` (`/sys/kernel/debug/sof/filter`), `filter_update_firmware()`.
- **Dependencies:** Consumed by `convert.c`.
- **Integration role:** Encapsulates kernel filter endpoint constant.
- **Risks:** Hardcoded path couples tool to Linux debugfs SOF driver layout.
- **Study notes:** Any portability change starts here and in `filter.c` open/write flow.

## FILE: `sources/multimedia/sof/tools/logger/logger.c`
- **Purpose:** CLI frontend and process bootstrap for `sof-logger`.
- **Key config/symbols:** `main()` option parser (`-i/-o/-l/-t/-u/-F/...`), `snapshot()`, `configure_uart()`, `append_filter_config()`, optional inotify-based `wait_open()`.
- **Dependencies:** Generated `config.h` for `HAS_INOTIFY`; `convert()` engine; POSIX IO/termios/inotify/poll; SOF debugfs endpoints.
- **Integration role:** Builds `convert_config`, opens all required streams/files, sets global config, invokes `convert()`, handles cleanup.
- **Risks:**  
  - `configure_uart()` ignores passed `baud` and always sets `115200`.  
  - Extensive reliance on debugfs file presence/permissions.  
  - Global config copy-assignment pattern requires care if future fields need deep ownership semantics.
- **Study notes:** Option defaults are important: `.ldc` required, default input `etrace`, and relative timestamps default differs for raw vs formatted mode.

## FILE: `sources/multimedia/sof/tools/logger/misc.c`
- **Purpose:** Shared utility helpers for allocation-backed formatting, error logging, and string trimming.
- **Key config/symbols:** `log_vasprintf()`, `log_asprintf()`, `log_err()`, `ltrim/rtrim/trim`.
- **Dependencies:** `global_config->out_fd` used for mirrored error output.
- **Integration role:** Used across parser/converter paths for consistent allocation and diagnostics.
- **Risks:** `log_err()` computes size via `vsnprintf` then uses `vsprintf`; usually safe with computed size, but no explicit handling for negative `vsnprintf` result.
- **Study notes:** Error reporting duplicates to stderr and output file (when distinct), which is useful for batch logging flows.

## FILE: `sources/multimedia/sof/tools/logger/misc.h`
- **Purpose:** Declarations for misc utilities plus GCC printf-format checking attributes.
- **Key config/symbols:** Function prototypes and conditional `__attribute__((format(printf,...)))`.
- **Dependencies:** Included broadly in logger modules.
- **Integration role:** Compile-time format-string validation improves safety for logging helpers.
- **Risks:** No include guard shown (relies on usage discipline or compiler tolerance).
- **Study notes:** Small header but important for static checking quality of `log_asprintf/log_err` calls.

