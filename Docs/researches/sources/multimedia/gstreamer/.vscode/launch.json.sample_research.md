# Research: sources/multimedia/gstreamer/.vscode/launch.json.sample

Source group: `group-023690-08105c3643a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/.vscode/launch.json.sample`

**Purpose**
- Sample VS Code debugger launch configuration for building and running `gst-launch-1.0` from a Meson build tree.
- Provides cross-platform debug setup (Windows/macOS/Linux) with GStreamer runtime environment wiring.

**Important Symbols / Configuration**
- `"version": "0.2.0"`: VS Code launch schema version.
- `"type": "cppdbg"` with OS overrides:
  - `windows.type = "cppvsdbg"` (Visual Studio debugger backend).
  - `osx.MIMode = "lldb"`.
  - `linux.MIMode = "gdb"`.
- Program and working directory:
  - `"program"` points to built `subprojects/gstreamer/tools/gst-launch-1.0` (or `.exe` on Windows override).
  - `"cwd"` set to the same tools build directory.
- Build integration:
  - `"preLaunchTask": "Meson: Build all targets"` ensures binaries are rebuilt before debugging.
- Runtime env setup:
  - Linux/Windows use Meson-generated env file: `meson-vscode.env`.
  - macOS uses explicit `GST_PLUGIN_PATH` and `GST_PLUGIN_SCANNER` because of `lldb-mi` env-size limitations (noted inline).
  - Global extra env sets `GST_DEBUG=4`.
- Default test pipeline args:
  - `videotestsrc ! autovideosink`.
- Symbol settings:
  - `symbolOptions.searchPaths` includes build folder.
  - Microsoft symbol server enabled (primarily relevant on Windows).
  - Symbol cache path and module filter configured.

**Dependencies**
- VS Code C/C++ debug support (`cppdbg`/`cppvsdbg`).
- Meson VS Code integration and `${config:mesonbuild.buildFolder}` setting.
- Built GStreamer tree containing `gst-launch-1.0` and plugin scanner paths.
- Platform debuggers: `gdb` (Linux), `lldb` (macOS), Visual Studio debugger (Windows).

**Integration Role**
- Connects editor workflow to local GStreamer development: build -> launch test pipeline -> debug with symbols.
- Encodes required environment so uninstalled/in-tree plugins are discoverable during debug runs.

**Risks / Fragility**
- Path assumptions are strict; custom build layout or renamed build folder will break program/env paths.
- macOS manual env list can drift from Meson env file behavior used on Linux/Windows.
- Windows `cachePath` uses backslashes while other paths use POSIX-style separators; mixed style may be brittle in nonstandard setups.
- `GST_DEBUG=4` can produce noisy logs and affect debugging signal-to-noise.

**Study Notes**
- Compare `meson-vscode.env` contents to macOS manual env variables for parity.
- Verify whether current VS Code/LLDB tooling still requires the `lldb-mi` workaround.
- For targeted debugging, adjust `args` pipeline and consider lowering `GST_DEBUG` level.

