# Research: sources/desktop/qtbase/src/opengl/qopenglfunctions_4_5_core.h

Source group: `group-014488-be54e3f02a49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/opengl/qopenglfunctions_4_5_core.h`

- **Purpose**
  - Auto-generated (`glgen`) wrapper class `QOpenGLFunctions_4_5_Core` that exposes OpenGL Core Profile APIs from 1.0 through 4.5 behind Qt’s `QAbstractOpenGLFunctions` interface.
  - Provides a stable Qt-facing call surface while dispatching to versioned backend function tables.

- **Important symbols / configuration**
  - Compile guards: disabled when `QT_NO_OPENGL` or `QT_CONFIG(opengles2)` is active.
  - `QOpenGLFunctions_4_5_Core::initializeOpenGLFunctions()` (declared) is the gate before using wrappers.
  - Backend pointers per version: `d_1_0_Core ... d_4_5_Core`.
  - `isContextCompatible(QOpenGLContext*)` and `versionProfile()` are static compatibility/profile helpers.
  - `QT_OPENGL_REMOVED_SINCE(6, 8)` blocks provide compatibility overloads (`GLsizei` to `GLsizeiptr` bridge methods).

- **Dependencies**
  - `QOpenGLVersionProfile`, `QOpenGLVersionFunctions`, `QOpenGLContext`.
  - Versioned backend types (`QOpenGLFunctions_X_Y_CoreBackend`) from Qt OpenGL internals.
  - Windows macro hygiene around `MemoryBarrier`.

- **Integration role**
  - Central typed entrypoint for desktop OpenGL core usage in Qt internals and user code targeting GL 4.5 core.
  - Inline wrappers forward directly to backend function pointers (`d_X_Y_Core->f.Function(...)`), minimizing per-call overhead.

- **Risks / caveats**
  - Generated file: manual edits are lost.
  - Massive API surface; misuse before successful init can lead to null backend access.
  - Compatibility overloads indicate API migration pressure around size types.
  - Assumes correct current context/profile at runtime.

- **Study notes**
  - Good file to understand Qt’s GL dispatch architecture: public wrapper -> version backend table.
  - Pair with corresponding backend implementation/initialization source to see where function pointers are populated and validated.

---

### `sources/desktop/qtbase/src/opengl/qopenglfunctions_es2.cpp`

- **Purpose**
  - Non-inline logic for `QOpenGLFunctions_ES2`: construction, teardown, initialization flow, context compatibility check.

- **Important symbols / configuration**
  - `initializeOpenGLFunctions()`:
    - No-op if already initialized.
    - Validates current context and ownership rules before marking initialized.
  - `isContextCompatible(QOpenGLContext*)`:
    - Requires version >= 2.0 and `QSurfaceFormat::OpenGLES`.
  - `versionProfile()` returns default `QOpenGLVersionProfile`.

- **Dependencies**
  - `QOpenGLContext`, `QSurfaceFormat`, `QAbstractOpenGLFunctions`.

- **Integration role**
  - Ensures ES2 wrapper is only considered valid on compatible current contexts.
  - Keeps runtime checks lightweight (no per-function pointer resolving here; calls are global symbols in header).

- **Risks / caveats**
  - Requires a current context; otherwise compatibility assertions/logic fail.
  - Ownership/current-context mismatch can keep object uninitialized.

- **Study notes**
  - Small but critical guardrail file; behavior is mostly policy, not rendering logic.

---

### `sources/desktop/qtbase/src/opengl/qopenglfunctions_es2.h`

- **Purpose**
  - Declares and inlines `QOpenGLFunctions_ES2`, a full OpenGL ES 2.0 function wrapper class.

- **Important symbols / configuration**
  - Build guard: available only when `QT_CONFIG(opengles2)` (or docs mode).
  - Each wrapper method forwards directly to global `::gl*` symbol.
  - Private `d_es2` is reserved “for future expansion” and currently unused.
  - Friendship with `QOpenGLContext` and static context/profile helpers mirror other Qt GL function classes.

- **Dependencies**
  - Qt OpenGL/GUI headers plus platform-provided ES2 symbols.

- **Integration role**
  - Provides Qt API parity for ES2 calls while keeping call sites object-oriented and consistent with other `QAbstractOpenGLFunctions` subclasses.
  - Works with the `.cpp` compatibility checks to avoid accidental use on non-ES contexts.

- **Risks / caveats**
  - No internal dispatch indirection: depends on correct GL symbol availability and context binding from platform layer.
  - Like all GL wrappers, safe use depends on prior `initializeOpenGLFunctions()` success.

- **Study notes**
  - Contrasts with desktop core wrapper design: ES2 uses direct global calls, while 4.5 core uses backend tables.

---

### `sources/desktop/qtbase/src/opengl/qopenglgradientcache.cpp`

- **Purpose**
  - Implements `QOpenGL2GradientCache`: caches gradient lookup textures (1D palette encoded as 2D texture of size `paletteSize() x 1`) for OpenGL paint engine usage.

- **Important symbols / configuration**
  - Global cache manager: `QOpenGL2GradientCacheWrapper` via `Q_GLOBAL_STATIC`.
  - Cache container: `QMultiHash<quint64, CacheInfo>`.
  - `paletteSize() = 1024`, `maxCacheSize() = 60`.
  - Hash key is intentionally cheap: sum of up to first three stop colors; exact match later verifies stops+opacity+interpolation mode.
  - Upload format path:
    - If `Sized16Formats` extension exists: `GL_RGBA16` + `QRgba64` + `GL_UNSIGNED_SHORT`.
    - Else: 8-bit RGBA path.
  - Eviction policy: random key eviction when full.

