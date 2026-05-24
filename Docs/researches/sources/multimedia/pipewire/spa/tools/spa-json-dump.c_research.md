# Research: sources/multimedia/pipewire/spa/tools/spa-json-dump.c

Source group: `group-025607-b6688e857a1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/spa/tools/meson.build`
**Purpose**
Builds and installs SPA tooling binaries used for plugin/node inspection, device monitoring, and JSON normalization/debugging.

**Important symbols/configuration**
- `executable('spa-inspect', ...)`, `executable('spa-monitor', ...)`, `executable('spa-json-dump', ...)`: runtime tools installed to system.
- `spa_json_dump_exe = executable('spa-json-dump-native', ..., native : true)`: host-native variant for build-time execution.
- `meson.override_find_program('spa-json-dump', spa_json_dump_exe)`: forces Meson program lookups to use native tool during build steps.

**Dependencies**
- `spa_dep` for SPA APIs.
- `dl_lib` additionally for tools that `dlopen()` plugins (`spa-inspect`, `spa-monitor`).
- `spa_inc_dep` for native build of `spa-json-dump` (header/include-level dependency set).

**Integration role**
Bridges runtime tooling and build tooling: installed binaries serve developers/users, while native override ensures cross-build correctness when JSON dumping is required during build.

**Risks**
- Misconfigured `override_find_program` can make build steps use wrong-arch binary.
- Divergence risk if `spa-json-dump` and `spa-json-dump-native` build flags drift.

**Study notes**
- Verify where Meson invokes `find_program('spa-json-dump')` to understand build-time pipeline impact.

---

### `sources/multimedia/pipewire/spa/tools/spa-inspect.c`
**Purpose**
CLI inspector for SPA plugin `.so` files: enumerates factories/interfaces, instantiates handles, and dumps node/port metadata and params.

**Important symbols/configuration**
- `struct data`: support registry (`Log`, `Loop`, `DataLoop`), target `spa_node`, and listener hook.
- `print_param()`: pretty-prints node param results (`spa_debug_format` for format pods, else `spa_debug_pod`).
- `inspect_node_params()` / `inspect_port_params()`: enumerate readable params via node callbacks.
- `inspect_factory()`: lists factory metadata + interfaces, creates instance, inspects `SPA_TYPE_INTERFACE_Node`.
- `SPA_DEBUG` env var sets log verbosity.

**Dependencies**
- Dynamic loading: `dlopen`, `dlsym` for `SPA_HANDLE_FACTORY_ENUM_FUNC_NAME`.
- SPA core: plugin/support/loop/node/param/pod/debug subsystems.
- Relies on synchronous/event callback behavior from SPA node APIs.

**Integration role**
Developer diagnostics tool for validating plugin factories and node parameter surfaces without full PipeWire daemon context.

**Risks**
- `inspect_node()` adds then immediately removes listener; if events are asynchronous, info may be missed.
- Error paths in dynamic loading return early without `dlclose`.
- Assumes plugin can initialize with minimal support set; unsupported factories may fail noisily.

**Study notes**
- Confirm whether `spa_node_enum_params()` delivers results synchronously in this usage.
- Track expected plugin contract for handle init support objects.

---

### `sources/multimedia/pipewire/spa/tools/spa-json-dump.c`
**Purpose**
Parses SPA/JSON input (file or stdin), validates syntax, and re-emits formatted/colored/raw output using SPA JSON builder.

**Important symbols/configuration**
- CLI flags:
  - `-N/--no-colors`, `-C/--color[=auto|never|always]`
  - `-R/--raw` (disable pretty)
  - `-i/--indent`
  - `-s/--spa` (simplified SPA JSON mode)
- `dump()`: recursive container walker producing normalized output.
- `process_json()`: parse/validate and report source location on syntax errors.
- `process_stdin()`: incremental stdin buffering via `realloc`.

**Dependencies**
- SPA JSON parser/builder APIs (`spa/utils/json*.h`), error/location debugging (`spa/debug/file.h`).
- POSIX I/O + memory mapping (`open`, `fstat`, `mmap`, `munmap`).

**Integration role**
Formatting/validation utility for SPA JSON artifacts; also used as a build-time helper (paired with native executable in Meson).

**Risks**
- Deeply nested JSON can recurse deeply in `dump()`.
- `-i` uses `atoi` without bounds validation (negative/huge values possible until later logic).
- Stdin buffering is unbounded (large input memory pressure).

**Study notes**
- Compare parser behavior between standard JSON and `--spa` simplified mode.
- Check builder flag interactions (`PRETTY`, `COLOR`, `SIMPLE`) for exact output guarantees.

---

### `sources/multimedia/pipewire/spa/tools/spa-monitor.c`
**Purpose**
Loads SPA plugin factories, finds `Device` interfaces, subscribes to device/object info, and polls loop sources to print add/change/remove events.

**Important symbols/configuration**
- `struct data`: custom loop support, fixed arrays for `sources[16]` and `fds[16]`.
- `do_add_source()`: loop method callback collects SPA sources and marks fd table dirty.
- `handle_device()`: rebuilds pollfd set, `poll()` loop dispatches each source callback.
- Device callbacks:
  - `on_device_info()` and `on_device_object_info()` dump dictionaries and lifecycle events.

**Dependencies**
- Dynamic plugin loading (`dlopen`, `dlsym`).
- SPA monitor/device APIs and loop abstractions.
- POSIX `poll`.

**Integration role**
Low-level runtime monitor for SPA device providers; useful for testing plugin-driven hardware/object discovery behavior.

**Risks**
- Fixed-size `sources`/`fds` arrays can overflow if more than 16 sources are added.
- Source dispatch ignores `pollfd.revents`; it calls all source funcs every wakeup.
- Handle lifecycle leaks: per-factory instance handles are not cleared/freed after `handle_device()`.

**Study notes**
- Validate expected `spa_source` semantics (whether dispatch should filter by readiness mask).
- Assess whether monitor is intended as minimal sample vs production-grade tool, given resource management gaps.

