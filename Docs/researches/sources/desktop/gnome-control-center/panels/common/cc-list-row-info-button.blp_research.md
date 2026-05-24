# Research: sources/desktop/gnome-control-center/panels/common/cc-list-row-info-button.blp

Source group: `group-010032-5016c7440009`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-control-center/panels/common/bullet-symbolic.svg`
- **Purpose:** Tiny symbolic bullet asset (14×14) for list-like UI elements.
- **Key symbols/config:** Single `<path>` circle translated into viewbox; hardcoded `#bebebe` fill.
- **Dependencies/integration:** Loaded as a themed/static UI resource.
- **Risks/study notes:** Fixed color may not adapt to theme contrast/accessibility modes.

### `sources/desktop/gnome-control-center/panels/common/cc-common-language.c`
- **Purpose:** Language/locale utility layer for language pickers and locale model population.
- **Key symbols/config:** `iter_for_language()`, `cc_common_language_has_font()`, `cc_common_language_get_current_language()`, `cc_common_language_add_user_languages()`, curated initial locales list.
- **Dependencies/integration:** GTK list models, `libgnome-desktop` locale helpers, Fontconfig, AccountsService over D-Bus (`cc_object_storage_create_dbus_proxy_sync`).
- **Risks/study notes:** Synchronous D-Bus/font queries on UI path; UTF-8 assumptions; normalized locale reconstruction may be brittle for unusual locale forms.

### `sources/desktop/gnome-control-center/panels/common/cc-common-language.h`
- **Purpose:** Public API/column contract for common language helpers.
- **Key symbols/config:** Column enum (`LOCALE_COL`, `DISPLAY_LOCALE_COL`, etc.) and helper declarations.
- **Dependencies/integration:** Consumers must use matching `GtkTreeModel` column layout.
- **Risks/study notes:** Column order is ABI-like within module; changes require coordinated updates.

### `sources/desktop/gnome-control-center/panels/common/cc-content-row.blp`
- **Purpose:** Blueprint template for a rich preferences row with title/subtitle + prefix/suffix/content slots.
- **Key symbols/config:** Named boxes (`prefixes`, `suffixes`, `contents`), accessibility `labelled-by`/`described-by`, visibility bindings for empty labels.
- **Dependencies/integration:** Backing class `CcContentRow` expects these template child IDs.
- **Risks/study notes:** Layout/accessibility behavior is tightly coupled to C implementation and buildable child routing.

### `sources/desktop/gnome-control-center/panels/common/cc-content-row.c`
- **Purpose:** Core reusable row widget used by multiple custom row types.
- **Key symbols/config:** Properties (`subtitle`, `activatable-widget`, `title-lines`, `subtitle-lines`, `subtitle-selectable`), signal `activated`, buildable child types (`prefix`/`suffix`/`content`), accessibility relation syncing.
- **Dependencies/integration:** `AdwPreferencesRow`, GTK Buildable, listbox row activation events.
- **Risks/study notes:** `cc_content_row_new()` returns `ADW_TYPE_ACTION_ROW` (likely inconsistent with class intent); widget-tree parent signaling and a11y relations need careful lifecycle handling.

### `sources/desktop/gnome-control-center/panels/common/cc-content-row.h`
- **Purpose:** Public type/API for `CcContentRow`.
- **Key symbols/config:** Derivable class with virtual `activate`; add/remove child and subtitle/activatable APIs.
- **Dependencies/integration:** Extended by `CcIllustratedRow` and `CcSplitRow`.
- **Risks/study notes:** External subclasses must preserve activation semantics and template expectations.

### `sources/desktop/gnome-control-center/panels/common/cc-duration-editor.blp`
- **Purpose:** Thin template wrapper configuring `CcTimelikeEditor` for duration mode.
- **Key symbols/config:** `mode: duration`, `minute-increment: 15`, `time-changed` callback wiring.
- **Dependencies/integration:** Requires `CcTimelikeEditor` behavior for duration editing.
- **Risks/study notes:** Duration UX granularity fixed at 15-minute steps for button changes.

