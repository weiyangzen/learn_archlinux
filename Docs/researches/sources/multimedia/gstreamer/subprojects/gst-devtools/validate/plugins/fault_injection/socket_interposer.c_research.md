# Research: sources/multimedia/gstreamer/subprojects/gst-devtools/validate/plugins/fault_injection/socket_interposer.c

Source group: `group-023776-ec1daf037743`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/plugins/fault_injection/meson.build`

- **Purpose**: Builds and installs the fault-injection validate plugin shared library when dynamic loader support (`dl`) is available.
- **Important symbols/configuration**:
- `if dl.found()`: hard gate; plugin is not built on platforms/configs without `libdl`.
- `shared_library('gstvalidatefaultinjection', 'socket_interposer.c', ...)`: single-source shared object.
- `link_with: [gstvalidate]` and `dependencies: [gst_dep, dl]`: couples this module to GstValidate and `dlsym` runtime lookup.
- `install_dir : validate_plugins_install_dir`: installs into validate plugin path (not generic GStreamer plugin dir in this snippet).
- `c_args: ['-DHAVE_CONFIG_H']`: enables optional `config.h` include paths/feature guards in source.
- **Dependencies**: Meson build variables from outer scope (`inc_dirs`, `gstvalidate`, `gst_dep`, `validate_plugins_install_dir`, `dl`).
- **Integration role**: Entry point for producing the loadable binary that contains both GstValidate action registration and socket interposition hooks.
- **Risks**:
- If `dl` is absent, fault injection silently disappears from build outputs.
- Naming/installation expectations must match runtime preload/use conventions in `socket_interposer.c`.
- **Study notes**:
- Verify where `dl` is declared and which platforms set it.
- Confirm final installed soname/filename and how test runners set `LD_PRELOAD`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/plugins/fault_injection/socket_interposer.c`

- **Purpose**: Implements a GstValidate plugin action (`corrupt-socket-recv`) plus Linux `LD_PRELOAD`-style interposers for `connect`, `send`, and `recv` to inject socket errors during validation scenarios.
- **Important symbols/configuration**:
- Platform guard: active only on `__gnu_linux__` and not Android; fallback init is no-op elsewhere.
- `MAX_CALLBACKS` fixed at 16; global `callbacks[]` table tracks callback, userdata (`GstValidateAction*`), target `sockaddr`, and matched fd.
- `socket_interposer_set_callback()` registers a one-shot-ish callback tied to loopback+port from action params.
- Interposed `connect/send/recv` resolve real libc calls via `dlsym(RTLD_NEXT, ...)`.
- `errno_map[]` and `errno_string_to_int()` restrict accepted injected errors to a small allowlist.
- `_execute_corrupt_socket_recv()` reads action params: `port` (required), `errno` (required string), `times` (optional default 1), stores `real_errno`, and installs callback.
- `GST_PLUGIN_DEFINE(...)` exports plugin `validatefaultinjection`.
- **Dependencies**:
- GStreamer/GstValidate APIs (`gst_structure_*`, `gst_validate_*`, dynamic action registration).
- POSIX sockets, pthread mutex, `libdl`, glib utilities/env.
- Runtime behavior depends on `LD_PRELOAD` containing `libfaultinjection-1.0.so` string.
- **Integration role**: Bridges scenario scripting to low-level network fault simulation so validate tests can force connection/IO failures on targeted localhost socket traffic.
- **Risks**:
- Possible semantic mismatch in `times`: callback decrements before error return; with default `1`, injected failure may not occur as description suggests.
- Callback is invoked from `connect` too; this can consume/deactivate action before `recv`.
- `send()` always calls real `send` before forcing failure return, so data may still be transmitted while caller sees error.
- `callbacks[i].fd != 0` check ignores fd `0` (valid but uncommon).
- `_fault_injector_loaded()` hardcodes preload substring `libfaultinjection-1.0.so`, which may drift from actual built filename.
- Global fixed-size callback table can overflow silently (no error path if all slots used).
- **Study notes**:
- Confirm intended failure timing by checking scenario tests that use `corrupt-socket-recv`.
- Validate runtime preload instructions against produced library name/install path.
- Check whether non-glibc/libc variants handle this interposition signature/path correctly.

