# Research: sources/desktop/kwin/po/tr/docs/kcontrol/kwineffects/index.docbook

Source group: `group-011198-192ba1024c4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/tr/docs/kcontrol/kwineffects/index.docbook`

### Purpose
Turkish DocBook user documentation for KWin’s **Desktop Effects** KCM (`kwineffects`). It explains how users enable/configure effects in Plasma and use related UI actions (search, info/config/video buttons, and “Get New Desktop Effects”).

### Important symbols / configuration
- DocBook root:
  - `<article id="kwineffects" lang="&language;">`
  - KDE DocBook DTD: `kdedbx45.dtd`
- Localization control:
  - `<!ENTITY % Turkish "INCLUDE">` indicates Turkish language inclusion.
- Metadata:
  - Title: `Masaüstü Efektleri`
  - Date: `2021-04-09`
  - Release: `Plasma 5.20`
  - Translator credit included.
- Referenced UI categories (as labels):
  - Accessibility, Appearance, Focus, Desktop Grid animation, Tools, Virtual Desktop switch animation, Window Management, Window open/close animation (Turkish names in text).
- Referenced assets/icons:
  - `configure-effects.png`, `dialog-information.png`, `video.png`
- Behavioral notes captured in doc:
  - Some effects are mutually exclusive (radio-button UI behavior).
  - Backend-dependent visibility (e.g., OpenGL effects hidden on software backend).
  - Internal/helper effects are hidden by default.
- Embedded maintenance markers:
  - `<!--FIXME ... -->` comments indicate unresolved documentation questions/outdated effect counts.

### Dependencies
- KDE DocBook toolchain and entity set (`&kwin;`, `&eg;`, `&language;`, author entities).
- KWin/KCM UI terminology and behavior must match runtime implementation.
- Image resources must exist at build/package time.

### Integration role
- Sits under `po/tr/docs/...`, so this is part of Turkish localized docs for desktop settings.
- Bridges KWin effect engine behavior and end-user configuration workflow in KDE Help/Docs.
- Supports discoverability of KNewStuff-based effect installation from inside KWin settings.

### Risks
- **Drift risk**: UI labels, grouping, or button availability may change across Plasma versions; doc is pinned to Plasma 5.20 metadata.
- **Staleness risk** from FIXME comments and historical compositor/effect-count references.
- **Localization consistency risk** if translated labels diverge from actual Turkish UI strings.
- **Asset risk** if referenced PNG filenames/pathing changes.

### Study notes
- Compare this doc against current KWin KCM UI and effect categories to identify translation/update gaps.
- Check whether mutual-exclusion examples (“Ekranı Kapla” vs “Sihirli Lamba”) still apply in current builds.
- Resolve FIXME blocks or track them as known doc debt in research output.
- Validate entity resolution and image references in doc build to catch packaging/link errors early.

