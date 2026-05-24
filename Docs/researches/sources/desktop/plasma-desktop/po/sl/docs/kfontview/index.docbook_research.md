# Research: sources/desktop/plasma-desktop/po/sl/docs/kfontview/index.docbook

Source group: `group-012280-58f76c0f2606`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/sl/docs/kfontview/index.docbook`

**Purpose**
- Slovenian DocBook user documentation for `kfontview` (KDE Font Viewer), focused on preview and installation workflows.
- Acts as localized help content for Plasma-era docs (`releaseinfo: Plasma 5.12`, dated `31.08.2018`).

**Important symbols / configuration**
- DocBook prolog uses KDE DTD: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN` with `dtd/kdedbx45.dtd`.
- Entity toggles: `% addindex "IGNORE"` and `% Slovenian "INCLUDE"` control indexing/language inclusion behavior.
- `<article id="kfontview" lang="&language;">` relies on shared entity resolution for language.
- Metadata fields are present and meaningful for tooling: `<title>`, `<authorgroup>`, translator credit, `<date>`, `<releaseinfo>`, `<keywordset>`.
- Cross-doc/system links and UI labels are encoded with KDE/DocBook tags (`&kfontview;`, `&systemsettings;`, `<guilabel>`, `<guibutton>`, `<ulink>`).

**Dependencies**
- KDE documentation toolchain that resolves custom entities (`&kfontview;`, `&TrueType;`, `&UNIX;`, etc.) and KDE DocBook DTD.
- External help target: `help:/kcontrol/fontinst/index.html` (Font Management module docs).
- Screenshot asset dependency: `kfontview.png` referenced via `<imagedata fileref="kfontview.png">`.
- Mentions integration with Ark (`&ark;`) for archive handling in user workflow.

**Integration role**
- Localized end-user help page within Plasma Desktop documentation tree (`po/sl/docs/...`).
- Complements System Settings “Upravljanje pisav” (Font Management) by documenting when to use standalone `kfontview` vs module-based management.
- Explains preview modes (standard, all glyphs, Unicode block/script, custom text), install scope (personal/system), and post-install behavior (restart apps).

**Risks / maintenance concerns**
- Potential staleness: content tied to Plasma 5.12 and 2018; UI labels/workflows may have changed.
- Commented `FIXME still valid?` indicates known uncertainty around deprecated/old Konqueror service workflow.
- Help URL and module path may drift across KDE versions, risking broken cross-links.
- Format-extension text has minor inconsistency risk (OpenType listing includes `ttf`; could confuse without context).
- If `kfontview.png` is missing/renamed, rendered docs degrade.

**Study notes**
- This file is translation-facing and structure-sensitive; preserve entities/tags while editing prose.
- For repo-wide research, compare with non-`po/sl` source language version to detect translation lag and obsolete sections.
- High-value verification points: link validity (`help:/...`), screenshot existence, and whether Unicode preview/tooltips still match current app behavior.

