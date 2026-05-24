# Research: sources/multimedia/libcamera/Documentation/sensor_driver_requirements.rst

Source group: `group-025341-1c17936ea8bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/Documentation/introduction.rst`
- **Purpose:** Top-level orientation for libcamera: what problem it solves (complex camera stacks) and how users should consume it (native API vs frameworks).
- **Important symbols/config:** Describes stack layers, `CameraManager.singleton()` Python snippet, `LD_PRELOAD` V4L2 compatibility concept, adaptation components (GStreamer element, Android HAL).
- **Dependencies:** Linux media stack (`Media Controller`, V4L2 video/subdev APIs), optional ecosystems (`GStreamer`, `pipewire`, Android HAL conventions).
- **Integration role:** Entry document linking to deeper guides (`application-developer`, pipeline handler/IPA guides); anchors project mental model before API docs.
- **Risks:** “Simple API” messaging can hide platform-specific limits; compatibility layer is explicitly best-effort and not feature-complete vs native libcamera.
- **Study notes:** Keep the 4-layer stack in mind: kernel drivers → libcamera core → adaptation layers → apps/frameworks.

## `sources/multimedia/libcamera/Documentation/isp-feature-matrix.rst`
- **Purpose:** Status table of ISP feature support by platform/SoC and software ISP backends.
- **Important symbols/config:** Status legend (`✅`, `🛠️`, `🚫`, `❓`), platform columns (i.MX8MP, RK, RPi4/5, IPU3, Renesas Mali-C55-based, SoftISP), feature rows (AF, HDR, LTM, gamma, etc.).
- **Dependencies:** Depends on current pipeline/IPA implementation state; references contributing workflow and platform notes/footnotes.
- **Integration role:** Quick capability map for planning ports, feature expectations, and patch impact.
- **Risks:** High staleness risk; unknown/needs-dev cells may be interpreted as hard guarantees if not cross-checked with code and recent patches.
- **Study notes:** Treat as planning signal, not API contract; verify key cells against pipeline-specific docs and current tree.

## `sources/multimedia/libcamera/Documentation/lens_driver_requirements.rst`
- **Purpose:** Minimal kernel lens-driver contract required by libcamera `CameraLens`.
- **Important symbols/config:** Mandatory V4L2 control `V4L2_CID_FOCUS_ABSOLUTE`; assumes V4L2 compliance.
- **Dependencies:** V4L2 subdev userspace API and kernel lens-driver implementation.
- **Integration role:** Kernel-driver bring-up checklist for autofocus-capable lens support in libcamera pipelines/apps.
- **Risks:** Very minimal doc; missing optional controls/behavior details may require reading code for full compatibility expectations.
- **Study notes:** Start with control presence/writability and verify subdev exposure path in media graph.

## `sources/multimedia/libcamera/Documentation/libcamera_architecture.rst`
- **Purpose:** Architecture overview of libcamera internals and component boundaries.
- **Important symbols/config:** Core roles: `CameraManager`, `Camera`, `PipelineHandler`, IPA modules/plugins, helpers (MC/V4L2 support, buffer allocator, sandbox IPC, plugin manager).
- **Dependencies:** Kernel media APIs, dmabuf transport, plugin loading, sandboxed process model for external IPA modules.
- **Integration role:** Canonical decomposition for contributors adding platform support or refactoring internals.
- **Risks:** Platform list can drift as support evolves; internal/public API boundaries must be respected to avoid relying on unstable internals.
- **Study notes:** Key invariant: Pipeline Handlers own hardware-specific control; IPA only interacts through handler-defined interface.

## `sources/multimedia/libcamera/Documentation/mainpage.dox`
- **Purpose:** Doxygen landing page with conditional public vs internal API framing.
- **Important symbols/config:** `\if internal` / `\else` switches, links to intro docs, app-developer guide, pipeline/IPA guides.
- **Dependencies:** Doxygen preprocessing and doc build configuration selecting internal/public mode.
- **Integration role:** Front door for generated API references; routes users to correct audience-specific docs.
- **Risks:** Broken relative links or misconfigured internal/public build flags degrade discoverability.
- **Study notes:** Check this when adjusting doc IA/navigation or split between public/internal references.

## `sources/multimedia/libcamera/Documentation/mali-c55.dot`
- **Purpose:** Graphviz media-pipeline diagram for a Mali-C55-based camera graph.
- **Important symbols/config:** Nodes for sensor (`imx415`), CSI2 RX, ISP, resizers, stats/params video nodes; edges with styles (`dashed`, `bold`) indicating link semantics.
- **Dependencies:** Graphviz `dot` in doc build; reflects specific kernel media entity naming/device nodes.
- **Integration role:** Visual aid used from introduction/docs to illustrate pipeline complexity libcamera abstracts.
- **Risks:** Device node names and topology can diverge from runtime/kernel revisions; documentation may become misleading if not updated with driver changes.
- **Study notes:** Useful for mapping subdev/video node flow and 3A stats/params paths.

## `sources/multimedia/libcamera/Documentation/meson.build`
- **Purpose:** Build orchestration for libcamera documentation (Doxygen + Sphinx + linkcheck).
- **Important symbols/config:**
  - Tools: `doxygen`, `dot`, `sphinx-build[-3]`.
  - Generated configs: `Doxyfile-common`, `Doxyfile-public`, `Doxyfile-internal`, Sphinx `conf.py`.
  - Inputs split into `doxygen_public_input` vs `doxygen_internal_input`.
  - Guards/options: `get_option('documentation')`, `doc_werror`, doxylink minimum `>=1.6.1`.
  - Targets: `doxygen-public`, `doxygen-internal`, `documentation`, `documentation-linkcheck`.
