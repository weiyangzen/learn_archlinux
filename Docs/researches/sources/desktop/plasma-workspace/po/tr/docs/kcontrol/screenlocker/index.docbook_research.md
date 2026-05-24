# Research: sources/desktop/plasma-workspace/po/tr/docs/kcontrol/screenlocker/index.docbook

Source group: `group-013071-1a0b65b13b95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/tr/docs/kcontrol/screenlocker/index.docbook`

### Purpose
Turkish DocBook documentation page for KDE Plasma **Screen Locker** settings in System Settings. It explains user-facing behavior for auto-lock timing, wake-from-sleep locking, grace period without password, manual lock shortcut, and lock-screen appearance/wallpaper options.

### Important symbols / configuration
- DocBook root:
  - `<article id="screenlocker" lang="&language;">`
- DTD and language entities:
  - Uses KDE DocBook DTD `kdedbx45.dtd`
  - `% Turkish "INCLUDE"` indicates Turkish localization is enabled.
- Metadata:
  - `<date>2020‒07‒02</date>`
  - `<releaseinfo>Plasma 5.20</releaseinfo>`
- Notable inline controls documented (UI labels in Turkish):
  - `Ekranı kendiliğinden kilitle` (auto-lock enable)
  - Idle timeout spinbox
  - `Uykudan uyandıktan sonra` (lock after wake)
  - `Parola istemeden kilit açma süresi` (grace period)
  - `Klavye kısayolu` and default shortcut `Ctrl+Alt+L`
  - `Görünüş` → `Yapılandır` for lock-screen wallpaper/background type

### Dependencies
- Depends on KDE documentation toolchain and DocBook entity definitions (e.g., `&Mike.McBride;`, `&Ctrl;`, `&Alt;`, `&language;`).
- Functionally tied to Plasma screen locker implementation/config UI, but this file itself is documentation-only text.

### Integration role
- Lives under `po/tr/docs/...`, so it serves as localized end-user help content.
- Intended to track behavior/options of Plasma screen locker settings panel.
- Includes explicit maintenance marker:
  - `<!--FIXME code in plasma/kscreenlocker - docbook in plasma/plasma-workspace -->`
  indicating code/docs split across repositories/components.

### Risks / drift points
- **Version drift risk**: content targets Plasma 5.20; UI or behavior may have changed later.
- **Cross-repo maintenance risk**: FIXME comment suggests implementation/doc location mismatch, increasing chance of stale docs.
- **Localization consistency risk**: duplicated keyword (`ekran kilidi` appears twice) and potential terminology drift vs current UI strings.

### Study notes
- If validating accuracy, compare this doc against current `plasma/kscreenlocker` settings and shortcut behavior first.
- Pay attention to security-sensitive wording around grace period vs immediate password requirement for manual lock.
- For future updates, keep metadata (`date`, `releaseinfo`) synchronized with actual feature set revisions.

