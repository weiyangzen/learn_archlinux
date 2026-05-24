# Research: sources/desktop/plasma-workspace/lookandfeel/org.kde.breeze/contents/defaults

Source group: `group-012675-c1a43fbe9a65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/lookandfeel/org.kde.breeze/contents/defaults`

### Purpose
Defines Breeze Look-and-Feel default settings for a KDE Plasma session by pre-populating multiple config files/groups (theme, icons, splash, cursor, window decoration, wallpaper, etc.).

### Important symbols / configuration
- `[kdeglobals][KDE] widgetStyle=Breeze`
  - Sets Qt/KDE widget style to Breeze.
- `[kdeglobals][General] ColorScheme=BreezeLight`
  - Uses the light Breeze color scheme.
- `[kdeglobals][Icons] Theme=breeze`
  - Sets Breeze icon theme.
- `[plasmarc][Theme] name=default`
  - Plasma shell theme name (`default`), not explicitly `breeze`.
- `[Wallpaper] Image=Next`
  - Wallpaper key/value used by Look-and-Feel defaults flow.
- `[kcminputrc][Mouse] cursorTheme=breeze_cursors`
  - Cursor theme default.
- `[kwinrc][org.kde.kdecoration2] library=org.kde.breeze`, `theme=Breeze`
  - KWin decoration plugin + theme selection.
- `[KSplash] Theme=org.kde.Breeze`
  - Splash screen theme.

### Dependencies
- Breeze assets/plugins must exist:
  - Widget style, icon theme, cursor theme, KWin decoration library/theme, splash theme.
- KDE config consumers:
  - `kdeglobals`, `plasmarc`, `kcminputrc`, `kwinrc`, and splash handling in Plasma/KSplash.

### Integration role
Acts as a centralized default mapping for the `org.kde.breeze` Look-and-Feel package so first-run or theme-apply operations can write coherent Breeze-aligned values across KDE subsystems.

### Risks / caveats
- Mixed naming conventions (`Breeze`, `breeze`, `org.kde.Breeze`, `default`) can cause confusion when troubleshooting theme resolution.
- `plasmarc` uses `name=default`; behavior depends on what `default` maps to in the runtime environment.
- If any Breeze component is missing, users may get fallback visuals or partial theme application.
- `ColorScheme=BreezeLight` hard-codes light mode; dark preference is not represented here.

### Study notes
- This file uses a two-level section pattern (`[targetfile][group]`) plus simple sections (`[Wallpaper]`, `[KSplash]`), indicating a declarative “write these keys into these config destinations” format.
- Good next step for deeper tracing: compare with other Look-and-Feel `contents/defaults` files to see which keys are required vs optional and how wallpaper/splash keys are interpreted.