### `sources/desktop/gnome-control-center/panels/common/cc-duration-editor.c`
- **Purpose:** Duration widget API in minutes with min/max clamping.
- **Key symbols/config:** Properties `duration`, `minimum`, `maximum`; clamping in setter and `editor_time_changed_cb()`.
- **Dependencies/integration:** Uses embedded `CcTimelikeEditor` hours/minutes as backing state.
- **Risks/study notes:** Range clamping can trigger extra notifications; practical range may still be bounded by timelike editor capabilities.

### `sources/desktop/gnome-control-center/panels/common/cc-duration-editor.h`
- **Purpose:** Public API for minute-based duration editor.
- **Key symbols/config:** Constructor plus get/set for duration/minimum/maximum.
- **Dependencies/integration:** Used by `CcDurationRow`.
- **Risks/study notes:** Callers should treat values as minutes and rely on internal clamping.

### `sources/desktop/gnome-control-center/panels/common/cc-duration-row.blp`
- **Purpose:** Action row UI that displays current duration and opens an inline popover editor.
- **Key symbols/config:** `Label current`, dropdown arrow, `Popover` containing `CcDurationEditor`.
- **Dependencies/integration:** Callbacks sync row state with editor state.
- **Risks/study notes:** Popover/editor IDs are required by C bindings.

### `sources/desktop/gnome-control-center/panels/common/cc-duration-row.c`
- **Purpose:** Higher-level row wrapper around `CcDurationEditor` for settings lists.
- **Key symbols/config:** Row properties mirror editor (`duration`, `minimum`, `maximum`); `update_current_label()` via `cc_util_time_to_string_text()`.
- **Dependencies/integration:** `AdwActionRow`, `GtkPopover`, duration editor.
- **Risks/study notes:** Potential duplicate notify paths (direct set + editor notify); popover presentation tied to size allocation.

### `sources/desktop/gnome-control-center/panels/common/cc-duration-row.h`
- **Purpose:** Public `AdwActionRow`-style duration selector API.
- **Key symbols/config:** Constructor + duration/min/max accessors.
- **Dependencies/integration:** Embeddable in preference groups.
- **Risks/study notes:** Consumers should observe property notifications rather than internal editor signals.

### `sources/desktop/gnome-control-center/panels/common/cc-hostname-entry.c`
- **Purpose:** Hostname editing entry row with delayed apply.
- **Key symbols/config:** 1-second timeout before `cc_hostname_set_hostname()`, Polkit check for `org.freedesktop.hostname1.set-static-hostname`, apply button enabled.
- **Dependencies/integration:** `CcHostname` singleton, Polkit permission API, Adwaita entry row.
- **Risks/study notes:** Uses sync permission construction; pending change flushes on dispose; no live external hostname change tracking.

### `sources/desktop/gnome-control-center/panels/common/cc-hostname-entry.h`
- **Purpose:** Public type for hostname entry row widget.
- **Key symbols/config:** Final type declaration and constructor.
- **Dependencies/integration:** Used by host/device identity panels.
- **Risks/study notes:** Authorization behavior is internal; caller only gets widget-level API.

### `sources/desktop/gnome-control-center/panels/common/cc-hostname.c`
- **Purpose:** D-Bus-backed hostname service wrapper.
- **Key symbols/config:** Proxy to `org.freedesktop.hostname1`; getters for `PrettyHostname`, `StaticHostname`, `Hostname`, chassis; setter calls `SetPrettyHostname` + `SetStaticHostname`.
- **Dependencies/integration:** System bus, hostname helper conversion (`pretty_hostname_to_static`), object storage singleton.
- **Risks/study notes:** Synchronous D-Bus calls may block UI; proxy failure paths return empty/NULL strings depending call site.

### `sources/desktop/gnome-control-center/panels/common/cc-hostname.h`
- **Purpose:** Public hostname service API.
- **Key symbols/config:** Singleton accessor, hostname getters/setter, generic property getter, chassis helpers.
- **Dependencies/integration:** Panels call this instead of direct D-Bus.
- **Risks/study notes:** Generic property getter exposes raw string-based property access.

