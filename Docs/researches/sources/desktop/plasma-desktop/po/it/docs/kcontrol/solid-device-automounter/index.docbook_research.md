# Research: sources/desktop/plasma-desktop/po/it/docs/kcontrol/solid-device-automounter/index.docbook

Source group: `group-012124-a427c05adb2b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/it/docs/kcontrol/solid-device-automounter/index.docbook`

**Purpose**
- Italian DocBook user documentation for KDE Plasma’s *Solid Device Automounter* settings module.
- Explains global automount behavior, per-device overrides, and “remembered device” logic for removable storage.

**Important symbols / configuration documented**
- Global toggles (UI semantics and precedence):
  - `Abilita montaggio automatico dei supporti rimovibili` (master gate; disables all automount when off).
  - `Monta automaticamente solo i supporti rimovibili che sono stati montati manualmente in precedenza` (remembered-only policy).
  - `Monta automaticamente tutti i supporti rimovibili all'accesso` (automount on login).
  - `Monta automaticamente i supporti rimovibili al collegamento` (automount on hotplug).
- Per-device overrides under `Montaggio automatico` list:
  - `All'accesso` and `Al collegamento` can force behavior per known device even if corresponding global toggles are off.
  - Still blocked by the master gate if automount is globally disabled.
- Device state control:
  - `Dimentica dispositivo` removes remembered status (relevant to remembered-only mode).

**Dependencies**
- DocBook XML with KDE DTD:
  - `<!DOCTYPE ... "dtd/kdedbx45.dtd">`
- Entity usage indicates KDE docs build/i18n pipeline dependencies:
  - `&language;`, `&plasma;`, `&eg;`, `&USB;`
- Locale inclusion flags:
  - `<!ENTITY % Italian "INCLUDE">`

**Integration role**
- Part of Plasma Desktop localized docs (`po/it/...`) for System Settings KCM (`kcontrol/solid-device-automounter`).
- Serves as end-user behavioral contract for automounter settings, complementing implementation/UI code elsewhere.

**Risks / maintenance concerns**
- Version drift: `releaseinfo` is Plasma `5.20` (`2021-04-08`), so behavior/labels may diverge in later Plasma releases.
- Precedence complexity (global vs per-device vs remembered-state) can cause user confusion if UI behavior changes but docs are not updated.
- Translation consistency risk across KCM label renames.

**Study notes**
- Behavior model to retain:
  1. Master gate off ⇒ no automount regardless of overrides.
  2. If gate on, login/hotplug globals apply broadly.
  3. Per-device `All'accesso`/`Al collegamento` can explicitly enable for known devices.
  4. Remembered-only mode depends on prior actual mount/access; `Dimentica dispositivo` resets this state.