- **Dependencies**
  - `QOpenGLContext::currentContext()->functions()`, `QOpenGLExtensions`.
  - Shared-resource infra: `QOpenGLSharedResource`, `QOpenGLMultiGroupSharedResource`.
  - Color math/helpers from `qdrawhelper_p.h`, `qrgba64_p.h`.
  - Mutex for thread-safe cache map access.

- **Integration role**
  - Reduces repeated CPU gradient table generation and GL texture creation during 2D painting on OpenGL backends.
  - Tied to context share-group lifetime through Qt shared-resource system.

- **Risks / caveats**
  - Random eviction can cause cache churn under patterned workloads (not LRU/LFU).
  - Hash is weak (collision-prone) but corrected by full entry comparison; costs extra lookup time under collisions.
  - Gradient interpolation loop computes `1 / (stop[i+1]-stop[i])`; if zero-distance stops occur, this is numerically risky unless upstream guarantees strictly increasing stops.
  - Cleanup assumes a valid current context when deleting textures.

- **Study notes**
  - Key optimization tradeoff: tiny hash + collision disambiguation vs expensive full-key hashing.
  - Good candidate for profiling if paint-heavy scenes show texture churn.

---

### `sources/desktop/qtbase/src/opengl/qopenglgradientcache_p.h`

- **Purpose**
  - Private declaration of gradient cache resource class used by Qt OpenGL painting internals.

- **Important symbols / configuration**
  - `QOpenGL2GradientCache` derives from `QOpenGLSharedResource`.
  - `CacheInfo` stores `texId`, full `QGradientStops`, `opacity`, `InterpolationMode`.
  - Two overloads of `generateGradientColorTable` support 16-bit and 8-bit upload paths.

- **Dependencies**
  - Private Qt OpenGL context resource framework, QtCore mutex/hash containers, `QGradient`, `QRgba64`.

- **Integration role**
  - Defines API and storage model consumed by `qopenglgradientcache.cpp` and OpenGL paint engine code.

- **Risks / caveats**
  - Marked private/internal; ABI/API stability is explicitly not guaranteed.

- **Study notes**
  - Header documents cache sizing choices directly (`paletteSize`, `maxCacheSize`) and is the quickest place to inspect policy constants.

---

### `sources/desktop/qtbase/src/opengl/qopenglpaintdevice.cpp`

- **Purpose**
  - Implements `QOpenGLPaintDevice`, enabling `QPainter` rendering onto current OpenGL contexts/FBO targets.

- **Important symbols / configuration**
  - Captures `QOpenGLContext::currentContext()` at private construction time.
  - Thread-local engine pool: `QOpenGLEngineThreadStorage` (`QThreadStorage<QPaintEngine*>`).
  - `paintEngine()`:
    - Reuses per-thread engine by default.
    - Allocates dedicated `QOpenGL2PaintEngineEx` when shared engine is active on another device.
  - Device metrics map (`metric(...)`) includes DPI and device-pixel-ratio handling.
  - `ensureActiveTarget()` virtual hook for rebinding target/FBO (default no-op).

- **Dependencies**
  - Paint stack: `QPaintDevice`, `QPaintEngine`, `QOpenGL2PaintEngineEx`.
  - OpenGL context/framebuffer private headers.
  - Font-private defaults for DPI initialization.

- **Integration role**
  - Bridge class between high-level Qt painting API and GL-backed rendering path.
  - Used when mixing painter-based 2D drawing with OpenGL scenes.

- **Risks / caveats**
  - OpenGL state is intentionally mutated by paint engine; caller must handle state restoration when mixing native GL.
  - Stored context pointer is non-owning; lifecycle/context-current correctness must be managed externally.
  - `size`/DPR metadata affect painter behavior but do not themselves enforce GL viewport/FBO dimensions.

- **Study notes**
  - Read class docs in this file for expected usage contracts (especially `beginNativePainting()/endNativePainting()` sequencing).

---

### `sources/desktop/qtbase/src/opengl/qopenglpaintdevice.h`

- **Purpose**
  - Public API declaration for `QOpenGLPaintDevice`.

- **Important symbols / configuration**
  - Available only when OpenGL is enabled (`!QT_NO_OPENGL`).
  - Core API: constructors, `paintEngine()`, sizing/DPI/DPR setters, `paintFlipped`, `context()`, `ensureActiveTarget()`.

- **Dependencies**
  - QtGui painting and OpenGL context headers.
  - PIMPL via `QScopedPointer<QOpenGLPaintDevicePrivate>`.

- **Integration role**
  - User-facing class for directing `QPainter` to GL targets while preserving standard `QPaintDevice` semantics.

- **Risks / caveats**
  - Copy disabled (`Q_DISABLE_COPY`); ownership/lifetime are explicit.
  - Behavior depends heavily on current GL context correctness at use time.

- **Study notes**
  - Minimal API surface; implementation details and caveats are mostly in `.cpp` and private header.

---

### `sources/desktop/qtbase/src/opengl/qopenglpaintdevice_p.h`

- **Purpose**
  - Private implementation structure for `QOpenGLPaintDevice`.

- **Important symbols / configuration**
  - Stores mutable runtime state: `size`, `ctx`, DPM values, DPR, `flipped`, engine pointer.
  - Virtual hooks `beginPaint()` / `endPaint()` allow specialization in internal subclasses.

- **Dependencies**
  - Public `qopenglpaintdevice.h`, private global helpers.

- **Integration role**
  - Encapsulates state and extension points for OpenGL paint-device variants used inside Qt internals.

- **Risks / caveats**
  - Private header with no stability guarantee.
  - `ctx` and `engine` are raw pointers; correctness relies on higher-level lifetime management.

- **Study notes**
  - Useful anchor for understanding what state `metric()` and engine selection logic in `.cpp` operate on.

