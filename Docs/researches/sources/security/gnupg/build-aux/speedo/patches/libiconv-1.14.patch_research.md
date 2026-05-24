# Research: sources/security/gnupg/build-aux/speedo/patches/libiconv-1.14.patch

Source group: `group-026429-07ef7ec02b55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/build-aux/speedo/patches/atk-1.32.0.patch`

**Purpose**
- Speedo patch script for ATK 1.32.0 (`patch -p1`) used during GnuPG’s bundled/dependency build flow.
- Main functional change is a wide API signature cleanup: `G_CONST_RETURN gchar*` replaced with `const gchar*`.
- Secondary Windows/autotools fix in `atk/Makefile.in` changes `$(srcdir)/atk.def` to `atk.def`.

**Important Symbols / Configuration**
- Affected ATK API families: `AtkAction`, `AtkDocument`, `AtkImage`, `AtkObject`, `AtkRelation`, `AtkState`, `AtkStreamableContent`, `AtkTable`, `AtkText`, `AtkUtil`.
- Function-pointer typedefs in public headers are updated in lockstep with function declarations/definitions.
- Build config tweak:
  - `-export-symbols atk.def` (instead of `$(srcdir)/atk.def`)
  - install step uses `atk.def` likewise.

**Dependencies**
- ATK/GLib type system (`gchar`, interface/class vtables, GObject patterns).
- Autotools-generated `Makefile.in` behavior, especially Win32 linker/export handling.
- Downstream code compiling against ATK headers in this patched tree.

**Integration Role**
- Keeps old ATK snapshot buildable with newer toolchains/glib headers where `G_CONST_RETURN` usage is problematic/deprecated.
- Preserves ABI intent (`const` return strings) while modernizing declarations.
- Ensures Windows module/export file resolution works in Speedo build layout.

**Risks**
- Large, cross-file API surface touch: mismatch risk if any declaration/definition pair is missed (this patch appears systematic).
- `Only in ... ~` lines indicate editor backup files existed in patch-generation environment; patch application should ignore these, but they are noise.
- `Makefile.in` edits can be fragile if upstream regenerates build files differently.

**Study Notes**
- This is mostly a compatibility/maintenance patch, not feature logic.
- Good example of “signature normalization” patches requiring synchronized edits across headers, source, and tests.
- Win32 symbol export path fixes hint Speedo builds from a staged tree where `$(srcdir)` is not reliable.

---

## `sources/security/gnupg/build-aux/speedo/patches/libiconv-1.14.patch`

**Purpose**
- Speedo patch script (`patch -p0`) for libiconv/gnulib `stdio.in.h`.
- Removes warning/alias-use enforcement around `gets` to avoid unresolved symbol failures on systems where `gets` has been removed.

**Important Symbols / Configuration**
- Deletes:
  - `_GL_CXXALIASWARN (gets);`
  - `_GL_WARN_ON_USE (gets, "...security hole...");`
- Leaves surrounding conditional/alias scaffolding intact.

**Dependencies**
- Gnulib portability macros in `srclib/stdio.in.h`.
- Toolchains/libcs with differing `gets` availability and symbol exposure.

**Integration Role**
- Build-time portability workaround for older dependency snapshot under newer libc/toolchain environments.
- Prevents test/compile/link breakage caused by strict `gets` handling in compatibility headers.

**Risks**
- Removes compile-time discouragement for `gets` usage in that header path (security signaling weakened).
- Patch is narrowly scoped but tied to exact upstream line context; may fail against drifted sources.

**Study Notes**
- This is explicitly a “build unbreak” patch, not a security improvement.
- Tradeoff: compatibility now vs preserving hard warnings for dangerous API use.

---

## `sources/security/gnupg/build-aux/speedo/patches/pango-1.29.4.patch`

**Purpose**
- Speedo patch script (`patch -p0`) for Pango `modules/basic/basic-win32.c`.
- Fixes wrong exported/module symbols so the module can be dynamically loaded by Pango.

**Important Symbols / Configuration**
- Disables module-local definition of `PANGO_MODULE_PREFIX` and forces:
  - `#undef PANGO_MODULE_PREFIX`
- Previously the file defined `_pango_basic_win32` if not already set.

**Dependencies**
- Pango module loader expectations for symbol naming/prefix.
- Windows basic engine module build/link path.

**Integration Role**
- Aligns compiled symbols with runtime loader contract in Speedo’s build environment.
- Prevents runtime “module cannot be loaded” failures due to symbol mismatch.

**Risks**
- Behavior depends on broader build defines; unsetting `PANGO_MODULE_PREFIX` assumes external/default handling is correct.
- Could be sensitive to upstream module-loader conventions across versions.

**Study Notes**
- Comment in patch explains this as a pragmatic fix where local macro logic “defeats” dynamic-module behavior.
- High value patch despite tiny diff: it addresses runtime integration, not just compile success.

---

## `sources/security/gnupg/build-aux/speedo/patches/sqlite.patch`

**Purpose**
- Speedo patch script (`patch -p0`) for SQLite build files, with guard:
  - `grep static-libgcc Makefile.am >/dev/null && exit 0`
- Adds `-static-libgcc` linker option to avoid runtime dependency on `libgcc_s_sjlj-1.dll` (noted for GCC 4.8+ on 32-bit Windows).

**Important Symbols / Configuration**
- `libsqlite3_la_LDFLAGS` changed in both `Makefile.am` and `Makefile.in`:
  - from `-no-undefined -version-info 8:6:8`
  - to `-XCClinker -static-libgcc -no-undefined -version-info 8:6:8`
- Patch is intentionally idempotent via pre-check.

**Dependencies**
- Libtool/autotools build of SQLite (`libsqlite3.la`).
- GCC runtime/linker behavior on MinGW/Win32, especially long long helper symbols like `__udivdi3`.

**Integration Role**
- Hardens produced binaries for portable Windows deployment by reducing external GCC runtime DLL requirements.
- Prevents runtime/link surprises in Speedo-produced artifacts.

**Risks**
- Static libgcc choice can increase binary size and may interact with other runtime-linking policies.
- Editing both `.am` and `.in` is practical for vendored sources but can diverge from regenerated autotools outputs.

**Study Notes**
- Clear example of toolchain-regression mitigation carried in downstream packaging.
- Guard clause indicates maintainers expect upstream may eventually include equivalent fix and want safe no-op behavior then.

