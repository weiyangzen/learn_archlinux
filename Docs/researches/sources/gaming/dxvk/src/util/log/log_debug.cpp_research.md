# Research: sources/gaming/dxvk/src/util/log/log_debug.cpp

Source group: `group-017826-3ef4bcf21eb9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/dxvk/src/util/log/log.cpp`
- **Purpose**
  - Implements DXVK’s core logger behavior: level filtering, lazy initialization, thread-safe emission, optional file output, and platform-specific console routing.
- **Important symbols / configuration**
  - `Logger::emitMsg(LogLevel, const std::string&)`: main hot path.
  - `Logger::getMinLogLevel()`: parses `DXVK_LOG_LEVEL` (`trace|debug|info|warn|error|none`, default `info`).
  - `Logger::getFileName()`: resolves log path via `DXVK_LOG_PATH`; `"none"` disables file creation.
  - Prefix table: `"trace: "`, `"debug: "`, etc. mapped by enum index.
- **Dependencies**
  - `log.h` (class/enum declarations), `../util_env.h` (`env::getEnvVar`, `env::getExeBaseName`), `../thread.h` via header (`dxvk::mutex`).
  - STL: `<array>`, `<fstream>`, `<iostream>`, `<sstream>`, `<utility>`, etc.
  - Windows-only: `GetModuleHandleA`, `GetProcAddress`, Wine `__wine_dbg_output`.
- **Integration role**
  - Central sink used by static `Logger::{trace,debug,info,warn,err,log}` entry points.
  - Supports multi-line messages by splitting on `\n`; each emitted line is prefixed and flushed to file immediately.
  - On native non-Windows builds, also writes to `stderr`; on Windows, prefers Wine debug output when available and intentionally avoids generic stderr writes.
- **Risks / edge cases**
  - Per-line `flush()` can be expensive under heavy logging.
  - Log path separator handling only checks `'/'`; Windows backslash paths may behave unexpectedly if users set `DXVK_LOG_PATH` with `\`.
  - `s_prefixes.at(static_cast<uint32_t>(level))` assumes enum values stay contiguous and in-range.
  - Wine workaround splits long lines at 1018 bytes; safe for hang avoidance but may fragment readability.
- **Study notes**
  - Lazy init occurs on first emitted message, not construction.
  - `DXVK_LOG_PATH=none` fully suppresses file output.
  - On Windows + Wine, empty `DXVK_LOG_PATH` means no file log (console-only).

### `sources/gaming/dxvk/src/util/log/log.h`
- **Purpose**
  - Declares logging API, log levels, and `Logger` state layout for one DXVK DLL/component.
- **Important symbols / configuration**
  - `enum class LogLevel : uint32_t` with ordered severities (`Trace`..`None`).
  - Static facade methods: `trace/debug/info/warn/err/log`.
  - `static Logger s_instance`: singleton-style global logger backend.
  - `logLevel()` exposes effective minimum level.
  - Windows typedef: `PFN_wineLogOutput`.
- **Dependencies**
  - `../thread.h` for `dxvk::mutex`.
  - Standard headers for stream/file/string types.
- **Integration role**
  - Defines thread-safe singleton logger contract used across utility/debug tracing code.
  - Keeps policy fields (`m_minLevel`, `m_fileName`) immutable after construction.
- **Risks / edge cases**
  - Static singleton requires exactly one definition (`s_instance`) elsewhere; linker errors if missing/mismatched.
  - Public static API hides lifecycle assumptions; ordering with other static init code can matter in larger programs.
- **Study notes**
  - Header reveals intended per-DLL logger model and severity gating semantics (`>= m_minLevel` in implementation).

### `sources/gaming/dxvk/src/util/log/log_debug.cpp`
- **Purpose**
  - Implements helper to extract concise method name from compiler-provided pretty function signatures.
- **Important symbols / configuration**
  - `dxvk::debug::methodName(const std::string&)`.
  - Parsing strategy: find `'('`, then last `' '` before it, then substring.
- **Dependencies**
  - `log_debug.h`.
- **Integration role**
  - Used by tracing templates/macros to format readable call traces.
- **Risks / edge cases**
  - Signature-format-dependent heuristic; may break or produce odd output for unusual compiler signature strings/templates/operators.
- **Study notes**
  - Minimal utility, but key to cleaner `TRACE` output readability.

### `sources/gaming/dxvk/src/util/log/log_debug.h`
- **Purpose**
  - Provides lightweight debug tracing macros/templates that format function-call-like trace messages and send them to `Logger::trace`.
- **Important symbols / configuration**
  - `METHOD_NAME` macro: `__FUNCSIG__` (MSVC) vs `__PRETTY_FUNCTION__` (others).
  - `TRACE_ENABLED` and `TRACE(...)` macro gate.
  - `traceArgs(...)` variadic templates for comma-separated argument rendering.
  - `trace(funcName, args...)` builds `method(args...)` string and logs at trace level.
- **Dependencies**
  - `log.h` for `Logger`, `<sstream>` for formatting.
- **Integration role**
  - Call-site instrumentation layer for developer diagnostics; decouples call formatting from logger backend.
- **Risks / edge cases**
  - Always-on `TRACE_ENABLED` in this header may create runtime overhead/noise unless build system overrides it.
  - Argument streaming requires `operator<<` support; unsupported types cause compile errors.
  - Potential sensitive-data leakage if trace macros used in security-critical paths.
- **Study notes**
  - Even when `TRACE` expands, messages still obey runtime level filter (`DXVK_LOG_LEVEL`); trace calls may be dropped unless level is `trace`.

