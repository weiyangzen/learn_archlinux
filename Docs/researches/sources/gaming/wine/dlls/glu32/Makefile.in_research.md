# Research: sources/gaming/wine/dlls/glu32/Makefile.in

Source group: `group-018864-5df4046dca82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/glu32/Makefile.in`
- **Purpose:** Build definition for Wine’s `glu32.dll` module.
- **Important config:** `MODULE = glu32.dll`, `IMPORTLIB = glu32`, `IMPORTS = opengl32`.
- **Notable flag:** `EXTRADLLFLAGS = -Wb,--prefer-native` indicates loader preference for native DLL when configured.
- **Source composition:** Mixes GLU utility (`glu.c`), tessellation core (`geom.c`, `mesh.c`, `sweep.c`, `tess.c`, etc.), and mipmap/scaling (`mipmap.c`).
- **Integration role:** Declares the compilation unit boundary for the GLU compatibility layer in Wine.
- **Risk/study note:** Missing/extra source here directly changes exported runtime behavior; keep aligned with `glu32.spec`.

## `sources/gaming/wine/dlls/glu32/geom.c`
- **Purpose:** Robust geometric predicates and edge intersection math for tessellation.
- **Important symbols:** `__gl_edgeEval`, `__gl_edgeSign`, `__gl_transEval`, `__gl_transSign`, `__gl_vertCCW`, `__gl_edgeIntersect`, `Interpolate`.
- **Dependencies:** `tess.h` macros/types (`VertLeq`, `TransLeq`, `EdgeEval`, `EdgeSign`, `GLUvertex`), plus `assert`.
- **Integration role:** Numerical foundation used by sweep/mesh/tess steps to classify orientation and compute stable intersections.
- **Risks:** Degenerate/near-collinear cases are acknowledged as unreliable; correctness depends on ordering preconditions enforced mostly by `assert`.
- **Study note:** Read together with `sweep.c` call sites to understand why both exact-ish (`Eval`) and cheaper sign-only (`Sign`) variants exist.

## `sources/gaming/wine/dlls/glu32/glu.c`
- **Purpose:** GLU-facing helper APIs plus partial/stubbed NURBS entrypoints.
- **Important symbols:** `errors[]`, `wine_gluErrorString`, `wine_gluErrorUnicodeStringEXT`, `wine_gluGetString`, `wine_gluCheckExtension`.
- **Dependencies:** Wine headers (`wine/wgl.h`, `wine/glu.h`, `wine/debug.h`) and GL/GLU enums.
- **Integration role:** Implements exported symbols mapped in `glu32.spec`; provides compatibility strings and extension parsing.
- **Risks:** Most NURBS functions are hard stubs (`assert(0)`), so real calls can abort in debug builds; Unicode error cache uses static mutable storage.
- **Study note:** Error mapping table is a key compatibility surface; compare with native GLU behavior for edge-case error codes.

## `sources/gaming/wine/dlls/glu32/glu32.spec`
- **Purpose:** ABI/export map for `glu32.dll` stdcall entrypoints.
- **Important config:** Maps many exports to C implementations (e.g., `wine_gluErrorString`, `wine_gluBuild2DMipmaps`) and leaves others to similarly named symbols in other units.
- **Dependencies:** Must stay signature-consistent with `wine/glu.h` and function implementations across this module.
- **Integration role:** Defines what Windows callers can import and how calls bind at runtime.
- **Risks:** Signature drift here causes hard ABI breakage/crashes; exporting unsupported stubs still exposes runtime failure paths.
- **Study note:** Use this as the canonical checklist when auditing GLU API coverage in Wine.

## `sources/gaming/wine/dlls/glu32/mesh.c`
- **Purpose:** Half-edge mesh implementation plus monotone-region tessellation helpers.
- **Important symbols:** Core ops `__gl_meshMakeEdge`, `__gl_meshSplice`, `__gl_meshDelete`, `__gl_meshConnect`, lifecycle ops `__gl_meshNewMesh`, `__gl_meshDeleteMesh`, and post-processing (`__gl_meshTessellateInterior`, `__gl_meshSetWindingNumber`).
- **Dependencies:** `mesh.h`/`tess.h` invariants, Win32 heap APIs (`HeapAlloc`/`HeapFree`), orientation tests (`EdgeSign`, `VertLeq`).
- **Integration role:** Structural backbone for polygon tessellation pipeline; used by sweep and tess logic to mutate topology safely.
- **Risks:** Some allocation-failure paths return early after partial topology changes (possible leak/inconsistent intermediate state); correctness heavily relies on invariants and debug assertions.
- **Study note:** Understand `Splice` semantics first; nearly all topology transforms reduce to that primitive.

## `sources/gaming/wine/dlls/glu32/mesh.h`
- **Purpose:** Data model and API contract for GLU half-edge mesh operations.
- **Important symbols:** `GLUvertex`, `GLUface`, `GLUhalfEdge`, `GLUmesh`, navigation macros (`Dst`, `Rface`, `Lprev`, `Rnext`, etc.), exported mesh function prototypes.
- **Dependencies:** `wine/glu.h` for GL types/booleans.
- **Integration role:** Shared internal interface across tessellation sources (`mesh.c`, `sweep.c`, `tess.c`).
- **Risks:** Macro-heavy pointer navigation is powerful but fragile; misuse can silently corrupt topology.
- **Study note:** The long comments document invariants better than code alone; treat them as required reading before modifying mesh ops.

## `sources/gaming/wine/dlls/glu32/mipmap.c`
- **Purpose:** Full software path for `gluScaleImage` and 1D/2D mipmap generation across many pixel formats (including packed formats).
- **Important symbols/config:** `PixelStorageModes`, `Type_Widget`, `checkMipmapArgs`, `closestFit`, `gluScaleImage`, `gluBuild1DMipmaps`, `gluBuild2DMipmaps`, and large families of `halve*`, `scale_internal_*`, `extract*/shove*`.
- **Dependencies:** OpenGL/WGL state APIs (`glGetIntegerv`, `glPixelStorei`, `glTexImage*`, `glGetTexLevelParameteriv`, `glGetString`, `wglGetCurrentContext`) and Win32 heap APIs.
- **Integration role:** Implements GLU texture utility behavior expected by legacy apps on top of current GL driver capabilities.
- **Risks:** Very stateful and pointer-arithmetic-heavy; potential overflow/OOB hazards for extreme dimensions; strict-aliasing/byte-swap casts are delicate; behavior intentionally diverges in places (e.g., `GLU_INVALID_OPERATION` alias and no-context return choice).
- **Study note:** Trace one concrete path first (e.g., `GL_UNSIGNED_BYTE` in `gluBuild2DMipmaps`) before touching packed-pixel branches; verify GL pixel-store state restoration on all error exits.

