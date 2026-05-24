# Research: sources/input/libinput/tools/libinput-record-verify-yaml.py

Source group: `group-022684-856414ba692e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/libinput/tools/libinput-record-verify-yaml.py`
- **Purpose:** `unittest` validator for `libinput-record` YAML files (schema + basic value sanity).
- **Important symbols/config:** `TestYaml`, `libinput_events(filter=...)`, many `test_*` methods encoding expected keys/types/ranges; CLI args: `recording`, `--verbose`.
- **Dependencies:** `yaml.safe_load`, `pkg_resources.parse_version`, runtime system files (`/sys/class/dmi/id/modalias`, `os.uname()`).
- **Integration role:** CI/diagnostic guardrail to verify recordings are structurally replayable and system metadata matches capture host.
- **Risks:** apparent schema drift/bugs in assertions (e.g., pinch `angle_delta/scale` expected as lists while recorder prints scalars; tablet checks use incorrect variables/types in a few places), so valid recordings can fail tests.
- **Study notes:** treat this as a strict contract snapshot, not a perfect spec; compare directly against `libinput-record.c` output when debugging failures.

### `sources/input/libinput/tools/libinput-record.c`
- **Purpose:** core recorder producing YAML logs from evdev, optional libinput events, optional hidraw reports.
- **Important symbols/config:** `record_context`, `record_device`, `hidraw`, `FILE_VERSION_NUMBER=1`; event printers (`print_*_event`), epoll source system (`add_source`, `dispatch_sources`), CLI options (`--all`, `--autorestart`, `--with-libinput`, `--with-hidraw`, `--grab`, `--show-keycodes`).
- **Dependencies:** `libevdev`, `libinput`, `libudev`, Linux input/hidraw/sysfs APIs, many internal util headers, quirks subsystem.
- **Integration role:** producer side of record/replay pipeline; writes file format consumed by `libinput-replay.py` and validated by `libinput-record-verify-yaml.py`.
- **Risks:** large format surface and multi-device buffering make schema regressions likely; ordering/timing across evdev/libinput/hidraw is best-effort; sensitive data leakage possible with keycodes/hidraw enabled.
- **Study notes:** start from `main()` → device init → `mainloop()` → `dispatch_sources()` → `handle_events()`; then map each `print_*` function to YAML fields.

### `sources/input/libinput/tools/libinput-record.man`
- **Purpose:** user-facing manual for recording tool behavior, options, and YAML format.
- **Important symbols/config:** documents `--all`, `--autorestart`, `--with-libinput`, `--with-hidraw`, multi-device semantics, top-level YAML keys.
- **Dependencies:** references `libinput-record(1)`, `libinput-replay(1)`, kernel/udev concepts.
- **Integration role:** operational contract for users and downstream parsers.
- **Risks:** some text reflects older behavior (`--multiple`, schema details) and may drift from current C/Python implementations.
- **Study notes:** use as intent-level guidance; verify exact field shapes against current code.

### `sources/input/libinput/tools/libinput-replay.man`
- **Purpose:** manual page for replaying recorded YAML into virtual devices.
- **Important symbols/config:** `--once`, `--replay-after=s`, root requirement, multi-device simultaneous replay.
- **Dependencies:** coupled to recordings from `libinput-record`.
- **Integration role:** documents consumer side of record/replay workflow.
- **Risks:** minimal spec; omits many implementation details/warnings present in Python code.
- **Study notes:** pair with `libinput-replay.py` for real edge-case behavior.

### `sources/input/libinput/tools/libinput-replay.py`
- **Purpose:** parse recording YAML, recreate uinput devices, replay evdev frames with timing alignment.
- **Important symbols/config:** `SUPPORTED_FILE_VERSION=1`, `fetch()`/`YamlException`, `create()`, `collect_events()`, `replay()`, `setup_quirks()`, multiprocessing `loop()`.
- **Dependencies:** Python modules `libevdev`, `yaml`, `pyudev`; uinput/root privileges; filesystem runtime dir.
- **Integration role:** canonical replay engine for files emitted by `libinput-record.c`.
- **Risks:** strict dependency/runtime requirements; some logic looks fragile (e.g., skipped-repeat filtering condition, quirks temp file always generated when devices exist, timing sensitivity).
- **Study notes:** trace flow: `main()` → `check_file()` → `setup_quirks()` → `loop()`; compare device reconstruction (`evdev.codes/absinfo/properties`) with recorder output.

### `sources/input/libinput/tools/libinput-test.c`
- **Purpose:** thin command dispatcher for `libinput test <feature>`.
- **Important symbols/config:** `usage()`, `tools_exec_command("libinput-test", ...)`, `HAVE_INSTALLED_TESTS` compile-time behavior.
- **Dependencies:** shared tool helper (`shared.h`/`shared.c`), getopt.
- **Integration role:** launcher for installed test subcommands.
- **Risks:** when tests are disabled at build time, command is intentionally non-functional except help messaging.
- **Study notes:** very small wrapper; behavior mostly delegated to `tools_exec_command`.

### `sources/input/libinput/tools/libinput-test.man`
- **Purpose:** docs for `libinput test` and feature subcommands (`suite`, `utils`).
- **Important symbols/config:** build-time substitution marker for disabled builds; notes output instability.
- **Dependencies:** references `libinput-test-suite(1)`.
- **Integration role:** discoverability for distro/test automation users.
- **Risks:** depends on installed-tests build option; docs can exist even when runtime command is effectively disabled.
- **Study notes:** treat as packaging-facing docs rather than stable end-user interface.