### `sources/desktop/gnome-control-center/panels/common/cc-illustrated-row.blp`
- **Purpose:** Content row variant with optional illustration/media preview area.
- **Key symbols/config:** `picture_box` as `[content]`, `CcMaskPaintable` with `follow-accent`, hover motion controllers.
- **Dependencies/integration:** Built on `CcContentRow`.
- **Risks/study notes:** Presentation depends on mask paintable resource compatibility.

### `sources/desktop/gnome-control-center/panels/common/cc-illustrated-row.c`
- **Purpose:** Adds `resource` property and hover media playback behavior.
- **Key symbols/config:** `cc_illustrated_row_set_resource()`, hover enter/leave handlers controlling `GtkMediaStream`.
- **Dependencies/integration:** `CcMaskPaintable`, texture utils for scale-aware resource loading.
- **Risks/study notes:** Resource changes are immediate; callers should pass valid resource paths or empty string.

### `sources/desktop/gnome-control-center/panels/common/cc-illustrated-row.h`
- **Purpose:** Public API for illustrated content row.
- **Key symbols/config:** Final type + `set_resource`.
- **Dependencies/integration:** Specialized UX rows with static/animated media.
- **Risks/study notes:** No explicit getter in header; resource state mostly write-oriented.

### `sources/desktop/gnome-control-center/panels/common/cc-language-chooser.blp`
- **Purpose:** Full language selection dialog UI.
- **Key symbols/config:** Toolbar with Cancel/Select, search bar/entry, listbox with “More…” sentinel row.
- **Dependencies/integration:** Expects custom `CcLanguageRow` rows in list.
- **Risks/study notes:** Selection enablement logic is implemented in C, not declarative.

### `sources/desktop/gnome-control-center/panels/common/cc-language-chooser.c`
- **Purpose:** Behavior for language browsing/filtering/selecting.
- **Key symbols/config:** `add_all_languages()`, `language_visible()`, `sort_languages()`, `show_more()`, `set_locale_id()`, signal `language-selected`.
- **Dependencies/integration:** `libgnome-desktop` locale list, font-availability filter, `CcLanguageRow`, common language helpers, normalization util.
- **Risks/study notes:** Eager loading all locales can be heavy; filtering uses space-split casefold/unaccent but simple substring matching only.

### `sources/desktop/gnome-control-center/panels/common/cc-language-chooser.h`
- **Purpose:** Public language chooser dialog API.
- **Key symbols/config:** Constructor, clear filter, get/set selected locale.
- **Dependencies/integration:** Panels embed dialog and handle `language-selected` signal.
- **Risks/study notes:** `get_language()` returns internal pointer; treat as borrowed string.

### `sources/desktop/gnome-control-center/panels/common/cc-language-row.blp`
- **Purpose:** Row presentation of language + country + checkmark.
- **Key symbols/config:** `language_label`, `country_label`, hidden `check_image`.
- **Dependencies/integration:** Used inside chooser listbox.
- **Risks/study notes:** Long names rely on ellipsization.

### `sources/desktop/gnome-control-center/panels/common/cc-language-row.c`
- **Purpose:** Locale-derived row model/view object.
- **Key symbols/config:** Locale parsing, localized/non-localized language/country fields, extra-flag marker, checked indicator toggling.
- **Dependencies/integration:** `libgnome-desktop` language/country/modifier translators.
- **Risks/study notes:** Modifier labels append with em dash formatting; missing country code yields NULL country labels.

### `sources/desktop/gnome-control-center/panels/common/cc-language-row.h`
- **Purpose:** Public row API for locale and display data access.
- **Key symbols/config:** Constructor + getters + check/extra setters.
- **Dependencies/integration:** Consumed by chooser filtering/sorting.
- **Risks/study notes:** API exposes borrowed string pointers from row-owned state.

### `sources/desktop/gnome-control-center/panels/common/cc-list-row-info-button.blp`
- **Purpose:** Small “More Information” menu button with popover text.
- **Key symbols/config:** `MenuButton` with info icon, embedded popover label, show callback.
- **Dependencies/integration:** Composable suffix widget in rows.
- **Risks/study notes:** Popover width readability capped by label `max-width-chars`.

