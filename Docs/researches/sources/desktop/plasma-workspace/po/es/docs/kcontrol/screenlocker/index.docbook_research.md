# Research: sources/desktop/plasma-workspace/po/es/docs/kcontrol/screenlocker/index.docbook

Source group: `group-012789-b98cddb02db0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/es/docs/kcontrol/screenlocker/index.docbook`

- **Purpose**: Spanish DocBook help article for KDE Plasma’s Screen Locker settings module (`id="screenlocker"`), explaining auto-lock timing, post-suspend lock behavior, grace unlock window, shortcut, and lock-screen appearance options.
- **Important symbols/configuration**:
  - DocBook 4.5 KDE variant DTD: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`.
  - Language/entity setup via internal subset (`% Spanish "INCLUDE"`; `lang="&language;"`).
  - Metadata: `<date>2020-07-02</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`.
  - UI labels documented: `Bloquear la pantalla automáticamente`, `Después de volver del modo de suspensión`, `Permitir desbloquear sin la contraseña`, `Atajo de teclado`, `Aspecto`, `Tipo de fondo de pantalla`.
  - Default shortcut documented: `Ctrl+Alt+L`.
  - Inline maintenance note: `FIXME code in plasma/kscreenlocker - docbook in plasma/plasma-workspace`.
- **Dependencies**:
  - KDE documentation toolchain and shared entities (author entities like `&Mike.McBride;` and `&language;` expected from project-level entity files).
  - Plasma System Settings module UI strings/behavior for screen locking.
- **Integration role**:
  - End-user help content in `po/es` localization tree; paired with Screen Locker KCM behavior and lock-screen appearance configuration in Plasma workspace.
  - Acts as translator-facing localized documentation synchronized with upstream English/source docs.
- **Risks / gaps**:
  - **Version drift**: tied to Plasma 5.20; current UI/options may differ.
  - **Security communication risk**: grace-period unlock without password may be misunderstood; docs should stay precise.
  - **Ownership split risk**: comment indicates code/docs live in different repos/paths, increasing update lag.
  - Minor metadata quality issue: duplicated keyword `bloqueador de pantalla`.
- **Study notes**:
  - Verify current KCM option names and existence against latest `plasma/kscreenlocker` implementation.
  - Trace where `&language;` and author entities are defined to confirm build context for localized docs.
  - Compare with other locale versions to detect translation drift in security-relevant wording.

