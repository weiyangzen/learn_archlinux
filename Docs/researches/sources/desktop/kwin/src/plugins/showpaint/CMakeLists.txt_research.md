# Research: sources/desktop/kwin/src/plugins/showpaint/CMakeLists.txt

Source group: `group-011390-fdb038107b2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/showpaint/CMakeLists.txt`
- **Purpose:** Builds the `showpaint` KWin effect plugin from `main.cpp` and `showpaint.cpp`.
- **Important symbols/config:** `kwin_add_builtin_effect(showpaint ...)` indicates this is built-in effect wiring; `target_link_libraries(showpaint PRIVATE kwin)` binds to KWin effect/runtime APIs.
- **Dependencies:** KWin build macros and `kwin` target.
- **Integration role:** Registers this effect as part of KWin’s plugin/effect build pipeline.
- **Risks:** Minimal; main risk is build-time coupling to KWin internal CMake macros/target names.
- **Study notes:** Confirm how `kwin_add_builtin_effect` handles metadata embedding (`metadata.json.stripped`) and install/registration semantics.

### `sources/desktop/kwin/src/plugins/showpaint/main.cpp`
- **Purpose:** Effect entrypoint/factory registration.
- **Important symbols/config:** `KWIN_EFFECT_FACTORY(ShowPaintEffect, "metadata.json.stripped")` binds class creation to stripped metadata.
- **Dependencies:** `showpaint.h`, KWin effect factory macro, Qt MOC include (`main.moc`).
- **Integration role:** Connects plugin loader to `ShowPaintEffect` implementation.
- **Risks:** If metadata filename or generation step changes, factory registration can break at runtime/load time.
- **Study notes:** Trace where `metadata.json` becomes `metadata.json.stripped` in KWin build tooling.

### `sources/desktop/kwin/src/plugins/showpaint/metadata.json`
- **Purpose:** Plugin metadata (name/description/translations/license/category/default enablement).
- **Important symbols/config:**  
  - `EnabledByDefault: false`  
  - `Category: "Tools"`  
  - `org.kde.kwin.effect.internal: true` (internal effect)
- **Dependencies:** KPlugin metadata schema and KWin effect metadata keys.
- **Integration role:** Controls discoverability/identity and policy flags for plugin loading and UI presentation.
- **Risks:** Translation-heavy file is prone to merge noise; semantic flags (`internal`, default disabled) are behavior-critical.
- **Study notes:** Verify how `internal: true` affects visibility in effect settings and whether shortcut activation is defined elsewhere.

### `sources/desktop/kwin/src/plugins/showpaint/showpaint.cpp`
- **Purpose:** Implements paint-region highlighting overlay for recently updated screen regions.
- **Important symbols/config:**  
  - `s_alpha = 0.2` overlay transparency  
  - `s_colors` rotating debug palette  
  - `paintScreen(...)` delegates normal painting first, then overlays damage region  
  - Backend split: `paintGL(...)` for OpenGL; `paintQPainter(...)` for QPainter compositing  
  - `m_colorIndex` increments each frame and wraps
- **Dependencies:** KWin rendering/effect APIs (`Effect`, `RenderTarget`, `RenderViewport`, `Region`, `effects`), OpenGL utils/shaders/VBO, Qt color/painter types.
- **Integration role:** Post-paint diagnostic visualization layer in KWin compositing pipeline.
- **Risks:**  
  - Per-frame vertex list rebuild/allocation can add overhead on heavy damage regions.  
  - GL state changes (blend enable/disable) rely on surrounding pipeline correctness.  
  - Color index increments per `paintScreen` call; on multi-output/high FPS this may cycle very quickly.
- **Study notes:** Check if include `core/pixelgrid.h`/`QAction` is still needed; inspect whether color cycling rate was intentionally frame-based.

### `sources/desktop/kwin/src/plugins/showpaint/showpaint.h`
- **Purpose:** Declares `ShowPaintEffect` class and override points.
- **Important symbols/config:**  
  - Inherits `Effect`  
  - Overrides `paintScreen(...)`  
  - Private backend helpers `paintGL(...)`, `paintQPainter(...)`  
  - `m_colorIndex` state for palette rotation
- **Dependencies:** `effect/effect.h`, Qt meta-object system (`Q_OBJECT`).
- **Integration role:** Defines effect interface contract with KWin compositor.
- **Risks:** API drift risk if KWin effect method signatures change.
- **Study notes:** Good minimal header; behavior/state is intentionally centralized in implementation.