### `sources/desktop/gnome-control-center/panels/common/cc-list-row-info-button.c`
- **Purpose:** Backing widget with `text` property and accessibility announcement.
- **Key symbols/config:** `PROP_TEXT`, `popover_show_cb()` calls `gtk_accessible_announce`.
- **Dependencies/integration:** Template resource registration and widget bindings.
- **Risks/study notes:** Text defaults to empty string in setter helper; announcement quality depends on concise caller-provided text.

### `sources/desktop/gnome-control-center/panels/common/cc-list-row-info-button.h`
- **Purpose:** Public API for info button widget.
- **Key symbols/config:** Final type and `set_text()` setter.
- **Dependencies/integration:** Attach to rows needing explanatory popovers.
- **Risks/study notes:** No explicit getter helper beyond generic property access.

### `sources/desktop/gnome-control-center/panels/common/cc-list-row.blp`
- **Purpose:** Action row with secondary text and optional navigation arrow.
- **Key symbols/config:** `secondary_label` suffix, `arrow` visibility bound to `show-arrow`, sensitivity callback.
- **Dependencies/integration:** Backed by `CcListRow`.
- **Risks/study notes:** Secondary label selectability inverts with activatable state.

### `sources/desktop/gnome-control-center/panels/common/cc-list-row.c`
- **Purpose:** Reusable row abstraction with secondary label and arrow behavior.
- **Key symbols/config:** Properties `secondary-label`, `show-arrow`; a11y description augmentation; sensitivity-driven arrow dimming.
- **Dependencies/integration:** `AdwActionRow`, template from common resources.
- **Risks/study notes:** Accessibility relation logic depends on libadwaita internal widget tree traversal (explicit FIXME).

### `sources/desktop/gnome-control-center/panels/common/cc-list-row.h`
- **Purpose:** Public API for list row helpers.
- **Key symbols/config:** `set_show_arrow`, `set_secondary_label`, `set_secondary_markup`.
- **Dependencies/integration:** Used across settings panels for consistent row style.
- **Risks/study notes:** Markup setter requires trusted/escaped content.

### `sources/desktop/gnome-control-center/panels/common/cc-mask-paintable.c`
- **Purpose:** Paintable wrapper that masks source content and fills with configurable/accent color.
- **Key symbols/config:** `paintable`, `rgba`, `follow-accent` properties; snapshot masking; scale-aware resource loading; webm luminance-mode workaround.
- **Dependencies/integration:** Adwaita accent color API, texture utils/scaler, GTK media streams.
- **Risks/study notes:** Lifecycle complexity (weak parent pointer + signal churn); strict non-null checks in `set_paintable()` can warn if misused.

### `sources/desktop/gnome-control-center/panels/common/cc-mask-paintable.h`
- **Purpose:** Public API for masked/accent-following paintables.
- **Key symbols/config:** get/set paintable/color/follow-accent and `set_resource_scaled()`.
- **Dependencies/integration:** Consumed by illustrated/split rows.
- **Risks/study notes:** Caller must provide valid parent widget for scale-aware resource mode.

### `sources/desktop/gnome-control-center/panels/common/cc-number-row.c`
- **Purpose:** Numeric combo-row framework (`CcNumberObject` + `CcNumberRow`) with sorting, string mapping, and optional GSettings binding.
- **Key symbols/config:** Value/order/string model, value-type and sort-type construct props, variant-based bulk values, special-value insertion, bind/unbind settings logic.
- **Dependencies/integration:** `AdwComboRow`, `GListStore`, `GSettings`, `cc_util_time_to_string_text()`, generated enums type.
- **Risks/study notes:** Integer subtraction in comparator can overflow for extreme values; settings binding assumes key types uint/int/enum only.

### `sources/desktop/gnome-control-center/panels/common/cc-number-row.h`
- **Purpose:** Public enums and API for number objects/rows.
- **Key symbols/config:** `CcNumberOrder`, `CcNumberValueType`, `CcNumberSortType`, constructors/add/get/bind methods.
- **Dependencies/integration:** Used for settings rows with discrete numeric choices.
- **Risks/study notes:** `CC_NUMBER_VALUE_CUSTOM` requires caller-provided expression on row.

