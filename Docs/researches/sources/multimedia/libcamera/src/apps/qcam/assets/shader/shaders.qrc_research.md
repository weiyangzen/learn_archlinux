# Research: sources/multimedia/libcamera/src/apps/qcam/assets/shader/shaders.qrc

Source group: `group-025390-00a6e61a8c1a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/libcamera/src/apps/qcam/assets/shader/shaders.qrc`

**Purpose**
- Qt resource collection manifest for `qcam` shader assets.
- Bundles GLSL shader source files into the Qt resource system at build time so runtime code can load them from resources instead of filesystem paths.

**Important symbols / configuration**
- `<!DOCTYPE RCC><RCC version="1.0">`: Qt RCC manifest format/version.
- `<qresource>` block with eight `<file>` entries.
- Declared shader assets:
  - `RGB.frag`
  - `YUV_2_planes.frag`
  - `YUV_3_planes.frag`
  - `YUV_packed.frag`
  - `bayer_1x_packed.frag`
  - `bayer_unpacked.frag`
  - `bayer_unpacked.vert`
  - `identity.vert`
- Paths are deep relative references to `src/libcamera/shaders/...`.

**Dependencies**
- Qt resource compiler pipeline (`rcc`) via Qt build integration.
- Existence and correctness of referenced shader files under `src/libcamera/shaders/`.
- Rendering code in `qcam` that expects these shaders to be available as Qt resources.

**Integration role**
- Connects shared libcamera shader sources to the `apps/qcam` UI/runtime packaging layer.
- Acts as the asset bridge between core shader implementations and app-side OpenGL shader loading.

**Risks**
- Relative path fragility: tree moves/refactors can silently break resource inclusion.
- Missing/renamed shader files will fail build or cause runtime shader-loading failures.
- Manifest must stay synchronized with shader usage; stale entries or missing new shaders can cause rendering regressions.

**Study notes**
- Next useful read: where `qcam` loads shader resources (resource URLs and shader selection logic) to map each listed shader to concrete pixel-format/render paths.
- Verify whether build tests or CI checks catch missing `.qrc` entries when new shaders are added.

