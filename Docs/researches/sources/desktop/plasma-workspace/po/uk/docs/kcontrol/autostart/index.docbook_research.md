# Research: sources/desktop/plasma-workspace/po/uk/docs/kcontrol/autostart/index.docbook

Source group: `group-013079-e4e8cf3cbea2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/uk/docs/kcontrol/autostart/index.docbook`

**Purpose**
- Ukrainian DocBook user documentation for Plasma’s **Autostart** System Settings module (`kcm_autostart`).
- Explains how users add/manage startup and shutdown programs/scripts, KDE4 migration steps, and how to disable distro-provided autostart entries.

**Important Symbols / Configuration**
- Doc identity and metadata:
  - `<article id="autostart" lang="&language;">`
  - Release/date: Plasma 5.20, 2021-04-05 (localized text).
- Key filesystem paths documented:
  - `$HOME/.config/autostart/`
  - `$HOME/.config/plasma-workspace/env`
  - `$HOME/.config/plasma-workspace/shutdown`
  - Legacy KDE4 path: `$HOME/.kde/Autostart`
- `.desktop` semantics called out:
  - `X-KDE-AutostartScript=true` for login script entries.
  - `Exec`, `Name`, `Icon` keys used by UI.
  - `Hidden=true` override method to disable packaged autostart entries.
- UI actions described:
  - Add program, add login script, add logout script.
  - Edit properties (for `.desktop` items), remove entries.

**Dependencies**
- Depends on KDE DocBook stack and entities:
  - DOCTYPE `kdedbx45.dtd`
  - Entities/macros such as `&kde;`, `&kalarm;`, `&konversation;`, `&kopete;`, `&language;`.
- Cross-doc links to other KDE help modules:
  - Session management (`kcmsmserver`)
  - Background services (`kded`).

**Integration Role**
- Serves as localized end-user guidance tied to Plasma autostart behavior and KCM UI.
- Bridges UI operations to underlying config files/dirs, helping users safely manipulate autostart without direct manual edits.
- Part of `po/uk` localization set; contributes to Ukrainian help/documentation completeness.

**Risks / Maintenance Concerns**
- Potential drift risk vs current Plasma behavior (doc targets Plasma 5.20; runtime behavior may evolve).
- Path/custom-folder notes could become inaccurate if KCM storage logic or defaults change.
- Translator/wording issues can affect operational clarity for destructive actions (immediate apply, delete).
- Mentions of specific apps/features may age if those apps change UI or are deprecated.

**Study Notes**
- Useful reference for understanding expected autostart data model from user perspective:
  - Priority/override behavior via same-name `.desktop` in user autostart dir.
  - Distinction among login `.desktop` entries, pre-start env scripts, and shutdown scripts.
- Good candidate for cross-checking against implementation docs/tests of `kcm_autostart` file handling and migration logic.