### `sources/desktop/gnome-control-center/panels/common/cc-permission-infobar.blp`
- **Purpose:** Permission status banner UI with unlock action.
- **Key symbols/config:** `AdwBanner` title/button and callback binding.
- **Dependencies/integration:** Backed by runtime `GPermission`.
- **Risks/study notes:** Text defaults to lock-error framing; logic updates in C.

### `sources/desktop/gnome-control-center/panels/common/cc-permission-infobar.c`
- **Purpose:** Handles permission acquire/release flows and banner state.
- **Key symbols/config:** `on_permission_changed()`, async `g_permission_acquire_async()` / `release_async()`, cancellable guards.
- **Dependencies/integration:** `GPermission` implementations (typically polkit-backed).
- **Risks/study notes:** `set_permission()` stores pointer without clear ref/disconnect management for replacement/lifetime edge cases.

### `sources/desktop/gnome-control-center/panels/common/cc-permission-infobar.h`
- **Purpose:** Public API for permission infobar widget.
- **Key symbols/config:** Final type and `set_permission()`.
- **Dependencies/integration:** Panels call this to wire existing permission objects.
- **Risks/study notes:** No getter/clear API; replacement semantics rely on caller discipline.

### `sources/desktop/gnome-control-center/panels/common/cc-scaler.c`
- **Purpose:** Generic paintable scaler copied/adapted from GTK internals.
- **Key symbols/config:** Implements `GdkPaintable` by inverse scaling in snapshot and adjusted intrinsic size.
- **Dependencies/integration:** Used by texture utils for scalable resource rendering at device scale.
- **Risks/study notes:** Tracks child paintable invalidation manually; assumes positive scale.

### `sources/desktop/gnome-control-center/panels/common/cc-scaler.h`
- **Purpose:** Public constructor/type for scaler paintable.
- **Key symbols/config:** `cc_scaler_new(GdkPaintable*, double)`.
- **Dependencies/integration:** Internal helper-level API.
- **Risks/study notes:** Scale <= 0 rejected at runtime.

### `sources/desktop/gnome-control-center/panels/common/cc-split-row.blp`
- **Purpose:** Two-option illustrated “radio” row template.
- **Key symbols/config:** Default/alternative option boxes, mask paintables, gesture/motion handlers, title/subtitle bindings, compact-ready structure.
- **Dependencies/integration:** Extends `CcContentRow`.
- **Risks/study notes:** Assumes keyboard/mouse interaction semantics implemented in C; accessibility roles set in template.

### `sources/desktop/gnome-control-center/panels/common/cc-split-row.c`
- **Purpose:** Runtime behavior for two mutually exclusive illustrated options.
- **Key symbols/config:** Properties for selected option, compact layout, resources and option texts; focus handling; click selection; checked-state and accessibility updates.
- **Dependencies/integration:** `CcMaskPaintable`, `CcContentRow`, gesture controllers.
- **Risks/study notes:** Public setters mostly notify unconditionally; focus logic is LTR/RTL-aware for left/right but tightly tailored to current template.

### `sources/desktop/gnome-control-center/panels/common/cc-split-row.h`
- **Purpose:** Public API for split-row configuration and state.
- **Key symbols/config:** resource/title/subtitle setters/getters, `use-default`, `compact`.
- **Dependencies/integration:** Used by panels needing side-by-side option comparison.
- **Risks/study notes:** Property consistency depends on paired UI/template bindings.

### `sources/desktop/gnome-control-center/panels/common/cc-texture-utils.c`
- **Purpose:** Scale-aware resource-to-paintable loader utility.
- **Key symbols/config:** Pixbuf loader `size-prepared` hook for scalable formats; wraps textures in `CcScaler` when needed.
- **Dependencies/integration:** `GResource`, `GdkPixbufLoader`, `GdkTexture`, `CcScaler`.
- **Risks/study notes:** Returns `NULL` on load failure with no propagated error detail.

