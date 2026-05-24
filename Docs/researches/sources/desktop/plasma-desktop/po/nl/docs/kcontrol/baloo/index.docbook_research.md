# Research: sources/desktop/plasma-desktop/po/nl/docs/kcontrol/baloo/index.docbook

Source group: `group-012162-ef6aa20d7af6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/nl/docs/kcontrol/baloo/index.docbook`

### Purpose
Dutch DocBook page for KDE System Settings module **“Bestanden zoeken”** (Baloo file search). It explains how users configure Baloo indexing behavior (what gets indexed, including content/hidden files, and folder-level include/exclude control).

### Important symbols / configuration surfaced
- Doc metadata:
  - `id="baloo"`, language via `lang="&language;"` with Dutch entity include.
  - `date` = `2023-01-30`, `releaseinfo` = `Plasma 5.27`.
- UI/config concepts documented:
  - Toggle for enabling/disabling Baloo-based file search (`Bestand zoeken`).
  - `Ook bestandsinhoud indexeren` (index file contents).
  - `Verborgen bestanden en mappen indexeren` (index dotfiles/dotdirs).
  - Folder-specific indexing list (`Mapspecifieke configuratie`) with per-item mode:
    - `Indexeren` vs `Niet indexeren`.
  - Actions:
    - Remove entry (trash button).
    - `Start met indexeren van een map...` / `Stop met indexeren van een map...`.
- Default behavior described:
  - Indexes `$HOME` by default.
  - Removable media not indexed by default unless exclusion is explicitly removed.

### Dependencies
- KDE DocBook toolchain and entities (`kdedbx45.dtd`, entity refs like `&systemsettings;`, `&krunner;`, `&dolphin;`, `&kde;`, `&plasma;`, `&eg;`).
- Functional dependency on Baloo service behavior and KDE UI labels matching this text.
- External reference: KDE Community wiki link for advanced Baloo configuration.

### Integration role
- End-user documentation in localized (`po/nl`) Plasma desktop docs.
- Connects System Settings UI controls to Baloo indexing behavior and related KDE entry points (panel search widget, KRunner, Dolphin).

### Risks / maintenance concerns
- Version staleness risk: tied to Plasma 5.27; UI labels or defaults may drift in newer Plasma versions.
- External wiki link may change or diverge from shipped behavior.
- Localization consistency risk if upstream English source changes and Dutch translation lags.
- Minor text quality issues visible (e.g., spelling/grammar) could reduce clarity for users.

### Study notes
- Treat this as **user-facing behavior contract documentation**, not implementation logic.
- For cross-checking accuracy, compare with:
  1. Current Baloo KCM UI strings.
  2. Upstream English DocBook source for the same module.
  3. Actual default indexing rules in current Baloo/KCM behavior.

