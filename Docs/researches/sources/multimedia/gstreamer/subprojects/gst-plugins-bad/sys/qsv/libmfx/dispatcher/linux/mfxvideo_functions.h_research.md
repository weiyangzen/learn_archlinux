# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/linux/mfxvideo_functions.h

Source group: `group-024593-2ac2c45b2f09`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/linux/device_ids.h`

- **Purpose**: Encodes Intel GPU PCI device-ID knowledge and Linux DRM probing logic so the dispatcher can classify hardware generation (`eMFXHWType`) and choose legacy MediaSDK vs oneVPL runtime paths.
- **Important symbols/config**
- `eMFXHWType`, `eMFXGTConfig`: platform/gen and GT-tier enums.
- `listLegalDevIDs[]`: large static mapping `device_id -> platform + GT`.
- `get_platform(device_id)`: linear lookup into `listLegalDevIDs`.
- `get_devices(std::vector<Device>&)`: scans `/sys/class/drm/renderD128..191/{device/vendor,device/device}`, keeps Intel vendor `0x8086`, assigns platform, sorts by platform.
- **Dependencies**: C++ STL (`<vector>`, `<fstream>`, `<algorithm>`, `<string>`), Linux sysfs DRM layout, MediaSDK status codes (`mfxStatus`, `MFX_ERR_*`) from higher-level includes.
- **Integration role**: Called by loader init to detect whether first detected Intel render node is in known legacy table; this directly influences runtime library preference order.
- **Risks**
- Fixed probe range and hardcoded sysfs paths may miss nonstandard setups.
- Sorting puts `MFX_HW_UNKNOWN` first; caller using first entry can prefer unknown even when another known Intel GPU exists.
- Table maintenance drift: new device IDs require manual updates.
- **Study notes**: Behavior is deterministic and header-local (`static`/`inline`), but hardware policy is data-driven here; updates should be reviewed together with runtime-selection logic.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/linux/libvpl.map`

- **Purpose**: GNU ld version script controlling exported ABI for dispatcher shared library.
- **Important symbols/config**
- `LIBVPL_2.0`: exports core init/session/core/encode/decode/vpp/loader/memory APIs.
- `LIBVPL_2.1`: adds decode+VPP and VPP-out APIs, explicitly inheriting `LIBVPL_2.0`.
- `local: *;`: hides everything else.
- **Dependencies**: Linker symbol versioning on ELF/Linux; must match implemented C exports in `mfxloader.cpp`.
- **Integration role**: Defines public ABI surface seen by apps and GStreamer QSV plugin linkage expectations.
- **Risks**
- Mismatch between map and implementation causes missing symbols or accidental ABI breaks.
- Version inheritance must stay correct when adding future APIs.
- **Study notes**: Treat this as ABI contract; any function addition/removal needs coordinated source + map + compatibility review.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/linux/mfxloader.cpp`

- **Purpose**: Main Linux dispatcher implementation for MediaSDK/oneVPL, including runtime library discovery, dynamic symbol binding, session lifecycle, and API passthrough shims.
- **Important symbols/config**
- Architecture-specific library names: `LIBMFXHW/SW`, `ONEVPLHW/SW`.
- Function enums/tables: `Function`, `Function2`, `g_mfxFuncTable`, `g_mfxFuncTable2` with minimum API versions.
- `MFX::LoaderCtx`: owns `dlopen` handle, resolved function tables, runtime session pointer, version/impl metadata.
- `LoaderCtx::Init`: chooses candidate libs using `get_devices`, loads symbols, validates versioned availability, initializes via `MFXInitialize` (2.x) or `MFXInitEx/MFXInit` (1.x).
- C exports: `MFXInit`, `MFXInitEx`, `MFXClose`, clone/join helpers, 2.x-specific memory/decode-vpp wrappers, and macro-generated passthroughs for 1.x APIs.
- **Dependencies**: `dlopen/dlsym/dlclose`, `linux/device_ids.h`, `linux/mfxvideo_functions.h`, VPL headers (`vpl/mfxvideo.h`), compile-time `MFX_MODULES_DIR`.
- **Integration role**: Serves as compatibility bridge so callers use stable dispatcher entrypoints while actual runtime (legacy MediaSDK or oneVPL) is chosen at runtime.
- **Risks**
- `MFXInitEx2` dereferences `deviceID` unconditionally (`*deviceID = 0`) without null check.
- `LoaderCtx::Close` clears `m_table` but not `m_table2`; usually harmless on destruction, but stale pointers remain if object intentionally survives (`MFX_ERR_UNDEFINED_BEHAVIOR` path).
- Library selection depends heavily on device-id heuristics and first sorted device.
- Symbol/version table drift can silently turn into `MFX_ERR_UNSUPPORTED`.
- **Study notes**: Core logic is “bind-then-forward”; understanding enum/table generation from `mfxvideo_functions.h` is key to tracing almost all exported calls.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/linux/mfxloader.h`

- **Purpose**: Small helper header for `mfxVersion` ordering operators used by loader version checks.
- **Important symbols/config**
- `operator<(const mfxVersion&, const mfxVersion&)`
- `operator<=(const mfxVersion&, const mfxVersion&)`
- **Dependencies**: `vpl/mfxdefs.h` for `mfxVersion`.
- **Integration role**: Enables concise comparisons in loader tables (`required_version <= requested_version`).
- **Risks**
- Defines global inline operators; if upstream VPL introduces conflicting operators, overload ambiguity could appear.
- Extra includes (`<list>`, `<sstream>`, `<string>`) appear unused here.
- **Study notes**: Simple but central to version-gating correctness across dynamic symbol loading.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/linux/mfxvideo_functions.h`

- **Purpose**: X-macro function catalog for 1.x dispatcher APIs, with per-function “introduced in version” metadata.
- **Important symbols/config**
- No include guard by design; included multiple times with different `FUNCTION(...)` macro expansions.
- `API_VERSION` blocks (1.0, 1.1, 1.19) annotate when each function became available.
- Declares core/encode/decode/vpp/session-priority/query platform function signatures.
- **Dependencies**: Requires includer to define `FUNCTION` macro and have VPL types in scope; intentionally header-only metadata list.
- **Integration role**: Single source of truth driving enum generation, function tables, and passthrough wrappers in `mfxloader.cpp`.
- **Risks**
- Manual edits are high-impact: ordering/version mistakes break enum alignment and runtime symbol resolution.
- Version encoding is easy to misread (minor/major ordering note).
- **Study notes**: This file is a code-generation primitive; treat changes as API/ABI-sensitive and validate against exported map and runtime symbol availability.

