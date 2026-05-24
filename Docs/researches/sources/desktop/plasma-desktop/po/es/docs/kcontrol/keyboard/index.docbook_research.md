# Research: sources/desktop/plasma-desktop/po/es/docs/kcontrol/keyboard/index.docbook

Source group: `group-012031-236e100131f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/es/docs/kcontrol/keyboard/index.docbook`

**Purpose**
- Spanish localized user documentation for KDE Plasma keyboard settings module (`article id="keyboard"`).
- Explains three UI tabs and expected behavior of keyboard hardware options, layout switching, and advanced XKB options.
- Targets Plasma 5.21 (`<releaseinfo>Plasma 5.21</releaseinfo>`, dated 2020-12-05).

**Important Symbols / Configuration**
- Doc root and localization controls:
  - `<!DOCTYPE ... kdedbx45.dtd>`: KDE DocBook 4.5 variant.
  - Internal entities include `%Spanish "INCLUDE"` and `lang="&language;"` (language resolved via shared entity definitions).
- Main structure:
  - `<sect1 id="hardware">`, `<sect1 id="layouts">`, `<sect1 id="advanced">`.
- User-facing options documented include:
  - Keyboard model, numlock-on-startup, key hold behavior (`accent popup` / `do nothing` / `repeat`), repeat delay/frequency test area.
  - Layout indicator display, switching policy (Application/Window/Global/Desktop), primary/third-level/alternative shortcuts.
  - Layout management (`Configurar diseños`, add/remove, variants, preview, ordering), “spare layouts” model and X.org 4-layout limit workaround.
  - Advanced keyboard options via XKB and external reference to freedesktop XKeyboardConfig page.

**Dependencies**
- KDE DocBook toolchain and shared entity files (for symbols like `&plasma;`, `&X11;`, author entities).
- X.org/XKB concepts are assumed by the content.
- Links to external freedesktop documentation for deeper advanced configuration context.

**Integration Role**
- Part of `plasma-desktop` Spanish docs tree under `kcontrol/keyboard`; likely compiled into KDE help/documentation packages and surfaced in System Settings help.
- Acts as localized UX contract text for keyboard KCM behavior, especially X11-era layout and shortcut handling.

**Risks / Gaps**
- Potential drift against modern Plasma behavior (especially post-5.21 changes).
- Strong X11/X.org framing may be incomplete or misleading for Wayland-first deployments.
- Some statements are hardware/driver contingent (“many computers may not support this”), which can age or vary by backend.
- Translator contact metadata includes personal emails; may be outdated.

**Study Notes**
- If researching implementation parity, map each documented option to current Keyboard KCM UI labels and backend handling (XKB vs compositor/session behavior).
- Verify whether “spare layouts up to 8” remains valid in current codepaths.
- Check shared entity files for `&language;` and author entity resolution when building docs.

