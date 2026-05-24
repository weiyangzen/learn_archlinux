# Research: sources/desktop/qtbase/examples/opengl/doc/images/stereoexample-rightbuffer.png

Source group: `group-013543-ba08b42c2dfc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/examples/opengl/doc/images/2dpainting-example.png`

- **Purpose**: Screenshot asset for the Qt OpenGL “2dpainting” example docs.
- **Important metadata/config**: PNG (`IHDR` present), approx. `454x276`, color type appears truecolor (no alpha in `IHDR`).
- **Dependencies**: Any PNG-capable renderer in Qt docs pipeline (browser/qdoc output viewer).
- **Integration role**: Static documentation image likely referenced by example docs/QDoc pages.
- **Risks**: Binary-only asset; no editable source; potential drift if example UI/output changes.
- **Study notes**: Filename strongly indicates mapping to the `2dpainting` example; verify exact linkage in nearby `.qdoc`/doc source.

## FILE: `sources/desktop/qtbase/examples/opengl/doc/images/cube.png`

- **Purpose**: Screenshot/render output image for a cube OpenGL example.
- **Important metadata/config**: PNG, approx. `800x480`, truecolor layout from `IHDR`.
- **Dependencies**: PNG decoding in generated docs/pages.
- **Integration role**: Visual reference for the cube example behavior/output.
- **Risks**: Large binary in VCS; screenshot may not match current renderer/platform output.
- **Study notes**: Use neighboring docs text to confirm whether this is runtime screenshot vs conceptual illustration.

## FILE: `sources/desktop/qtbase/examples/opengl/doc/images/cube_faces.png`

- **Purpose**: Likely explanatory/visual asset showing cube faces for docs.
- **Important metadata/config**: PNG, approx. `800x600`; includes `sRGB`, `gAMA`, `cHRM`; `tEXt Software: Paint.NET v3.5.5`.
- **Dependencies**: PNG + color-management aware viewers (metadata may affect display consistency).
- **Integration role**: Documentation figure (possibly annotated/manual image rather than raw screenshot).
- **Risks**: Tool-origin metadata implies manual editing workflow; source project file not present.
- **Study notes**: If updates are needed, capture original authoring process or recreate in a reproducible way.

## FILE: `sources/desktop/qtbase/examples/opengl/doc/images/hellogl2-example.png`

- **Purpose**: Screenshot for the `hellogl2` example documentation.
- **Important metadata/config**: PNG, approx. `558x523`, RGBA (`IHDR` color type suggests alpha); `tEXt Software: gnome-screenshot`.
- **Dependencies**: PNG rendering in docs; alpha handling by viewer.
- **Integration role**: Demonstrates expected output/window content for Hello GL2.
- **Risks**: Platform-specific capture (GNOME) may look different from other environments.
- **Study notes**: Good candidate to refresh when example rendering path changes (OpenGL2 behavior often driver-sensitive).

## FILE: `sources/desktop/qtbase/examples/opengl/doc/images/hellogles3-example.png`

- **Purpose**: Screenshot for the `hellogles3` docs.
- **Important metadata/config**: PNG, approx. `603x456`, RGBA-like `IHDR` format.
- **Dependencies**: PNG support in doc output.
- **Integration role**: Visual output reference for GLES3 example.
- **Risks**: GLES output can vary by GPU/driver; screenshot may age quickly.
- **Study notes**: Compare with `hellogl2-example.png` usage to ensure consistent doc narrative across GL backends.

## FILE: `sources/desktop/qtbase/examples/opengl/doc/images/stereoexample-leftbuffer.png`

- **Purpose**: Left-buffer image for stereo rendering example docs.
- **Important metadata/config**: PNG, approx. `1253x688`, RGBA-style `IHDR`.
- **Dependencies**: PNG support; stereo-example doc logic that references paired left/right assets.
- **Integration role**: One half of a stereo pair used to explain/render left eye buffer.
- **Risks**: Pair consistency risk if one side is updated independently.
- **Study notes**: Treat with `stereoexample-rightbuffer.png` as an inseparable pair in reviews/updates.

## FILE: `sources/desktop/qtbase/examples/opengl/doc/images/stereoexample-rightbuffer.png`

- **Purpose**: Right-buffer companion image for stereo rendering docs.
- **Important metadata/config**: PNG, approx. `1253x688`, RGBA-style `IHDR`.
- **Dependencies**: Same as left-buffer asset.
- **Integration role**: Right eye/buffer counterpart in stereo documentation.
- **Risks**: Mismatch with left-buffer image breaks stereo explanation.
- **Study notes**: Validate both dimensions and capture timing/content remain synchronized across the pair.

---

### Cross-file observations

- These are all **binary PNG doc assets** under Qt OpenGL examples; no code symbols/functions are embedded.
- The meaningful “configuration” here is mostly **image metadata** (dimensions/color profile/capture software tags).
- For deeper source-trace, next step is scanning adjacent docs (`.qdoc`/HTML includes) to map exact references and ensure no orphaned assets.

