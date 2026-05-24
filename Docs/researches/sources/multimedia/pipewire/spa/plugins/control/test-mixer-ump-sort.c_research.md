# Research: sources/multimedia/pipewire/spa/plugins/control/test-mixer-ump-sort.c

Source group: `group-025592-98ac3a3855f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/pipewire/spa/plugins/control/meson.build`
- **Purpose**: Builds and installs SPA control plugin shared library (`spa-control`) and registers a focused installed test (`test-mixer-ump-sort`).
- **Important symbols/config**:
  - `control_sources = ['mixer.c', 'plugin.c']`
  - `shared_library('spa-control', ..., install_dir : spa_plugindir / 'control')`
  - Test env sets `SPA_PLUGIN_DIR` from `spa_dep.get_variable('plugindir')`.
  - Installed test metadata generated via `configure_file(..., installed_tests_template, ...)` when `installed_tests_enabled`.
- **Dependencies**:
  - Build deps: `spa_dep`, `mathlib`.
  - Test deps: `spa_dep`, include dirs `configinc`, `../test`.
- **Integration role**: Wires this plugin into PipeWire/SPA plugin discovery and test infrastructure, including optional installed-tests packaging.
- **Risks**:
  - Runtime path/env mismatch (`install_rpath` vs `SPA_PLUGIN_DIR`) can cause plugin load/test failures.
  - Test coverage is narrow (sorting logic only), not full node/process lifecycle.
- **Study notes**:
  - This file is the entry for understanding how control plugin artifacts are named/located.
  - Installed test flow indicates this project supports distro/CI “installed tests”, not just build-tree tests.

### FILE: `sources/multimedia/pipewire/spa/plugins/control/mixer.c`
- **Purpose**: Implements `SPA_NAME_CONTROL_MIXER` node that accepts many dynamic input control streams, merges/sorts MIDI/UMP events, and emits one output control sequence.
- **Important symbols/config**:
  - Limits: `MAX_BUFFERS=64`, `MAX_PORTS=512`.
  - Core types: `struct impl`, `struct port`, `struct buffer`.
  - Node methods table `impl_node` implements SPA node API (ports, params, buffers, process, commands).
  - Format handling:
    - Accepts only `SPA_MEDIA_TYPE_application` + `SPA_MEDIA_SUBTYPE_control`.
    - Optional `SPA_FORMAT_CONTROL_types` per-port.
  - Startup options in `impl_init`:
    - `clock.quantum-limit` controls buffer size lower bound.
    - `control.ump` toggles conversion policy:
      - true: force conversion to UMP.
      - false: allow both MIDI1 + UMP passthrough (`control_types = 0`).
  - Event ordering logic:
    - `event_compare()` priority table for channel voice status ordering.
    - `event_sort()` orders by timestamp offset, then same-channel priority for MIDI/UMP.
  - Conversion logic:
    - `control_needs_conversion()`
    - `spa_ump_from_midi()` / `spa_ump_to_midi()` in process loop.
- **Dependencies**:
  - SPA core interfaces: node, loop, log, plugin, pod parser/builder/filter, IO buffers.
  - Control utilities: `spa/control/control.h`, `spa/control/ump-utils.h`.
  - Requires `SPA_TYPE_INTERFACE_DataLoop` support at init.
- **Integration role**:
  - Exported via handle factory (in `plugin.c`) as a runtime-loadable SPA node.
  - Acts as a control-plane mixer/normalizer between multiple producers and one consumer.
  - Supports dynamic input ports (`SPA_NODE_FLAG_IN_DYNAMIC_PORTS`) and one fixed output port.
- **Risks**:
  - `impl_node_process()` dereferences `this->position` without local null-check; caller must set `SPA_IO_Position` first.
  - Large merged sequences can overflow output POD capacity (`builder.state.offset > d->maxsize`), currently truncated to empty output.
  - Real-time safety depends on external contract (port/buffer changes guarded by loop locking patterns).
  - Conversion state (`state` local per event block) may affect multi-message interpretation if message boundaries are unusual.
- **Study notes**:
  - Read flow in this order: `impl_init` → port format/buffer setup → `impl_node_process`.
  - Key behavioral core is merge selection loop plus conversion branch.
  - Port activation is controlled by `port_set_io` path (`mix_list` membership), not merely by format presence.

### FILE: `sources/multimedia/pipewire/spa/plugins/control/plugin.c`
- **Purpose**: Minimal SPA plugin entrypoint exposing available handle factories.
- **Important symbols/config**:
  - `extern const struct spa_handle_factory spa_control_mixer_factory;`
  - `spa_handle_factory_enum(...)` returns that factory at index `0`.
  - `SPA_LOG_TOPIC_ENUM_DEFINE_REGISTERED;` enables log topic registration support.
- **Dependencies**:
  - SPA plugin/log headers and factory symbol from `mixer.c`.
- **Integration role**:
  - Connects shared object loading to factory discovery; without this, mixer implementation is not discoverable by SPA loader.
- **Risks**:
  - Single-factory switch is simple but must stay index-stable with any future added factories.
- **Study notes**:
  - This is boilerplate-style registration glue; behavior lives almost entirely in `mixer.c`.

### FILE: `sources/multimedia/pipewire/spa/plugins/control/test-mixer-ump-sort.c`
- **Purpose**: Unit-style regression tests for event ordering semantics, especially UMP/MIDI priority behavior.
- **Important symbols/config**:
  - Includes `"mixer.c"` directly to access `static inline` helpers (`event_sort`, `event_compare`).
  - Helper `create_mock_control()` builds synthetic `spa_pod_control` blobs in a byte buffer.
  - Test cases:
    - Offset ordering.
    - Same-offset different-channel neutrality.
    - Controller vs Note On priority.
    - Priority-table behavior in `event_compare`.
- **Dependencies**:
  - SPA control/pod defs headers.
  - Direct source inclusion dependency on `mixer.c` internals.
- **Integration role**:
  - Verifies deterministic ordering rules that affect merged control output correctness in runtime mixer process.
- **Risks**:
  - White-box coupling: changes to internal static helpers/signatures can break tests even if external behavior is fine.
  - Does not validate full `impl_node_process()` end-to-end (buffer IO, conversion, multi-port merge under realistic pods).
- **Study notes**:
  - Good for guarding comparator regressions quickly.
  - Complementary integration tests would be needed for full pipeline confidence (ports, conversion, overflow, async IO).

