# Research: sources/desktop/gnome-control-center/panels/privacy/icons/scalable/org.gnome.Settings-thunderbolt-access-symbolic.svg

Source group: `group-010084-a7c34688cacf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `org.gnome.Settings-camera-access-symbolic.svg`
- Purpose: Symbolic camera icon for GNOME Control Center Privacy panel camera-permission UI.
- Important symbols/configuration: Single `<path>` camera body + lens; `width/height=16px`, `viewBox="0 0 16 16"`, `fill="#222222"`.
- Dependencies: GNOME icon loading/rendering stack (GTK/libadwaita + icon theme/resource lookup), SVG path rendering.
- Integration role: Selected by icon name `org.gnome.Settings-camera-access-symbolic` in privacy panel rows or toggles.
- Risks: Hardcoded fill may conflict with dynamic theme recoloring expectations if not overridden by symbolic-icon CSS pipeline.
- Study notes: Geometry is monolithic (one path), so edits require path-level SVG tooling rather than simple shape toggles.

### `org.gnome.Settings-device-diagnostics-symbolic.svg`
- Purpose: Device diagnostics/privacy telemetry visual marker.
- Important symbols/configuration: One dense `<path>` combining monitor-like frame, waveform/diagnostic stroke, and base; 16x16 viewBox; `fill="#222222"`.
- Dependencies: Same symbolic icon pipeline; relies on small-size legibility at 16px.
- Integration role: Represents diagnostics-related controls in privacy settings navigation/content.
- Risks: Path density can blur at low DPI; manual edits can easily break pixel clarity.
- Study notes: Contains several semantically distinct motifs in one path, so selective restyling is difficult without splitting shapes.

### `org.gnome.Settings-device-security-symbolic.svg`
- Purpose: Device security indicator (shield + lock).
- Important symbols/configuration: Single path for shield contour and lock core; 16x16 symbolic sizing; `fill="#222222"`.
- Dependencies: GNOME symbolic icon naming conventions and resource resolution.
- Integration role: Likely attached to “Device Security” privacy entry/state indicators.
- Risks: Single-color symbolic style may hide lock detail in some contrast modes.
- Study notes: Visual metaphor is strong and consistent with GNOME security icon language.

### `org.gnome.Settings-location-access-symbolic.svg`
- Purpose: Location-access/privacy icon (map pin with center dot).
- Important symbols/configuration: Very long path with pin outline and concentric point; 16x16 viewBox; `fill="#222222"`.
- Dependencies: SVG path parser tolerance (path includes many micro-segments).
- Integration role: Used where geolocation permission/state is shown.
- Risks: Complexity increases maintenance cost; tiny edits can introduce malformed path segments.
- Study notes: Path includes explicit “journey”/marker construction rather than minimal primitives, suggesting export from vector tool.

### `org.gnome.Settings-microphone-access-symbolic.svg`
- Purpose: Microphone-access permission icon for privacy controls.
- Important symbols/configuration: Single path describing mic capsule, stem/base, and capture arc context; `viewBox="0 0 16 16"`, `fill="#222222"`.
- Dependencies: Symbolic icon recolor pipeline and 16px rendering.
- Integration role: Displayed for microphone permission toggles/status.
- Risks: Thin lower-stand details can soften on fractional scaling.
- Study notes: Shape is comparatively clean and easier to tweak than more complex icons.

### `org.gnome.Settings-privacy-symbolic.svg`
- Purpose: Generic privacy category icon.
- Important symbols/configuration: One path depicting stylized protective hand/gesture form; 16x16; `fill="#2e3436"` (different from others).
- Dependencies: Same icon infrastructure; potential CSS/theme tinting expected for symbolic icons.
- Integration role: Likely top-level Privacy panel icon in shell/overview/list.
- Risks: Non-matching fill constant (`#2e3436` vs `#222222`) may create visual inconsistency if raw fill is honored.
- Study notes: Check whether build process strips/overrides `fill`; if not, normalize color for consistency.

### `org.gnome.Settings-screen-lock-symbolic.svg`
- Purpose: Screen-lock/privacy lock icon.
- Important symbols/configuration: Single path for shackle + lock body; 16x16; `fill="#222222"`.
- Dependencies: Icon theme lookup + symbolic rendering.
- Integration role: Used in screen lock/privacy timeout related settings rows.
- Risks: Interior negative space is minimal; can look heavy in compact UI.
- Study notes: Simpler geometry makes this a good baseline when aligning stroke/weight across the icon set.

### `org.gnome.Settings-thunderbolt-access-symbolic.svg`
- Purpose: Thunderbolt access/privacy icon (bolt + contextual arcs/device semantics).
- Important symbols/configuration: Single complex path; `height="16.003906px"` and `viewBox="0 0 16 16.003906"` (non-integer height); `fill="#222222"`.
- Dependencies: Renderer support for fractional viewBox extents.
- Integration role: Represents Thunderbolt/port access policy in privacy/security area.
- Risks: Fractional canvas height can cause subtle raster alignment differences at 1x.
- Study notes: Normalize to exact 16x16 only if visual diff confirms no regression.

### `org.gnome.Settings-trash-file-history-symbolic.svg`
- Purpose: Trash/file-history cleanup privacy icon.
- Important symbols/configuration: One path forming trash can, lid, and inner slits; 16x16; `fill="#222222"`.
- Dependencies: Symbolic icon conventions and theme-driven coloring.
- Integration role: Used for recent files/history/cleanup privacy controls.
- Risks: Vertical slit details are thin and may lose contrast in disabled states.
- Study notes: Clear semantic mapping; likely reused conceptually with other “clear history” actions across GNOME.

