# Research: sources/desktop/plasma-desktop/po/it/docs/kcontrol/keyboard/index.docbook

Source group: `group-012119-d93ca1eda5a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/it/docs/kcontrol/keyboard/index.docbook`

**Purpose**
- Italian localized DocBook manual page for KDE Plasma’s Keyboard System Settings module (`kcontrol/keyboard`).
- Explains user-facing behavior across three tabs: `Hardware`, `Mappature` (Layouts), and `Avanzate`.

**Important symbols/configuration**
- Doc type and localization scaffolding:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`
  - Entity toggles: `% Italian "INCLUDE"` and `lang="&language;"`
- Metadata:
  - `<date>2020-12-05</date>`
  - `<releaseinfo>Plasma 5.21</releaseinfo>`
- Structured option coverage:
  - Hardware: keyboard model, NumLock-on-startup, long-press behavior, repeat delay/rate, test area.
  - Layouts: tray indicator, switching policy (`Applicazione/Finestra/Globale/Desktop`), shortcut modes, add/remove/reorder layouts, spare layouts.
  - Advanced: XKB option tree and reference link to freedesktop XKeyboardConfig.

**Dependencies**
- KDE DocBook toolchain and KDE entity catalog (e.g., `&plasma;`, `&X11;`, `&GUI;`, author entities).
- X11/X.org/XKB concepts are assumed in text.
- External reference: freedesktop XKeyboardConfig page.

**Integration role**
- Part of the `po/it` documentation localization set for Plasma Desktop.
- Feeds help-center/manual rendering for Italian users; mirrors upstream feature semantics in translated form.

**Risks**
- Version drift: tied to Plasma `5.21` (dated 2020), so UI labels/behavior may diverge in newer Plasma.
- Terminology/consistency issues in translation can confuse users (some wording appears awkward/typo-prone).
- Technical limits described (e.g., layout count behavior tied to X.org) may change across display-stack evolution.

**Study notes**
- Good source for mapping UI labels to functional behavior in Italian.
- Useful for validating how keyboard layout switching is explained (X.org-managed vs Plasma-managed shortcuts).
- If auditing docs quality, prioritize: label accuracy vs current UI, X11-specific assumptions, and translation consistency.

