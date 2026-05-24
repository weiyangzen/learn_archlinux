# Research: sources/desktop/kwin/src/plugins/showcompositing/showcompositing.cpp

Source group: `group-011387-024eff417481`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

**FILE: `sources/desktop/kwin/src/plugins/showcompositing/CMakeLists.txt`**
- **Purpose:** Builds the `showcompositing` KWin built-in effect plugin from `main.cpp` and `showcompositing.cpp`.
- **Important symbols/config:** `kwin_add_builtin_effect(showcompositing ...)` registers this as an internal KWin effect target; `target_link_libraries(... kwin)` links against core KWin symbols.
- **Dependencies:** KWin build macros and KWin core library.
- **Integration role:** Ensures the effect is compiled and discoverable by KWin’s built-in effect loading path.
- **Risks:** If build macros or plugin registration conventions change, effect may compile but not load.
- **Study notes:** Find definition of `kwin_add_builtin_effect` to understand how `metadata.json` becomes `metadata.json.stripped` at build time.

**FILE: `sources/desktop/kwin/src/plugins/showcompositing/main.cpp`**
- **Purpose:** Declares plugin factory entrypoint for the effect.
- **Important symbols/config:** `KWIN_EFFECT_FACTORY_SUPPORTED(ShowCompositingEffect, "metadata.json.stripped", return ShowCompositingEffect::supported();)` wires class creation + runtime support gate.
- **Dependencies:** `showcompositing.h`, KWin effect factory macro system, generated stripped metadata file.
- **Integration role:** Connects metadata and class type so KWin can instantiate only when supported.
- **Risks:** Mismatch between class, metadata filename, or support logic prevents load.
- **Study notes:** Inspect macro expansion to see exact plugin init and error behavior.

**FILE: `sources/desktop/kwin/src/plugins/showcompositing/metadata.json`**
- **Purpose:** Plugin metadata and localization for UI/discovery.
- **Important symbols/config:** `EnabledByDefault: false`, `License: GPL`, translated `Name`/`Description`, and `org.kde.kwin.effect.internal: true`.
- **Dependencies:** KPlugin metadata parser and KWin effect metadata schema.
- **Integration role:** Marks this as an internal, opt-in diagnostic/tool effect rather than default user effect.
- **Risks:** Translation or key-schema errors can degrade discoverability; `internal: true` may hide it from normal user-facing lists depending on host behavior.
- **Study notes:** Compare with other KWin effect metadata to confirm how `internal` and `EnabledByDefault` affect UI exposure.

**FILE: `sources/desktop/kwin/src/plugins/showcompositing/showcompositing.cpp`**
- **Purpose:** Implements lifecycle behavior of the effect.
- **Important symbols/config:** Constructor sets `effects->scene()->setLayerDebugging(true)`; destructor resets it to `false`; `supported()` returns `effects->isOpenGLCompositing()`; `blocksDirectScanout()` returns `false`.
- **Dependencies:** `effects` global handler, `WorkspaceScene`, compositing backend capability checks.
- **Integration role:** Acts as a debug toggle effect that enables scene layer-debug visualization while active.
- **Risks:** Global scene state toggling can conflict if multiple features manipulate `setLayerDebugging`; OpenGL-only support excludes non-OpenGL compositors by design.
- **Study notes:** Follow `setLayerDebugging()` call chain to see exact visual behavior and whether state is ref-counted or a plain boolean.

**FILE: `sources/desktop/kwin/src/plugins/showcompositing/showcompositing.h`**
- **Purpose:** Declares `ShowCompositingEffect` class API.
- **Important symbols/config:** Inherits `Effect`; defines constructor/destructor, override `blocksDirectScanout()`, static `supported()`, and `Q_OBJECT`.
- **Dependencies:** `effect/effect.h`; includes `effect/offscreenquickview.h` (not visibly used in this file).
- **Integration role:** Minimal effect surface that mostly controls activation/deactivation side effects.
- **Risks:** Potential stale include (`offscreenquickview.h`) adds unnecessary coupling/build cost if truly unused.
- **Study notes:** Verify whether `offscreenquickview.h` is needed indirectly for moc/macros; if not, candidate cleanup.

