# Research: sources/graphics/xserver/doc/Xserver-spec.xml

Source group: `group-022348-39a97a6f13f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/doc/Xserver-spec.xml`

**Purpose**
- Canonical DocBook source for the “Definition of the Porting Layer for the X v11 Sample Server”.
- Describes X server architecture and porting contracts across DIX, OS, DDX, extension interfaces, resource model, input/screen/GC/pixmap/window APIs, and shutdown/CLI hooks.

**Important symbols/configuration**
- DocBook setup: external entities from `defs.ent` and `/xserver/doc/xml/xserver.ent`; version metadata via entities like `&fullrelvers;`, `&xserver.version;`, `&xserver.reldate;`.
- Defines/records many API entry points and function-pointer contracts (e.g., `CreateNewResourceType`, `dixLookupResourceByType`, `WaitForSomething`, `SetInputCheck`, `AddScreen`, `CreateGC`, `FillSpans`, cursor/colormap/window hooks, `dixRegisterPrivateKey`, wrapper patterns).
- Includes portability taxonomy table (`dix`, `os`, `ddx`, `mi`, `hd`, `none`) for routines.

**Dependencies**
- Build-time: DocBook toolchain (`xmlto` + XSL stylesheets).
- Content references many headers and source paths (`Xserver/include/*.h`, `Xserver/dix`, `Xserver/os`, `Xserver/mi`, `Xserver/fb`), and related docs (“Strategies for Porting”, protocol specs).

**Integration role**
- Developer-facing architecture/spec document used during server porting and extension work.
- Input consumed by doc build targets (`meson.build`) for HTML/PS/PDF artifacts.

**Risks**
- Explicitly marked incomplete in areas (notably Render/shadow framebuffer docs in the abstract note).
- Historical revisions and mixed-era guidance can diverge from current implementation details.
- Minor textual issues/typos in such a large file can propagate into generated docs.

**Study notes**
- Treat as interface contract map first, implementation guide second.
- Cross-check each described API with current headers/source before coding.
- Use routine summary tables as an index, then drill into the corresponding section and referenced source files.

---

## FILE: `sources/graphics/xserver/doc/c-extensions`

**Purpose**
- Policy note on C language/toolchain features expected by the X server tree.

**Important symbols/configuration**
- Optional annotations/macros: `_X_SENTINEL`, `_X_ATTRIBUTE_PRINTF`, `_X_EXPORT`, `_X_HIDDEN`, `_X_INTERNAL`, `_X_INLINE`, `_X_DEPRECATED`.
- Mandatory language features: named initializers, variadic macros, interleaved declarations/code.
- Platform baseline notes: POSIX-1.2001-level assumptions for non-OS code; UNIX03-like Unix targets; Cygwin vs MinGW differences; minimum OS assumptions (Linux, Windows NT 6.0, OSX 10.5 as written).

**Dependencies**
- Relies on compiler support (C89+ minimum, effectively GCC/modern C features noted).
- Tied to macro definitions from X headers (explicitly mentions `Xfuncproto.h`).

**Integration role**
- Guides portability decisions and coding style across the server codebase.
- Explains why some code paths are stubbed/conditional for `WIN32`.

**Risks**
- Contains dated platform statements/TODOs (Solaris/*BSD/old OSX version note), so may not match current project reality.
- Misreading “optional vs mandatory” can cause portability regressions or build breaks.

**Study notes**
- Use as historical baseline + intent document; verify against current build system and CI compiler matrix.
- Especially relevant when introducing new macros/attributes or Windows-portable code.

---

## FILE: `sources/graphics/xserver/doc/filter-xmlto.sh`

**Purpose**
- Wrapper script to run `xmlto` while filtering noisy, low-value warnings from logs.

**Important symbols/configuration**
- Executes passed command (`"$@"`), captures stderr/stdout, filters with `grep -v` patterns:
  - `overflows`, `Making`, `hyphenation`, `Font.*not found`, `/tmp/xml`, `Rendered`.
- Preserves and returns the original `xmlto` exit code via FD juggling (`3`/`4`) and subshell pipeline.

**Dependencies**
- POSIX shell, `grep`, and a caller that provides `xmlto` command/args.
- Behavior depends on warning text matching those regex/string filters.

**Integration role**
- Build hygiene utility: keeps doc-build logs readable without hiding command failure status.

**Risks**
- Filter may suppress useful diagnostics if messages match excluded patterns.
- Pipeline/FD logic is compact and fragile for maintenance.
- Assumes message formats that may change across tool versions.

**Study notes**
- If doc failures seem “silent,” inspect by bypassing this wrapper.
- Keep patterns narrowly targeted; review after toolchain upgrades.

---

## FILE: `sources/graphics/xserver/doc/meson.build`

**Purpose**
- Meson rules for building developer docs from DocBook XML in this directory.

**Important symbols/configuration**
- Guarded by `build_docs_devel`.
- Builds docs for basenames `Xserver-spec` and `Xinput`.
- HTML target: `xmlto ... xorg-xhtml.xsl ... xhtml-nochunks`.
- Optional PS/PDF targets under `build_docs_pdf`: `xmlto ... xorg-fo.xsl --with-fop {ps|pdf}` and `img.src.path`.
- Outputs generated in `meson.current_build_dir()`.
- Includes `subdir('dtrace')`.

**Dependencies**
- `xmlto`, stylesheet path variable `doc_stylesheet_srcdir`, and `docs_xmlto_search_flags`.
- Meson options/variables `build_docs_devel`, `build_docs_pdf`.

**Integration role**
- Central doc build orchestration for this subtree; ties XML sources to generated artifacts in build graph.

**Risks**
- Missing/incorrect toolchain or stylesheet paths break doc generation.
- Doc targets are `install: false`; artifacts won’t be installed unless other rules handle that.
- Hardcoded basename list means new XML docs need explicit addition.

**Study notes**
- Good entry point for understanding “what docs are first-class build outputs.”
- Check option defaults in top-level Meson files when debugging missing docs.

---

## FILE: `sources/graphics/xserver/doc/smartsched`

**Purpose**
- Design note (1999) explaining shortcomings of legacy X client scheduling and proposed “smart scheduling” improvements.

**Important symbols/configuration**
- Discusses interaction among `WaitForSomething`, `ReadRequestFromClient`, dispatch loop, and `isItTimeToYield`.
- Proposes:
  - Time-slice (time-based) scheduling instead of fixed request-count chunks.
  - Poll/select behavior changes to discover interactive clients sooner.
  - Priority adjustments: penalize CPU-hog clients, boost idle-returning clients, boost input-receiving clients.
- Mentions implementation approach using process CPU-time interval signals (~20ms granularity).

**Dependencies**
- Conceptually depends on DIX/OS scheduler internals and signal/timer facilities.
- Not executable code; serves as rationale/spec background.

**Integration role**
- Historical architecture context for scheduler behavior and tradeoffs (fairness vs throughput vs latency).

**Risks**
- Historical document may not reflect current server implementation exactly.
- Signal/timer assumptions and performance tradeoffs are platform/load sensitive.

**Study notes**
- Useful for reasoning about starvation/latency bugs and why certain scheduling heuristics exist.
- Pair with current scheduler code paths before drawing conclusions about present behavior.

