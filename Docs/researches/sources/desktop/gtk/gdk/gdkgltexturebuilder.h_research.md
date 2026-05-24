# Research: sources/desktop/gtk/gdk/gdkgltexturebuilder.h

Source group: `group-010456-16085d77f839`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/gdk/gdkgltexturebuilder.c`
- **Purpose:** Implements `GdkGLTextureBuilder` (`GObject`) to wrap an existing GL texture (`id` + `GdkGLContext`) into a `GdkTexture` via `gdk_gl_texture_builder_build()`.
- **Important symbols/config:** Mandatory build inputs are `context`, `id`, `width`, `height`; defaults are `format = GDK_MEMORY_R8G8B8A8_PREMULTIPLIED` and `color_state = sRGB`. Optional fields: `has_mipmap`, `sync`, `update_texture`, `update_region`.
- **Dependencies:** `gdkglcontext.h`, `gdkcolorstate.h`, `gdkgltextureprivate.h`, Cairo region boxed type, GObject property system (`EXPLICIT_NOTIFY`).
- **Integration role:** Builder is the validation/ownership boundary before calling private constructor `gdk_gl_texture_new_from_builder()`.
- **Risks:** `sync` is a raw pointer (no ownership); `destroy` callback must free GL resources; incorrect `format` vs actual GL storage can break downloads/shader expectations; missing mandatory properties causes runtime guard failures.
- **Study notes:** Memory ownership is explicit: object refs for `context/update_texture`, refcounted `color_state`, referenced/destroyed `cairo_region_t`.

## FILE: `sources/desktop/gtk/gdk/gdkgltexturebuilder.h`
- **Purpose:** Internal API declaration for `GdkGLTextureBuilder`.
- **Important symbols/config:** `GDK_DECLARE_INTERNAL_TYPE`; API availability split (`4.12` base, `4.16` color-state APIs); getters/setters + `build()`.
- **Dependencies:** `gdktypes.h`; must be included via `<gdk/gdk.h>` or during GTK compilation.
- **Integration role:** Contract consumed by internal render/GL paths to construct textures from external GL handles.
- **Risks:** Internal type, not a stable external extension surface; version-gated APIs must match target GTK version.

## FILE: `sources/desktop/gtk/gdk/gdkgltextureprivate.h`
- **Purpose:** Private bridge API for `GdkGLTexture` creation/introspection.
- **Important symbols/config:** `gdk_gl_texture_new_from_builder()`, plus getters for context/id/mipmap/sync.
- **Dependencies:** `gdkgltexture.h`, `gdkgltexturebuilder.h`, `gdktextureprivate.h`.
- **Integration role:** Connects builder output to concrete `GdkGLTexture` implementation internals.
- **Risks:** Tight internal coupling; misuse outside intended module boundaries can break with internal refactors.

## FILE: `sources/desktop/gtk/gdk/gdkglversionprivate.h`
- **Purpose:** Defines supported/minimum GL/EGL versions and comparison helpers.
- **Important symbols/config:** `GDK_EGL_MIN_VERSION_*` (1.4), `GDK_GL_MIN_GL_VERSION` (3.3), `GDK_GL_MIN_GLES_VERSION` (3.0), static version arrays terminated by `{0,0}`, inline compare helpers.
- **Dependencies:** `gdkenums.h` (`GdkGLAPI`), plus `gdk_gl_version_init_epoxy()` implemented in `gdkglcontext.c`.
- **Integration role:** Central version policy and utility logic for GL context negotiation.
- **Risks:** `GDK_GL_VERSION_STRING(str)` parses fixed char positions (`str[0]`, `str[2]`), so it assumes simple `M.m` formatting.

## FILE: `sources/desktop/gtk/gdk/gdkhsla.c`
- **Purpose:** Internal color math: RGBA↔HSLA conversion and HSLA shading.
- **Important symbols/config:** `_gdk_hsla_init_from_rgba`, `_gdk_rgba_init_from_hsla`, `_gdk_hsla_shade`; uses `fmodf`, `CLAMP`.
- **Dependencies:** `gdkhslaprivate.h`, `<math.h>`.
- **Integration role:** Shared utility for theme/color transformations in GDK/GTK internals.
- **Risks:** Float comparisons and branch-heavy math can have edge precision behavior; shading scales saturation/lightness linearly (not perceptual color-space aware).

## FILE: `sources/desktop/gtk/gdk/gdkhslaprivate.h`
- **Purpose:** Private declaration of `GdkHSLA` struct and conversion/shading APIs.
- **Important symbols/config:** `GdkHSLA { hue, saturation, lightness, alpha }`; function prototypes for conversion and shading.
- **Dependencies:** `gdk/gdkrgba.h`.
- **Integration role:** Internal ABI for modules needing HSLA operations.
- **Risks:** Private header; layout/function contracts are internal and may change.

## FILE: `sources/desktop/gtk/gdk/gdkkeys.c`
- **Purpose:** Core key handling implementation: `GdkKeymap` base object, key lookup/caching, keyval name conversion, and case conversion utilities.
- **Important symbols/config:**  
  - `GdkKeymap` property: `display` (construct-only).  
  - Signals: `direction-changed`, `keys-changed`, `state-changed`.  
  - Cache design: `cached_keys` + hash table packing `(offset << 8) | len`, with slot 0 reserved as sentinel.  
  - Utility APIs: `gdk_keyval_name/from_name`, `gdk_keyval_convert_case`, upper/lower helpers.
- **Dependencies:** `gdkkeysyms.h`, `keynamesprivate.h` (sorted tables for `bsearch`), GLib containers, backend virtual methods from `GdkKeymapClass`.
- **Integration role:** Frontend-independent keymap layer; backends provide virtual implementations while this file provides common API, caching, and symbolic conversions.
- **Risks:**  
  - `_gdk_keyval_name()` uses static buffer (not thread-safe for concurrent callers).  
  - Cached len is asserted `<=255`; unusual mappings could violate assumption.  
  - `gdk_keyval_convert_case()` manually maps selected script blocks; coverage is intentionally partial outside handled ranges.

## FILE: `sources/desktop/gtk/gdk/gdkkeys.h`
- **Purpose:** Public key symbol helper API declarations.
- **Important symbols/config:** name conversion, case conversion, Unicode-keyval conversion entry points (`gdk_keyval_to_unicode`, `gdk_unicode_to_keyval`).
- **Dependencies:** `gdktypes.h`; guarded include policy via `<gdk/gdk.h>`.
- **Integration role:** Public interface used by applications and internal code for key symbol normalization/inspection.
- **Risks:** Consumers may assume full locale/script case semantics, but behavior depends on underlying conversion logic.

## FILE: `sources/desktop/gtk/gdk/gdkkeysprivate.h`
- **Purpose:** Private definition of `GdkKeymap` type/class and backend virtual function contract.
- **Important symbols/config:** class vfuncs for direction, lock states, keyval/keycode mapping, translation, modifier/layout introspection; cache fields documented with encoding rationale.
- **Dependencies:** `gdkkeys.h`, `gdkenums.h`, `PangoDirection`, GLib container types.
- **Integration role:** Backend extension point (X11/Wayland/etc.) for keyboard mapping behavior.
- **Risks:** Uses legacy-style GObject macros and private ABI; backend implementations must honor cache/signal semantics.

## FILE: `sources/desktop/gtk/gdk/gdkkeysyms.h`
- **Purpose:** Auto-generated macro table mapping symbolic key names (`GDK_KEY_*`) to numeric keyvals.
- **Important symbols/config:** Massive constant set including aliases (same value under multiple names); generated from Xorg `keysymdef.h` and `XF86keysym.h` via documented script.
- **Dependencies:** `glib.h`; generation pipeline external to this file.
- **Integration role:** Canonical constant source for key handling APIs (`gdk_keyval_*`, keymap translation, accelerators).
- **Risks:** Manual edits will be overwritten; alias duplicates can mislead naive reverse lookups; file size affects readability/navigation rather than runtime logic.

