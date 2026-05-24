# Research: sources/desktop/plasma-workspace/lookandfeel/org.kde.breezedark/contents/defaults

Source group: `group-012685-f93f8dcbb7af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/lookandfeel/org.kde.breezedark/contents/defaults`

- **Purpose**
  - Defines default KDE/Plasma appearance settings for the `org.kde.breezedark` Look-and-Feel package.
  - Acts as a preset mapping across multiple config domains (`kdeglobals`, `plasmarc`, `kwinrc`, input, splash, wallpaper).

- **Important symbols / configuration**
  - `[kdeglobals][KDE] widgetStyle=Breeze`: sets Qt widget style.
  - `[kdeglobals][General] ColorScheme=BreezeDark`: applies dark color palette.
  - `[kdeglobals][Icons] Theme=breeze-dark`: icon set selection.
  - `[plasmarc][Theme] name=default`: Plasma shell theme identifier (`default`, not explicitly `breezedark`).
  - `[Wallpaper] Image=Next`: wallpaper token/value; likely resolved by LNF/wallpaper provider logic.
  - `[kcminputrc][Mouse] cursorTheme=breeze_cursors`: cursor theme.
  - `[kwinrc][org.kde.kdecoration2] library=org.kde.breeze`, `theme=Breeze`: window decoration backend + variant.
  - `[KSplash] Theme=org.kde.Breeze`: splash screen theme ID.

- **Dependencies**
  - Runtime presence of Breeze assets/components:
    - Widget style/plugin (`Breeze`)
    - Color scheme (`BreezeDark`)
    - Icon theme (`breeze-dark`)
    - Cursor theme (`breeze_cursors`)
    - KWin decoration plugin (`org.kde.breeze`)
    - Splash theme (`org.kde.Breeze`)
  - Plasma/KConfig readers that merge this defaults file into user/system config.

- **Integration role**
  - Serves as a central “cross-component defaults contract” for this LNF package.
  - Coordinates consistent branding between Qt widgets, Plasma shell, KWin, input cursors, icons, and splash.
  - Likely consumed during profile initialization or when user applies this Look-and-Feel package.

- **Risks / edge cases**
  - Mixed dark/light possibility: `plasmarc` theme is `default`, which may not be dark-themed unless `default` maps to dark in this package context.
  - `Wallpaper Image=Next` is ambiguous without resolver context; may fail/fallback if token is invalid.
  - Any missing Breeze subcomponent causes partial theming and inconsistent UX.
  - Hardcoded theme IDs can break if package names change across distro/KDE versions.

- **Study notes**
  - Verify how `contents/defaults` is parsed and precedence-merged versus existing user config.
  - Trace what `Image=Next` resolves to in Plasma wallpaper code/LNF metadata.
  - Compare with `org.kde.breeze` (light) defaults to confirm intentional deltas.
  - Check whether `plasmarc Theme=name=default` is inherited from package-local assets or global theme defaults.