- **Dependencies:** Meson custom targets/scripts (`gen-doxyfile.py`, `install-doxygen.sh`), Python module `sphinxcontrib.doxylink`.
- **Integration role:** Central doc pipeline; ensures API refs are generated before Sphinx HTML and installed under versioned doc dir.
- **Risks:** Missing/old doxylink hard-fails build; tool name differences (`sphinx-build-3`) and conditional target dependencies can break CI on distro variance.
- **Study notes:** Public/internal two-pass Doxygen design is key; Sphinx target depends on both outputs.

## `sources/multimedia/libcamera/Documentation/python-bindings.rst`
- **Purpose:** Documents current state and deviations of Python bindings from C++ API.
- **Important symbols/config:** `CameraManager.singleton()`, request completion model via eventfd + `CameraManager.get_ready_requests()`, control/property simplifications (dicts instead of `ControlList`/`ControlInfoMap`, no explicit `ControlValue` class).
- **Dependencies:** Binding implementation constraints (threading, Python memory model), underlying C++ API semantics.
- **Integration role:** Sets expectations for Python users and contributors during API maturation.
- **Risks:** Explicitly work-in-progress; API instability likely, especially around simplified abstractions and async request handling.
- **Study notes:** Main behavioral difference is completion signaling/thread boundary, not just naming style conversion.

## `sources/multimedia/libcamera/Documentation/runtime_configuration.rst`
- **Purpose:** Defines runtime tuning via YAML config and env vars, including precedence and option catalog.
- **Important symbols/config:**
  - Config search order: `$XDG_CONFIG_HOME` → `LIBCAMERA_SYSCONF_DIR` → `LIBCAMERA_DATA_DIR`.
  - Env-vars override file settings.
  - Key namespaces: `ipa.*`, `pipelines_match_list`, `pipelines.simple.supported_devices.*`, `software_isp.*`.
  - Logging vars: `LIBCAMERA_LOG_FILE`, `LIBCAMERA_LOG_LEVELS`, `LIBCAMERA_LOG_COLOR`.
- **Dependencies:** Logger categories/macros (`LOG_DEFINE_CATEGORY`, `LOG_DECLARE_CATEGORY`), IPA module/config discovery, software ISP runtime.
- **Integration role:** Operational control surface for deployers/debugging/bring-up without recompilation.
- **Risks:** Misconfigured precedence/path lists can silently select wrong modules/tuning; aggressive log levels can affect performance and log volume.
- **Study notes:** Separate “selection” knobs (pipeline matching/path overrides) from “behavior” knobs (isolation, softisp mode/threads/measurement).

## `sources/multimedia/libcamera/Documentation/sensor-support.rst`
- **Purpose:** Human-readable list of currently supported sensor models by vendor.
- **Important symbols/config:** Vendor/model table (Sony, Omnivision, On-Semi, ST, Galaxy Core).
- **Dependencies:** Underlying kernel driver support and libcamera integration/tuning availability.
- **Integration role:** Quick compatibility reference for platform bring-up and user expectations.
- **Risks:** Can lag actual support matrix in code; “listed” does not guarantee every board wiring/config works out-of-box.
- **Study notes:** Use as discovery list, then validate against pipeline handler + sensor driver requirements.

## `sources/multimedia/libcamera/Documentation/sensor_driver_requirements.rst`
- **Purpose:** Defines mandatory/optional V4L2 sensor-driver features required by `CameraSensor`.
- **Important symbols/config:**
  - Mandatory RAW controls: `V4L2_CID_ANALOGUE_GAIN`, `EXPOSURE`, `HBLANK`, `PIXEL_RATE`, `VBLANK`.
  - Exposure unit requirement: lines.
  - Gain translation requirement via `CameraSensorHelper`.
  - Optional controls: orientation/rotation, `HFLIP`, `VFLIP`.
  - Selection API targets: `CROP_BOUNDS`, `CROP_DEFAULT`, `CROP` via `VIDIOC_SUBDEV_G_SELECTION`.
- **Dependencies:** Kernel V4L2 control semantics/flags (including `V4L2_CTRL_FLAG_MODIFY_LAYOUT` for Bayer flips).
- **Integration role:** Core contract for correct auto-control/timing math and sensor geometry handling.
- **Risks:** Unit/flag mismatches produce subtle IQ/control-loop errors; upcoming promotion of selection API to mandatory may break older drivers.
- **Study notes:** Highest-risk integration bugs are wrong exposure units and incorrect Bayer layout reporting after flips.

## `sources/multimedia/libcamera/Documentation/sensor_model.svg`
- **Purpose:** Inkscape-authored diagram visualizing sensor sampling pipeline concepts (pixel array, analog crop, digital crop, subsampling, media bus).
- **Important symbols/config:** Large number of repeated colored pixel blocks (Bayer-like cells), dashed crop rectangles, arrows/numbered callouts, text labels for stage semantics.
- **Dependencies:** SVG/Inkscape metadata; used as documentation asset (likely rendered in Sphinx docs).
- **Integration role:** Conceptual visual companion to sensor model/selection docs, helping explain geometry transformations.
- **Risks:** Very dense manual SVG with many duplicated primitives is hard to maintain and diff-review; semantic meaning can be lost without accompanying prose.
- **Study notes:** Focus on labeled regions/arrows rather than raw XML primitives when updating; prefer editing in Inkscape, not hand-editing XML.

