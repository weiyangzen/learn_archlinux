# Research: sources/desktop/gnome-shell/src/st/st-image-content-private.h

Source group: `group-010307-ccfe71e97847`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/src/st/st-icon-theme.c`
- **Purpose**: Implements the full icon-theme engine (`StIconTheme`/`StIconInfo`): theme discovery, lookup by name/GIcon, size/scale matching, fallback handling, pixbuf loading, symbolic recoloring, async loading, and cache invalidation.
- **Important symbols/config**:
  - Theme constants: `DEFAULT_ICON_THEME` (`Adwaita`), `FALLBACK_ICON_THEME` (`hicolor`), built-in `builtin_hicolor_index`.
  - Lookup flags handling: SVG allow/force/no-SVG, symbolic/regular forcing, LTR/RTL suffixing, generic fallback.
  - Caches: `info_cache` keyed by `IconInfoKey`, LRU list (`INFO_CACHE_LRU_SIZE`), per-theme dir mtimes for rescan, per-icon symbolic recolor cache.
  - Change signaling: `changed` signal + idle coalescing (`queue_theme_changed()`).
- **Dependencies**:
  - GLib/GObject/GIO (`GFile`, `GLoadableIcon`, `GTask`, hash/list/keyfile utilities).
  - GdkPixbuf for decoding/scaling.
  - `st-icon-cache` for prebuilt icon directory caches.
  - `st-settings` for `gtk-icon-theme` and runtime updates.
  - `st-icon-colors`/`CoglColor` for symbolic recoloring.
- **Integration role**:
  - Core backend used by icon consumers (via `StTextureCache`/`StIcon` path) to resolve themed icons reliably across DPI scales and themes/resources.
  - Bridges filesystem themes, GResource icons, and raw `GIcon` variants (themed/file/loadable/emblemed/pixbuf).
- **Risks**:
  - Large, stateful cache logic + async duplication/copy-back is correctness-sensitive.
  - Recoloring symbolic SVG by wrapping base64 XML is complex and fragile if SVGs are malformed/unusual.
  - Heavy directory/resource scans and periodic `stat()` rescans can be costly on slow storage if cache files are absent.
- **Study notes**:
  - Trace flow: `st_icon_theme_lookup_*` → `choose_icon()` → `real_choose_icon()` → `theme_lookup_icon()`.
  - For rendering path: `st_icon_info_load_*` + `icon_info_ensure_scale_and_pixbuf()`.
  - For invalidation semantics: `update_current_theme()`, `do_theme_change()`, `ensure_valid_themes()`, `rescan_themes()`.

## `sources/desktop/gnome-shell/src/st/st-icon-theme.h`
- **Purpose**: Public API and types for icon theme lookup/loading (`StIconTheme`) and icon handles (`StIconInfo`).
- **Important symbols/config**:
  - `StIconLookupFlags` bitmask defines lookup behavior (SVG policy, generic fallback, force size, symbolic/regular preference, direction variants).
  - Error domain/codes: `ST_ICON_THEME_ERROR`, `StIconThemeError`.
  - Sync/async loading APIs for normal and symbolic icons.
- **Dependencies**:
  - `gdk-pixbuf`, `gio` async patterns, `st-icon-colors`.
- **Integration role**:
  - Contract used by higher-level UI/rendering code to resolve and load icons with theme consistency.
- **Risks**:
  - Flag combinations must be validated by callers (code guards invalid SVG-force/no-SVG combos).
- **Study notes**:
  - Compare `lookup_*` (metadata) vs `load_*` (actual pixbuf decode/scale).
  - `lookup_by_gicon_for_scale()` is key for high-DPI correctness.

## `sources/desktop/gnome-shell/src/st/st-icon.c`
- **Purpose**: `StIcon` widget implementation (styled icon actor) that loads icon content, tracks symbolic state, handles fallback icons, and paints optional icon shadow.
- **Important symbols/config**:
  - Properties: `gicon`, `fallback-gicon`, `icon-name`, `icon-size`, `fallback-icon-name`, read-only `is-symbolic`.
  - Size policy: explicit size (`prop_icon_size`) vs themed size (`icon-size` CSS) vs `DEFAULT_ICON_SIZE`.
  - Live updates on `icon-theme-changed`, style changes, resource-scale changes.
- **Dependencies**:
  - `StWidget`, `StTextureCache`, `StThemeContext`, `StImageContent` private symbolic marker, shadow helpers from `st-private`.
- **Integration role**:
  - Main UI-level icon actor that bridges theming/rendering stack to visible Clutter actors.
- **Risks**:
  - Asynchronous texture readiness is opacity-driven (`notify::opacity`) and can be timing-sensitive.
  - Symbolic detection depends on `StImageContent` metadata on actor content.
- **Study notes**:
  - Follow `st_icon_update()` lifecycle: choose gicon/fallback/default, stage pending texture, then `st_icon_finish_update()`.
  - Shadow pipeline invalidation points: style changes, content changes, resource scale changes.

## `sources/desktop/gnome-shell/src/st/st-icon.h`
- **Purpose**: Public `StIcon` widget API.
- **Important symbols/config**:
  - GObject type declaration and getters/setters for primary/fallback icons, names, size, symbolic-state query.
- **Dependencies**:
  - `StWidget`, `GIcon`, Clutter actor types.
- **Integration role**:
  - External-facing interface for shell UI code to display themed icons.
- **Risks**:
  - API is thin; correctness depends on `st-icon.c` behavior and texture cache path.
- **Study notes**:
  - Use icon-name convenience setters when working with themed icon names.

## `sources/desktop/gnome-shell/src/st/st-image-content-private.h`
- **Purpose**: Private extension API for `StImageContent` symbolic metadata.
- **Important symbols/config**:
  - `st_image_content_set_is_symbolic()`, `st_image_content_get_is_symbolic()`.
- **Dependencies**:
  - Internal `StImageContent` type.
- **Integration role**:
  - Lets icon pipeline tag content as symbolic so `StIcon` can expose `is-symbolic`.
- **Risks**:
  - Private contract; external misuse should be avoided.
- **Study notes**:
  - This metadata is orthogonal to pixel data itself.

## `sources/desktop/gnome-shell/src/st/st-image-content.c`
- **Purpose**: `StImageContent` implementation: Clutter content for textures with preferred size, plus `GIcon`/`GLoadableIcon` interfaces for serialization/loading.
- **Important symbols/config**:
  - Backing storage: `CoglTexture *texture`, preferred `width/height`, `is_symbolic` flag.
  - Supports `st_image_content_set_data()` and `st_image_content_set_bytes()`.
  - Implements `ClutterContent` paint + preferred size callbacks.
- **Dependencies**:
  - Clutter, Cogl, GdkPixbuf, GIO async (`GTask`), internal helpers.
- **Integration role**:
  - Shared content object used by texture/icon machinery; can be treated like a `GIcon` source.
- **Risks**:
  - **Potential bug**: `pixbuf_from_image()` sets `height = cogl_texture_get_width(texture)` (likely intended `get_height`), which can corrupt exported pixbuf geometry for non-square textures.
  - `hash/equal` use direct pointer identity, so logical image equivalence is not content-based.
- **Study notes**:
  - `GLoadableIcon` support is implemented by converting texture→pixbuf→delegating to pixbuf’s load path.

## `sources/desktop/gnome-shell/src/st/st-image-content.h`
- **Purpose**: Public API for `StImageContent`.
- **Important symbols/config**:
  - Creation with preferred size, preferred dimension setters/getters, texture upload APIs (`set_data`, `set_bytes`), and texture getter.
- **Dependencies**:
  - Clutter/Cogl types.
- **Integration role**:
  - Used by components that need explicit texture-backed content with scaling-aware preferred size.
- **Risks**:
  - Callers must provide consistent pixel format/stride/size.
- **Study notes**:
  - `get_texture()` returns internal pointer; caller mutating texture must trigger invalidation externally.

## `sources/desktop/gnome-shell/src/st/st-label.c`
- **Purpose**: `StLabel` widget built around internal `ClutterText`, with theming, text-shadow painting, layout integration, and accessibility name wiring.
- **Important symbols/config**:
  - Properties: read-only `clutter-text`, read/write `text`.
  - Style application via `_st_set_text_from_style()`.
  - Shadow rendering via pipeline cache keyed by rendered size and invalidated on relevant text/style changes.
- **Dependencies**:
  - Clutter/Pango, `StWidget` theme node APIs, `st-private` shadow/text helpers, ATK accessible classes.
- **Integration role**:
  - Standard text display widget in ST toolkit with CSS-consistent typography and shadow behavior.
- **Risks**:
  - Shadow pipeline caching must be invalidated correctly; code handles many text property notifications explicitly.
- **Study notes**:
  - Accessibility fallback name comes from label text unless hidden style class is present.

## `sources/desktop/gnome-shell/src/st/st-label.h`
- **Purpose**: Public API for `StLabel`.
- **Important symbols/config**:
  - Constructor, text getter/setter, access to internal `ClutterText`.
- **Dependencies**:
  - `StWidget`, Clutter types.
- **Integration role**:
  - External interface for simple text widgets that still allow low-level `ClutterText` customization.
- **Risks**:
  - Direct `ClutterText` mutation can bypass higher-level assumptions if used carelessly.
- **Study notes**:
  - API design intentionally exposes internals for advanced text control.

## `sources/desktop/gnome-shell/src/st/st-password-entry.c`
- **Purpose**: `StPasswordEntry` subclass of `StEntry` adding password masking toggle and peek icon behavior.
- **Important symbols/config**:
  - Properties: `password-visible`, `show-peek-icon`.
  - Uses `BLACK_CIRCLE` as mask char.
  - Honors setting `disable-show-password` from `StSettings`.
- **Dependencies**:
  - `StEntry`, `StIcon`, `StSettings`, Clutter input-purpose/hints.
- **Integration role**:
  - Reusable password input control with policy-aware reveal behavior and icon state sync.
- **Risks**:
  - Visibility state and actual mask char are synchronized both ways; logic relies on `notify::password-char` callback for external changes.
- **Study notes**:
  - When policy locks reveal off, code forces masked state and hides peek icon effectively.

## `sources/desktop/gnome-shell/src/st/st-password-entry.h`
- **Purpose**: Public API for `StPasswordEntry`.
- **Important symbols/config**:
  - Constructor and getters/setters for password visibility and peek-icon visibility.
- **Dependencies**:
  - `StEntry`.
- **Integration role**:
  - Exposes password-specific behavior while keeping entry base API.
- **Risks**:
  - `get_show_peek_icon()` is policy-filtered (setting may force false regardless of local property).
- **Study notes**:
  - Distinguish “desired” show state vs effective show state under lockdown.

## `sources/desktop/gnome-shell/src/st/st-private.c`
- **Purpose**: Internal utility implementations shared across ST: sizing helpers, text-style application, texture/shadow pipeline creation, CPU blur utilities, and shadow painting.
- **Important symbols/config**:
  - `_st_actor_get_preferred_width/height` adjust requests under fill constraints.
  - `_st_set_text_from_style` maps theme node CSS-like text properties to `ClutterText`/Pango attrs.
  - Shadow stack: `_st_create_shadow_pipeline*`, `_st_create_shadow_cairo_pattern`, `_st_paint_shadow_with_opacity`.
- **Dependencies**:
  - Clutter/Pango/Cogl/Cairo, ST theme/shadow abstractions, `StImageContent`.
- **Integration role**:
  - Foundational rendering/theming helpers used by widgets like `StIcon` and `StLabel`.
- **Risks**:
  - Shadow rendering path is complex with multiple fallbacks (direct texture vs offscreen actor paint), scaling transforms, and blur kernels.
  - CPU blur (`blur_pixels`) can be expensive for large surfaces/high blur.
- **Study notes**:
  - Two shadow implementations coexist: GPU pipeline path and Cairo pattern path for different rendering contexts.

## `sources/desktop/gnome-shell/src/st/st-private.h`
- **Purpose**: Internal declarations/macros for shared ST helpers.
- **Important symbols/config**:
  - Param-spec flag macros (`ST_PARAM_*`), utility APIs for sizing, text style, texture and shadow pipeline/cairo helpers.
- **Dependencies**:
  - `st-widget`, `st-bin`, `st-shadow`, Cairo/GLib/Clutter-related types.
- **Integration role**:
  - Central private header consumed broadly by ST implementation files.
- **Risks**:
  - Private API stability is internal-only; changes can have wide cross-file impact.
- **Study notes**:
  - Good anchor file for understanding cross-cutting ST rendering utilities.

