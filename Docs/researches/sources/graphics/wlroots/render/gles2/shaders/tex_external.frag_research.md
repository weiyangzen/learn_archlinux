# Research: sources/graphics/wlroots/render/gles2/shaders/tex_external.frag

Source group: `group-022304-e0ec5ea3517d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wlroots/render/gles2/shaders/check.sh`
- **Purpose:** Wrapper used during build-time shader validation.
- **Important symbols/config:** `#!/bin/sh -eu`; `exec "$@" >&2` redirects child stdout to stderr.
- **Dependencies:** POSIX `sh`; external command passed as args (in this tree: `glslang`).
- **Integration role:** Meson `custom_target(..., command: [check, glslang, '@INPUT@'])` uses this so validator logs don’t become captured target output.
- **Risks:** If downstream tooling expects stdout, this wrapper changes behavior; strict `-e` causes immediate failure on any command error.
- **Study notes:** This is a build-log hygiene shim, not runtime logic.

### `sources/graphics/wlroots/render/gles2/shaders/common.vert`
- **Purpose:** Shared vertex shader for 2D quad rendering + texture coordinate projection.
- **Important symbols/config:** `uniform mat3 proj`, `uniform mat3 tex_proj`, `attribute vec2 pos`, `varying vec2 v_texcoord`.
- **Dependencies:** GLES2-era GLSL (`attribute`/`varying`), matrix math conventions.
- **Integration role:** Produces `gl_Position` and projected UVs reused by multiple fragment shaders.
- **Risks:** Uses `vec * mat` form (`pos3 * proj`), so CPU-side matrix layout/convention must match exactly.
- **Study notes:** `mat3` with homogeneous `vec3(pos, 1.0)` is a compact 2D affine transform pattern.

### `sources/graphics/wlroots/render/gles2/shaders/embed.sh`
- **Purpose:** Converts shader source bytes from stdin into a C `static const char[]`.
- **Important symbols/config:** Optional variable name `var=${1:-data}`; byte dump via `od -A n -t x1 -v`; appends `0x00` terminator.
- **Dependencies:** POSIX `sh`, `od`.
- **Integration role:** Meson pipes shader text into this script to generate embeddable headers (`*_src.h`) for compiled C sources.
- **Risks:** Output size scales directly with input bytes; assumes toolchain accepts generated initializer formatting.
- **Study notes:** Null terminator ensures C-string compatibility even though data is emitted as raw byte literals.

### `sources/graphics/wlroots/render/gles2/shaders/meson.build`
- **Purpose:** Defines shader validation and embedding pipeline in build system.
- **Important symbols/config:** `check` and `embed` helper programs; `shaders` list; per-shader `custom_target` for validation and header generation; `name.underscorify()` naming.
- **Dependencies:** Meson features (`find_program`, `custom_target`, `feed`, `capture`), `glslang`, shell scripts.
- **Integration role:** Ensures shader syntax is checked at build time and sources are embedded into `wlr_files` for renderer compilation.
- **Risks:** Build depends on `glslang` availability; shader list is manual (new shader files require explicit addition).
- **Study notes:** Two distinct targets per shader: one for validation side effects, one producing C header artifact.

### `sources/graphics/wlroots/render/gles2/shaders/quad.frag`
- **Purpose:** Solid-color fragment shader.
- **Important symbols/config:** Precision fallback macro block; `uniform vec4 color`; declares `varying vec2 v_texcoord` but does not use it.
- **Dependencies:** GLES2 fragment shader semantics.
- **Integration role:** Used when rendering untextured colored geometry (likely rectangles/quads).
- **Risks:** Unused varying may trigger warnings in strict compilers, though generally tolerated.
- **Study notes:** Minimal path: output is exactly `color`.

### `sources/graphics/wlroots/render/gles2/shaders/tex_external.frag`
- **Purpose:** Samples external EGL image textures (e.g., platform/video/imported buffers) with alpha modulation.
- **Important symbols/config:** `#extension GL_OES_EGL_image_external : require`; `uniform samplerExternalOES texture0`; `uniform float alpha`.
- **Dependencies:** GLES extension `GL_OES_EGL_image_external`; external texture binding by renderer.
- **Integration role:** Specialized textured fragment path for external texture targets not handled by plain `sampler2D`.
- **Risks:** Hard `: require` fails compilation/runtime on unsupported drivers.
- **Study notes:** Uses projected UV from vertex shader and multiplies sampled RGBA by scalar alpha.

### `sources/graphics/wlroots/render/gles2/shaders/tex_rgba.frag`
- **Purpose:** Standard RGBA texture sampling shader with global alpha.
- **Important symbols/config:** `uniform sampler2D tex`; `uniform float alpha`; precision fallback block.
- **Dependencies:** GLES2 `sampler2D` path.
- **Integration role:** Common textured rendering path where source texture alpha is meaningful and preserved.
- **Risks:** Assumes texture format/content matches RGBA expectations upstream.
- **Study notes:** Output alpha = sampled alpha × `alpha` uniform.

### `sources/graphics/wlroots/render/gles2/shaders/tex_rgbx.frag`
- **Purpose:** Texture sampling shader for RGBX-like sources where stored alpha is not trusted/used.
- **Important symbols/config:** `vec4(texture2D(tex, v_texcoord).rgb, 1.0) * alpha`.
- **Dependencies:** GLES2 `sampler2D`.
- **Integration role:** Ensures opaque base alpha (`1.0`) before applying global alpha, suitable for X-channel padding formats.
- **Risks:** Discards source alpha intentionally; wrong pipeline choice could break expected transparency.
- **Study notes:** Key distinction vs `tex_rgba.frag` is forced alpha channel normalization before modulation.