### `sources/desktop/gnome-control-center/panels/common/cc-texture-utils.h`
- **Purpose:** Public declaration for scaled resource texture loading.
- **Key symbols/config:** `cc_texture_new_from_resource_scaled()`.
- **Dependencies/integration:** Called by mask/illustration codepaths.
- **Risks/study notes:** Caller must handle `NULL` result.

### `sources/desktop/gnome-control-center/panels/common/cc-time-editor.blp`
- **Purpose:** Thin template wrapper configuring `CcTimelikeEditor` in time mode.
- **Key symbols/config:** Single child editor with `mode: time`.
- **Dependencies/integration:** Backed by `CcTimeEditor`.
- **Risks/study notes:** Most behavior delegated to timelike editor.

### `sources/desktop/gnome-control-center/panels/common/cc-time-editor.c`
- **Purpose:** Small public time editor wrapper exposing hour/minute API and one `time-changed` signal.
- **Key symbols/config:** `cc_time_editor_set_time()`, `get_hour()`, `get_minute()`, signal forwarding from internal editor.
- **Dependencies/integration:** Encapsulates `CcTimelikeEditor`.
- **Risks/study notes:** Intentionally minimal; state/format logic lives in timelike editor.

### `sources/desktop/gnome-control-center/panels/common/cc-time-editor.h`
- **Purpose:** Public API for clock-time widget.
- **Key symbols/config:** constructor + set/get time parts.
- **Dependencies/integration:** Used where only wall-clock editing is needed.
- **Risks/study notes:** No direct mode/increment controls exposed.

### `sources/desktop/gnome-control-center/panels/common/cc-timelike-editor-layout.c`
- **Purpose:** Custom layout manager aligning hour/minute up/down buttons to text midpoints in `CcTimelikeEntry`.
- **Key symbols/config:** Properties `row-spacing`, `column-spacing`; hardcoded child ordering assumptions (4 step buttons + optional AM/PM button + entry).
- **Dependencies/integration:** Requires `cc_timelike_entry_get_hours_and_minutes_midpoints()`.
- **Risks/study notes:** Explicitly non-generalized and non-RTL; fragile if template child order/CSS changes.

### `sources/desktop/gnome-control-center/panels/common/cc-timelike-editor-layout.h`
- **Purpose:** Public type/API for timelike editor layout manager.
- **Key symbols/config:** constructor + spacing getters/setters.
- **Dependencies/integration:** Set as layout manager for `CcTimelikeEditor`.
- **Risks/study notes:** Intended as internal specialization, not generic grid replacement.

### `sources/desktop/gnome-control-center/panels/common/cc-timelike-editor.blp`
- **Purpose:** Full timelike editing UI template (hour/minute increment/decrement, entry, AM/PM toggle).
- **Key symbols/config:** Gesture capture on arrow buttons for press/hold repeat; AM/PM stack labels; accessibility labels.
- **Dependencies/integration:** Backed by `CcTimelikeEditor` and custom layout manager.
- **Risks/study notes:** Callback wiring assumes exact signal signatures and child IDs.

### `sources/desktop/gnome-control-center/panels/common/cc-timelike-editor.c`
- **Purpose:** Core time/duration editing logic shared by time and duration widgets.
- **Key symbols/config:** Properties `mode` and `minute-increment`; `time-changed` signal; auto-repeat timers; AM/PM visibility from `org.gnome.desktop.interface clock-format`; button-driven `change-value` dispatch to entry.
- **Dependencies/integration:** `CcTimelikeEntry`, `CcTimelikeEditorLayout`, GSettings schemas (`clock-format`, file chooser schema).
- **Risks/study notes:** Uses timer-based repeat and sync settings callbacks on UI thread; `filechooser_settings` appears present but unused in shown code (possible leftover).

### `sources/desktop/gnome-control-center/panels/common/cc-timelike-editor.h`
- **Purpose:** Public API for shared timelike editor.
- **Key symbols/config:** Mode enum (time vs duration), set/get time, set/get mode, set/get minute increment.
- **Dependencies/integration:** Underlies `CcTimeEditor` and `CcDurationEditor`.
- **Risks/study notes:** Callers must respect minute increment bounds `[1, 59]`.

