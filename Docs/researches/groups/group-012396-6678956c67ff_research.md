## FILE: `sources/desktop/plasma-desktop/sddm-theme/faces/.face.icon`

### Purpose
Defines a small SVG avatar/icon asset (22x22 viewBox) for the SDDM theme’s `faces` area, visually representing a user silhouette (head + shoulders).

### Important symbols / configuration
- `<svg ... viewBox="0 0 22 22">`: fixed coordinate system sized for small UI icon rendering.
- `<style id="current-color-scheme">` with `.ColorScheme-Text { color:#f2f2f2; }`: ties icon color to a theme text color class.
- `<path class="ColorScheme-Text" style="fill:currentColor; ...">`: uses `currentColor` so class-provided color drives fill.
- Single complex `d` path: encodes both circular head and lower bust/shoulder shape.

### Dependencies
- SVG renderer support in the login/theme stack (Qt/KDE/SDDM path).
- KDE/Plasma color class convention (`ColorScheme-Text`) for consistent theming behavior.
- Theme loader expecting `.face.icon` asset in this location.

### Integration role
Acts as a default/profile face icon within the SDDM theme resource tree. Because fill uses `currentColor`, it should blend with theme text/foreground settings rather than hardcoding full icon paint in the path itself.

### Risks / caveats
- If `ColorScheme-Text` is not honored in a given renderer/context, color may not match expected theme foreground.
- Very light default color `#f2f2f2` can have poor contrast on bright backgrounds if fallback style is used directly.
- Hidden-dot filename (`.face.icon`) can be skipped by some tooling if globbing excludes dotfiles.
- Tiny canvas (22x22) means visual clarity depends on correct scaling and antialiasing.

### Study notes
- Pattern used here: `fill:currentColor` + themed class is a common Plasma icon strategy for palette awareness.
- Geometry appears hand-tuned with decimal arc parameters, likely optimized for pixel-fit at small size.
- For theme modification, safest changes are class color and path simplification while preserving viewBox and class binding.
