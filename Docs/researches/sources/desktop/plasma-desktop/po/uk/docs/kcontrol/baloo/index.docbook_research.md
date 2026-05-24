# Research: sources/desktop/plasma-desktop/po/uk/docs/kcontrol/baloo/index.docbook

Source group: `group-012360-7404bf76e286`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/uk/docs/kcontrol/baloo/index.docbook`

- **Purpose:** Ukrainian DocBook help page for KDE Plasma’s Baloo file-search KCM (`article id="baloo"`). It explains what Baloo indexing does and how users configure indexing scope/content in System Settings.
- **Important symbols/configuration:**
  - Doc metadata: `date` = 30 Jan 2023, `releaseinfo` = Plasma 5.27, Ukrainian translator credits.
  - Build/locale entities: `&language;`, `% Ukrainian "INCLUDE"`, KDE DocBook DTD `dtd/kdedbx45.dtd`.
  - User-facing options documented:
    - `Увімкнути пошук файлів` (enable Baloo file search)
    - `Також індексувати вміст файлів` (content indexing)
    - `Індексувати приховані файли і теки` (include hidden files/dirs)
    - Per-folder mode toggles: `Індексовано` / `Не індексовано`
    - Actions: `Почати індексування теки…` / `Зупинити індексування теки...`
  - Default behavior documented: index mainly under `$HOME`; removable media excluded by default unless explicitly allowed.
- **Dependencies:** KDE documentation toolchain (DocBook + KDE entities), and conceptual coupling to Baloo, Dolphin, KRunner, KFind user workflows.
- **Integration role:** Acts as localized end-user guidance for the Baloo settings module in Plasma System Settings, aligning UI controls with expected indexing behavior.
- **Risks / maintenance concerns:**
  - Potential drift between translated labels and actual current UI strings.
  - Behavioral drift if Baloo defaults/options changed after Plasma 5.27.
  - External link dependency: `https://community.kde.org/Baloo/Configuration` may change over time.
- **Study notes:**
  - Compare against the canonical English source to detect translation or semantics drift.
  - Verify each documented toggle/action still exists in the current KCM UI.
  - Check whether `$HOME`/removable-media defaults are still accurate in current Baloo versions.