### `sources/input/libinput/tools/libinput-tool.c`
- **Purpose:** top-level `libinput` CLI multiplexer and global option handler.
- **Important symbols/config:** global opts `--help`, `--version`; `tools_exec_command("libinput", ...)`; usage command list.
- **Dependencies:** `libinput-version.h`, shared dispatcher.
- **Integration role:** entrypoint that forwards to concrete subtools (`debug-events`, `record`, `replay`, etc.).
- **Risks:** command list in usage can drift from installed binaries/build flags.
- **Study notes:** core logic is argument slicing + `execvp` delegation via shared helper.

### `sources/input/libinput/tools/libinput.man`
- **Purpose:** umbrella man page for `libinput` tool suite.
- **Important symbols/config:** command index and links to per-tool man pages.
- **Dependencies:** templated build substitutions (`@LIBINPUT_VERSION@`, `@HAVE_DEBUG_GUI@`).
- **Integration role:** top-level documentation map.
- **Risks:** generated substitutions and optional features can make installed docs differ across builds.
- **Study notes:** use as navigation aid, not behavior source-of-truth.

### `sources/input/libinput/tools/make-ptraccel-graphs.sh`
- **Purpose:** batch-generate gnuplot data + SVG graphs for pointer acceleration profiles.
- **Important symbols/config:** `tool=../build/ptraccel-debug`, speed/DPI sweep sets, four output families (`linear`, `low-dpi`, `touchpad`, `trackpoint`).
- **Dependencies:** built `ptraccel-debug` binary and `/usr/bin/gnuplot`.
- **Integration role:** developer analysis artifact generator for motion filter tuning.
- **Risks:** shell bug in tool existence check (`'$tool'` quoted literally, and condition sense appears inverted) can mask missing binary.
- **Study notes:** good reference for expected `ptraccel-debug` invocation patterns and graph ranges.

### `sources/input/libinput/tools/ptraccel-debug.c`
- **Purpose:** diagnostic generator for acceleration curves/motion response sequences.
- **Important symbols/config:** modes `accel|motion|delta|sequence`; filter selection (`linear`, `low-dpi`, `touchpad`, `x230`, `trackpoint`, `custom`); custom curve points/step.
- **Dependencies:** internal filter subsystem (`filter.h`) and libinput utility types.
- **Integration role:** offline tuning/inspection tool used by developers and graph script.
- **Risks:** accepts many numeric parameters with limited validation; output interpretation requires understanding units (dpi, mm/s, units/us).
- **Study notes:** read `main()` option parsing then mode printers (`print_accel_func`, `print_ptraccel_*`) to understand produced columns.

### `sources/input/libinput/tools/razer-quirks-lister.py`
- **Purpose:** regenerate Razer Blade keyboard quirks entries from `openrazer` metadata.
- **Important symbols/config:** clones `openrazer`, inspects `RazerBlade*` classes, writes `quirks/30-vendor-razer.quirks` section after `# AUTOGENERATED`.
- **Dependencies:** network/git availability, openrazer repo structure, local `quirks` directory.
- **Integration role:** maintenance utility to keep vendor quirks in sync with upstream device IDs.
- **Risks:** unpinned upstream HEAD and module layout assumptions can break reproducibility.
- **Study notes:** safe to run in repo root only; output is deterministic for a given openrazer snapshot.

### `sources/input/libinput/tools/shared.c`
- **Purpose:** shared runtime/helpers for many libinput tools: backend init, option parsing, config application, command exec, quirk listing.
- **Important symbols/config:** `tools_parse_option`, `tools_open_backend`, `tools_device_apply_config`, `tools_exec_command`, logging handler with colored serial output, `tools_list_device_quirks`.
- **Dependencies:** `libinput`, `libudev`, `libevdev`, quirks API, internal util libs/builddir helpers.
- **Integration role:** central glue layer reducing duplication across tool binaries.
- **Risks:** very broad responsibility; option semantics or defaults changed here affect multiple tools simultaneously.
- **Study notes:** for CLI behavior bugs, inspect here first before subtool-specific code.

### `sources/input/libinput/tools/shared.h`
- **Purpose:** declarations and shared option/constants contract for tool binaries.
- **Important symbols/config:** `EXIT_INVALID_USAGE`, `enum configuration_options`, `CONFIGURATION_OPTIONS` macro list, `tools_options` struct.
- **Dependencies:** `libinput.h`, `quirks.h`, getopt.
- **Integration role:** ABI-like internal interface between tool frontends and `shared.c`.
- **Risks:** macro-driven option list must stay synchronized with parsers/completions/tests.
- **Study notes:** use this header to map CLI flags to fields consumed in `tools_parse_option` and `tools_device_apply_config`.

### `sources/input/libinput/tools/test_tool_option_parsing.py`
- **Purpose:** pytest-based CLI contract tests across `libinput` and selected subtools.
- **Important symbols/config:** `LibinputTool` wrappers, return-code expectations (`0/1` success, `2` invalid usage), parametrized option matrices.
- **Dependencies:** `pytest` (optionally `xdist`), built tool path substitutions (`@TOOL_PATH@`, `@MESON_BUILD_ROOT@`), runtime environment (DISPLAY/WAYLAND for debug-gui).
- **Integration role:** regression net for argument parsing/usage handling and some command wiring.
- **Risks:** environment-sensitive timing/signals and build-substitution placeholders; potential drift if option names change.
- **Study notes:** good executable spec for expected CLI UX and error classes; cross-check against `shared.h` option inventory.

