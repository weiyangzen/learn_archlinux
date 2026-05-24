# Research: sources/desktop/gtk/gdk/version/gdkversionmacros.h.in

Source group: `group-010474-e7a6c1f1b793`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/gdk/version/gdkversionmacros.h.in`

### Purpose
Template header for GDK API version-gating and deprecation policy macros. It centralizes compile-time checks that control which symbols are considered deprecated, unavailable, or allowed for a consumer build.

### Important symbols/configuration
- Include guard policy:
  - Hard error unless included through internal approved paths (`__GDK_H_INSIDE__`, `__GTK_CSS_H_INSIDE__`, `GTK_COMPILATION`, `GTK_CSS_COMPILATION`).
- Compiler-warning/deprecation macro families:
  - `GDK_DEPRECATED_MACRO`, `GDK_DEPRECATED_MACRO_FOR(f)`, `GDK_UNAVAILABLE_MACRO(maj,min)`
  - `GDK_DEPRECATED_ENUMERATOR`, `..._FOR`, `GDK_UNAVAILABLE_ENUMERATOR`
  - `GDK_DEPRECATED_TYPE`, `..._FOR`, `GDK_UNAVAILABLE_TYPE`
  - These resolve to GLib attributes/pragmas when compiler capability checks pass; otherwise become no-ops.
- Version constants insertion point:
  - `@GDK_VERSIONS@` placeholder (generated list like `GDK_VERSION_4_x` macros).
- Stable-version derivation:
  - `GDK_VERSION_CUR_STABLE` and `GDK_VERSION_PREV_STABLE` computed from `GDK_MAJOR_VERSION`/`GDK_MINOR_VERSION`, with backstop to `GDK_VERSION_4_0`.
- Consumer-tunable bounds:
  - `GDK_VERSION_MIN_REQUIRED` default = current stable.
  - `GDK_VERSION_MAX_ALLOWED` default = `MIN_REQUIRED` or current stable depending on relation to previous stable.
- Sanity checks:
  - Enforces `MAX_ALLOWED >= MIN_REQUIRED` and `MIN_REQUIRED >= GDK_VERSION_4_0`.

### Dependencies
- Direct: `<glib.h>` for `G_GNUC_CHECK_VERSION`, `G_DEPRECATED`, `G_UNAVAILABLE`, `G_ENCODE_VERSION`, `G_STRINGIFY`.
- Generated include: `<gdk/version/gdk-visibility.h>` (from build system).
- Build-time template expansion for `@GDK_VERSIONS@`.

### Integration role
Installed public header in `gtk-4.0/gdk/version`; consumed by downstream apps/libraries to get consistent API compatibility diagnostics across GDK releases.

### Risks
- Misconfigured `MIN_REQUIRED`/`MAX_ALLOWED` causes hard compile errors.
- Old compilers silently degrade diagnostic strength (macros become empty).
- Template expansion failure (`@GDK_VERSIONS@` not replaced) would break version macro availability.

### Study notes
- Key behavior is “policy by preprocessor”: warnings/errors are intentionally compile-time.
- Odd/even minor logic implies development-cycle handling (odd minors map to next stable target).

---

## FILE: `sources/desktop/gtk/gdk/version/meson.build`

### Purpose
Defines Meson `custom_target`s that generate and install version-related public headers for GDK.

### Important symbols/configuration
- `gdkversionmacros_h`:
  - Input: `gdkversionmacros.h.in`
  - Output: `gdkversionmacros.h`
  - Generator command mode: `'versions-macros'`
- `gdk_visibility_h`:
  - Output: `gdk-visibility.h`
  - Generator command mode: `'visibility-macros'` with namespace `'GDK'`
- Both install to:
  - `gtk_includedir / 'gtk-4.0/gdk/version'`
- Both tagged:
  - `install_tag: 'devel'` (comment notes this is workaround for older Meson; not needed >= 0.64.0).

### Dependencies
- Build toolchain: Meson.
- Script/tool variable: `gen_visibility_macros`.
- Uses `meson.project_version()` to parameterize generated content.

### Integration role
Bridges template headers and installed API surface: ensures generated version/visibility headers exist and are exported in the development include tree.

### Risks
- If `gen_visibility_macros` is missing or incompatible, public headers fail to generate.
- Version string or mode mismatch can produce incorrect macro sets.
- Meson-version behavior around install tags may diverge if build env assumptions change.

### Study notes
- This file is the source of truth for how `@GDK_VERSIONS@` and visibility macros are materialized, not hand-maintained in the template.

