# Research: sources/desktop/plasma-workspace/lookandfeel/org.kde.breeze/contents/splash/images/busywidget.svgz

Source group: `group-012683-ba8d15f0b436`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/lookandfeel/org.kde.breeze/contents/splash/images/busywidget.svgz`

- **Purpose:** Compressed SVG for the Breeze splash “busy” spinner/widget graphic (and a `stopped` variant) in Plasma look-and-feel assets.
- **Important symbols/configuration:** `g#busywidget`, `g#stopped`, `rect#hint-rotation-angle`, and a large gear-like `path` filled with `currentColor` plus `.ColorScheme-*` style classes. Canvas is `136x136` with `viewBox="0 0 35.983333 35.983334"`.
- **Dependencies:** Relies on KDE/Plasma SVG element ID conventions and color-scheme class semantics (`ColorScheme-Background`, etc.). Rendered by Qt/KSvg stack; theme engine likely resolves `currentColor`.
- **Integration role:** Provides a reusable splash component that can be addressed by ID (`busywidget`/`stopped`) and hinted rotation anchor (`hint-rotation-angle`) for runtime behavior.
- **Risks:** ID renames or removal can break loader expectations; hardcoded color defaults may mismatch non-Breeze palettes if color resolution fails; compressed `.svgz` is harder to diff/review than plain `.svg`.
- **Study notes:** No inline SMIL/CSS animation is present; motion is likely external (runtime transforms). `hint-rotation-angle` strongly suggests engine-driven rotation pivot/metadata.

## `sources/desktop/plasma-workspace/lookandfeel/org.kde.breeze/contents/splash/images/kde.svgz`

- **Purpose:** Compressed SVG icon/mark used in splash branding (KDE “by KDE”-style emblem).
- **Important symbols/configuration:** Root `22x22`, main geometry is `path#path2876` inside `g#g4371` with `transform="matrix(2,0,0,2,0,-64)"`; includes transparent background `rect#rect3861`.
- **Dependencies:** Mostly self-contained vector path with fixed `fill:#eff0f1`; includes Inkscape metadata (`inkscape:*`, `sodipodi:*`) but these are editor artifacts, not runtime requirements.
- **Integration role:** Static branding layer in splash visuals, likely composited with other splash elements.
- **Risks:** Hardcoded fill reduces dynamic theming flexibility; large embedded editor metadata increases noise and can complicate manual edits; transform/scaling means direct path edits need coordinate care.
- **Study notes:** Asset appears authored in Inkscape 0.91; geometric complexity is concentrated in one long path, so regression checks should focus on that node.

## `sources/desktop/plasma-workspace/lookandfeel/org.kde.breeze/contents/splash/images/plasma.svgz`

- **Purpose:** Compressed SVG for Plasma logo/symbol used in splash branding.
- **Important symbols/configuration:** Root `32x32` with `viewBox="0 0 32 32"`. Key group `g#start-here-kde` transformed by `matrix(2,0,0,2,-849.42858,-1057.5815)`, containing `path#path3392` (`class="ColorScheme-Text"`, fill `#eff0f1`).
- **Dependencies:** Uses KDE color-scheme class definitions in `<defs>` (`#current-color-scheme` and `#current-color-scheme-3`); rendered by SVG support in Plasma/Qt.
- **Integration role:** Companion static brand asset in splash sequence, likely paired with `kde.svgz` and spinner assets.
- **Risks:** Duplicate color-scheme style blocks can be confusing during maintenance; effective color is hardcoded in path style despite class assignment, reducing theme adaptability; large absolute transform offsets can make manual editing error-prone.
- **Study notes:** Like `kde.svgz`, contains Inkscape metadata and no built-in animation; runtime composition/positioning likely happens outside this file.

