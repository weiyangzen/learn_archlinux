# Research: sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_workspace-thumbnails.scss

Source group: `group-010221-3fac535b2c4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_a11y.scss`
- Purpose: Styles accessibility visuals for pointer location, pie timer notifications, and magnifier zoom region.
- Important symbols/config: `.ripple-pointer-location`, `.pie-timer` custom `-pie-*` properties, `.magnifier-zoom-region.full-screen`; uses `$ripple_size` and `-st-accent-color`.
- Dependencies: Relies on Shell theming functions (`st-lighten`, `st-transparentize`) and accent color tokens defined elsewhere.
- Integration role: Supports GNOME Shell a11y features (pointer highlight, timer ring, magnifier border) with consistent accent-based feedback.
- Risks/study notes: `_a11y.scss` uses `$ripple_size` from other Sass context (not locally declared here); verify import order to avoid undefined variable issues.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_app-grid.scss`
- Purpose: Defines app grid, app folders, pagination indicators, and page navigation visuals in Overview.
- Important symbols/config: `$app_icon_size`, `$app_folder_size`, `.icon-grid`, `.overview-tile`, `.app-folder-dialog`, `.page-indicator`, `.page-navigation-arrow`, `.system-action-icon`.
- Dependencies: Heavy use of shared mixins/placeholders (`tile_button`, `button`, `%title_1`, `%system_entry`) and tokens (`$base_padding`, `$modal_radius`, `$contrast`).
- Integration role: Central styling for app launcher UX, including folder rename/edit flow and running-app dot behavior shared with dash.
- Risks/study notes: Many fixed dimensions (`720px`, `60px`, etc.) may limit adaptability on unusual DPI/small screens; includes RTL branches and high-contrast branches that should be tested together.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_base.scss`
- Purpose: Small foundational widget helpers for links and icon shadows.
- Important symbols/config: `.shell-link`, `.lowres-icon`, `.icon-dropshadow` with high-contrast override.
- Dependencies: Uses `$link_color`, `$contrast`, and color math helpers.
- Integration role: Reused utility classes across many widgets for consistent link and icon treatment.
- Risks/study notes: Minimal file, but global utility changes here have broad visual blast radius.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_buttons.scss`
- Purpose: Base button class and icon-button class definitions.
- Important symbols/config: `.button`, `.icon-button`, `.default`, `.flat`; icon sizing via `$scalable_icon_size`.
- Dependencies: Depends on `%button`, `%default_button`, `%flat_button` placeholders and scalable spacing tokens.
- Integration role: Core primitive used/extended by many modules (`_calendar`, `_message-list`, `_login-lock`, etc.).
- Risks/study notes: Because `.icon-button` is widely extended, padding/radius tweaks can create widespread hit-target regressions.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_calendar.scss`
- Purpose: Styles Date/Time menu: mini calendar, events, world clocks, weather, and associated cards.
- Important symbols/config: `#calendarArea`, `.calendar-day` state classes (`today`, `weekend`, `other-month`, `with-events`), resource SVG backgrounds, `.events-button`, `.world-clocks-button`, `.weather-button`.
- Dependencies: Strong dependency on typography/card placeholders (`%title_*`, `%heading`, `%card*`, `%flat_button`) and theme vars (`$variant`, `$contrast`).
- Integration role: Implements the full right-panel calendar stack and data presentation hierarchy.
- Risks/study notes: Many state combinations and `!important` overrides; test light/dark/high-contrast and event-marker assets to avoid unreadable day states.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_check-box.scss`
- Purpose: Custom checkbox visuals and interaction states.
- Important symbols/config: `.check-box` with `:focus`, `:hover`, `:active`, `:checked`; uses transparent icon border trick and accent fill.
- Dependencies: Uses `StBoxLayout`, `StBin`, `StIcon` internals, variant-dependent border color, and accent tokens.
- Integration role: Standard checkbox style for GNOME Shell dialogs/menus where this actor is used.
- Risks/study notes: Focus ring depends on artificial near-transparent background due to St limitation; fragile if rendering behavior changes.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_corner-ripple.scss`
- Purpose: Defines the Activities corner ripple effect geometry.
- Important symbols/config: `$ripple_size`, `.ripple-box`, RTL-specific border-radius swap.
- Dependencies: Self-contained except shared color tokens.
- Integration role: Visual feedback for hot-corner activation.
- Risks/study notes: Hardcoded white alpha ripple may clash with extreme custom themes/backgrounds.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_dash.scss`
- Purpose: Styles overview dash container, items, separator, running-dot placement, and tooltip.
- Important symbols/config: `$dash_*` variables, `#dash .dash-background`, `.show-apps/.overview-tile` reset-and-restyle pattern, `.dash-label`.
- Dependencies: Reuses `tile`/`button` primitives and `$panel`/system tokens; depends on `.app-grid-running-dot` from app-grid styles.
- Integration role: Controls launcher dock ergonomics and visual parity with overview tile system.
- Risks/study notes: Manual offset/margin arithmetic is sensitive; interaction hit-target intent is explicitly documented and should be preserved.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_dialogs.scss`
- Purpose: Shared modal dialog styling plus specialized variants (end session, run, prompt, polkit, audio, welcome, access).
- Important symbols/config: `.modal-dialog`, `.dialog-list`, `.prompt-dialog-*`, `.audio-device-selection-dialog`, `.welcome-dialog-image`.
- Dependencies: Uses `%dialog_button`, `%heading`, `%caption`, and tokenized warning/spacing/color vars.
- Integration role: Baseline for most shell dialog surfaces, ensuring consistent spacing and typography.
- Risks/study notes: Many widths in `em` and fixed heights in px; test localization overflow and long warning text.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_entries.scss`
- Purpose: Global `StEntry` styling plus caps-lock/peek-password/hint sub-elements.
- Important symbols/config: `StEntry`, `StIcon.capslock-warning`, `StIcon.peek-password`, `StLabel.hint-text`.
- Dependencies: Extends `%entry`, uses scalable icon and margin tokens.
- Integration role: Common text-entry baseline for dialogs/search/login inputs.
- Risks/study notes: Shared selector scope is broad; changes affect authentication and system dialogs immediately.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_ibus-popup.scss`
- Purpose: Styles IBus candidate popup, candidate rows, and page controls.
- Important symbols/config: `.candidate-popup-boxpointer`, `.candidate-box:selected`, orientation-specific paddings in `.candidate-page-button-box`.
- Dependencies: Extends popup-menu styles (`.popup-menu-*`) from popovers module; uses accent/highlight tokens.
- Integration role: IME candidate UI aligned with shell popup/menu look-and-feel.
- Risks/study notes: Depends on `.vertical`/`.horizontal` parent classes; verify both input-method layouts.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_keyboard.scss`
- Purpose: On-screen keyboard, long-press popup, emoji panel, and word suggestions.
- Important symbols/config: `$key_*` vars, `#keyboard`, `.keyboard-key` state set, `.keyboard-subkeys-boxpointer`, `.word-suggestions`.
- Dependencies: Uses OSD token set (`$osd_*`), button mixin heavily, and typography placeholders.
- Integration role: Full shell virtual keyboard styling across normal keys and special modes.
- Risks/study notes: Many interaction states and variant branches; key contrast and latched-state discoverability are critical accessibility checks.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_login-lock.scss`
- Purpose: Large module for GDM login, lockscreen, user/auth lists, notifications on lock screen, and shared user-widget styling.
- Important symbols/config: `$_gdm_*` tokens, `.login-dialog`, `.unlock-dialog`, `.login-dialog-user-list-*`, `.unlock-dialog-clock`, `.parental-controls-shield`.
- Dependencies: Deep reuse of system/lockscreen placeholders (`%system_entry`, `%lockscreen_button`, `%title_*`) and panel/system colors.
- Integration role: Governs authentication UX and lock-screen information surfaces.
- Risks/study notes: Very high complexity and broad state matrix (login vs unlock, selected/focus/hover, high contrast, RTL); regression-prone area needing scenario-based visual QA.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_looking-glass.scss`
- Purpose: Developer “Looking Glass” debug UI (dialog, inspector, evaluator, windows/extensions lists, debug flags).
- Important symbols/config: `#LookingGlassDialog`, `#LookingGlassPropertyInspector`, `.lg-debug-flag-button .toggle-switch` overrides.
- Dependencies: OSD styling placeholders (`%osd_*`), monospace/heading placeholders, accent/contrast logic.
- Integration role: Provides themed developer tooling inside shell.
- Risks/study notes: Local overrides for links and switches can diverge from global behavior; test with high-contrast and debug-flag toggles.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_message-list.scss`
- Purpose: Notification list in message tray/menu, including grouped messages and media controls.
- Important symbols/config: `.message-list`, `.message`, stack-depth pseudo-classes (`:second-in-stack`, `:lower-in-stack`), `.message-media-control`.
- Dependencies: Extends card/button/icon-button primitives; uses many color tokens for card layers and contrast handling.
- Integration role: Primary persistent notification center styling.
- Risks/study notes: Dense selector nesting and many role/state classes; ensure close/expand buttons remain accessible and contrast-safe in all variants.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_misc.scss`
- Purpose: Miscellaneous shared visuals (selection rubberband, user icon, hidden text, caps-lock warning, workspace animation, tile preview).
- Important symbols/config: `.select-area-rubberband`, `.user-icon`, `.hidden`, `.tile-preview`.
- Dependencies: Accent/foreground tokens plus `%caption`.
- Integration role: Utility styles used by disparate shell features.
- Risks/study notes: “Misc” aggregation can hide ownership; changes require broad smoke testing across unrelated UI paths.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_notifications.scss`
- Purpose: Banner notification (toast) container and button styles.
- Important symbols/config: `$notification_banner_*`, `.notification-banner`, `.notification-button`.
- Dependencies: Extends `%notification_button`; uses shadow/radius/system border tokens.
- Integration role: Immediate top-level notification popups before they enter message list.
- Risks/study notes: Fixed width (`34em`) and min-height may interact with long localized content.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_osd.scss`
- Purpose: OSD windows for volume/brightness/etc., monitor labels, pad OSD, resize popup.
- Important symbols/config: `.osd-window .level` custom `-barlevel-*` props, `.osd-monitor-label`, `.pad-osd-window`.
- Dependencies: Built on `%osd_panel` and OSD token family.
- Integration role: Shared transient overlay styling for system feedback overlays.
- Risks/study notes: Large typography (`3em`, `72pt`) and minimum widths need multi-DPI validation.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_overview.scss`
- Purpose: Minimal overview container/secondary monitor workspace spacing.
- Important symbols/config: `.secondary-monitor-workspaces`, `#overviewGroup`.
- Dependencies: Uses system base color and spacing token.
- Integration role: Sets backdrop/spatial baseline for overview mode.
- Risks/study notes: Small file but high visibility; background color ties directly to overview readability.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_panel.scss`
- Purpose: Top bar/panel styling across normal, overview, unlock, and login states.
- Important symbols/config: `$panel_height`, `$panel_transition_duration`, `.panel-button`, `.screen-recording-indicator`, `.clock-display`, state selectors `&:overview`, `&.unlock-screen`, `&.login-screen`.
- Dependencies: Relies on `panel_button()` mixin, system/transparent foreground token split, scalable icon spacing tokens.
- Integration role: Core shell chrome and status area behavior.
- Risks/study notes: Multi-state duplication for indicator styles is intentional; refactors must preserve privacy/recording visibility and contrast in transparent modes.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_popovers.scss`
- Purpose: Generic popover/menu system including items, submenus, separators, app menu, background menu.
- Important symbols/config: `$menu_*` and `$submenu_*` tokens, `.popup-menu-content`, `.popup-menu-item:checked`, `.popup-sub-menu`.
- Dependencies: Uses shared `menuitem` mixin and global border/color tokens; consumed by many modules (IBus, quick settings submenus, app menus).
- Integration role: Foundational menu framework for shell popups.
- Risks/study notes: Checked-item/submenu border-radius coupling is delicate; verify visual seams in high-contrast and nested sections.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_quick-settings.scss`
- Purpose: Quick Settings panel layout, toggles, sliders, submenu cards, and device/background app rows.
- Important symbols/config: `.quick-toggle`, `.quick-toggle-has-menu`, computed `$quick_toggle_*` colors, `.quick-toggle-menu`, `.quick-settings-system-item`.
- Dependencies: Heavy use of button/card placeholders and conditional color logic (`$contrast`, `$variant`, accent mixing).
- Integration role: Main modern control center UI styling.
- Risks/study notes: Complex checked/menu-button/separator color matrix is easy to regress; test combinations (light/dark/high-contrast, checked/unchecked, with/without submenu).

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_screenshot.scss`
- Purpose: Full screenshot/recording UI panel, mode buttons, capture button, area/window/screen selectors, tooltip.
- Important symbols/config: `$screenshot_ui_*` vars, `.screenshot-ui-capture-button` with `:cast` state, selector borders/checkmarks.
- Dependencies: Extends `%osd_panel`, `%osd_button_flat`, `.window-close`; depends on accent/osd/system tokens and contrast mixins.
- Integration role: Themed shell capture workflow across area/window/screen modes.
- Risks/study notes: Many transition and state-dependent colors; confirm pointer/keyboard focus feedback and high-contrast visibility.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_scrollbars.scss`
- Purpose: Global scrollbar and fade-edge configuration.
- Important symbols/config: `StScrollView.vfade/hfade`, `StScrollBar > .vhandle/.hhandle`.
- Dependencies: Uses `mix($fg_color, $bg_color, …)` and transition timings.
- Integration role: Shared scrolling affordance across popovers/lists/dialogs.
- Risks/study notes: Narrow 8px handles and transparent borders may be challenging for accessibility; validate hit area and contrast.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_search-entry.scss`
- Purpose: Search input field style in overview.
- Important symbols/config: `.search-entry`, `.search-entry-icon`, fixed width `24em`.
- Dependencies: Extends `%system_entry`, uses scalable icon token.
- Integration role: Entry point for overview search UX.
- Risks/study notes: Width constraint may affect small displays/localized placeholder text.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_search-results.scss`
- Purpose: Search results container, section cards, provider icons, list/grid items, and no-results state.
- Important symbols/config: `#searchResultsContent max-width`, `%search_section_content_item`, `.list-search-result-description`.
- Dependencies: Reuses `.overview-tile`, `tile_button` mixin, and system overlay colors.
- Integration role: Structures both grid and list provider results in overview search.
- Risks/study notes: Relies on shared spacing assumptions (“should be equal” comment); layout drift can occur if upstream spacing tokens change.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_slider.scss`
- Purpose: Generic slider visuals (trough, active fill, overdrive, handle radius, hover color).
- Important symbols/config: `$slider_size`, `-barlevel-*`, `-slider-handle-radius`.
- Dependencies: Uses `$variant`, `$contrast`, accent and destructive tokens.
- Integration role: Baseline slider component reused in quick settings and OSD-like controls.
- Risks/study notes: Color tuning differs by variant; verify inactive trough contrast in dark themes.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_switcher-popup.scss`
- Purpose: Alt-Tab/app switcher and input source switcher overlay.
- Important symbols/config: `.switcher-list`, `.item-box:selected`, `.thumbnail` fixed width `256px`, `.cycler-highlight`.
- Dependencies: OSD panel tokens, tile/button mixins, accent color.
- Integration role: Provides transient task-switching UI styling.
- Risks/study notes: Hardcoded thumbnail width references JS constant; must stay synced with `altTab.js` as comment notes.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_switches.scss`
- Purpose: Toggle switch component style (track, handle, checked/hover states).
- Important symbols/config: `$switch_width`, `$switch_handle_size`, `.toggle-switch .handle`, checked accent colors.
- Dependencies: Depends on variant/contrast branching and accent tokens.
- Integration role: Standard switch control used in menus and quick settings.
- Risks/study notes: High-contrast and normal branches differ substantially; test hover/checked affordance and handle visibility.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_window-picker.scss`
- Purpose: Overview window picker visuals: thumbnails, caption, close button, workspace background.
- Important symbols/config: `$window_close_button_color`, `.window-close`, `.workspace-background` radius synced with JS constant.
- Dependencies: Uses tooltip and high-contrast inset tokens; shares `.window-close` with screenshot UI.
- Integration role: Core overview window selection affordances.
- Risks/study notes: Explicit sync comment with `workspace.js` implies maintenance coupling; drift causes visual mismatch.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_workspace-switcher.scss`
- Purpose: Workspace switcher OSD and active/inactive dot indicator sizing.
- Important symbols/config: `$ws_indicator_height`, `$ws_dot_active/inactive`, `.ws-switcher-indicator:active`.
- Dependencies: Extends `%osd_panel`, uses OSD foreground token.
- Integration role: Transient workspace-change feedback UI.
- Risks/study notes: Dot sizing is computed from shared constants; scaling changes can alter perceived animation smoothness.

### `sources/desktop/gnome-shell/data/theme/gnome-shell-sass/widgets/_workspace-thumbnails.scss`
- Purpose: Overview workspace thumbnail strip and selected indicator.
- Important symbols/config: `.workspace-thumbnails visible-width`, `.workspace-thumbnail`, `.workspace-thumbnail-indicator`, placeholder SVG.
- Dependencies: Uses system bg/fg tokens, high-contrast border token, resource asset path.
- Integration role: Navigation and drag/drop affordance for multi-workspace overview.
- Risks/study notes: Very small visible-width (`32px`) before hover can impact discoverability; placeholder asset path should be verified during theme packaging.

