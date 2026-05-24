# Research: sources/desktop/gnome-shell/po/km.po

Source group: `group-010274-1acac804d604`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-shell/po/kk.po`

**Purpose**
- Kazakh (`kk`) gettext catalog for GNOME Shell UI, dialogs, settings schemas, shell JS UI, C components, and extensions subprojects.
- Provides end-user localization across shell runtime, login/session flows, notifications, networking, power, accessibility, screenshots, and extensions tooling.

**Important symbols / configuration**
- Header metadata is current-era: `POT-Creation-Date: 2026-02-04`, `PO-Revision-Date: 2026-02-08`.
- Locale config: `Language: kk`, UTF-8, `Plural-Forms: nplurals=1; plural=0;`.
- Contains many format-sensitive entries: `#, javascript-format`, `#, c-format`, `no-c-format`, `msgctxt`, and plural `msgid_plural`.
- Includes active entries plus many `#~` obsolete entries (historical strings retained in file).

**Dependencies**
- gettext toolchain (`msgfmt`, `xgettext`-generated msgids).
- Upstream source strings referenced from GNOME Shell JS/C and XML schema/desktop files (`js/ui/*`, `src/*`, `data/*.xml`, `subprojects/extensions-*`).
- Build/runtime locale loading by GNOME Shell and sub-tools.

**Integration role**
- Central Kazakh translation layer for both:
  - Shell runtime UX (overview, quick settings, lock/login, notifications, network, date/time, screenshots).
  - Extensions app/tool UX (GUI + CLI help/errors/options).

**Risks**
- Placeholder safety risk (`%s`, `%d`, `%H:%M`, etc.) if translations drift from source formatting requirements.
- Search keyword lists (semicolon-separated) can affect discoverability if inconsistent.
- Obsolete `#~` block growth can increase maintenance noise and review difficulty.
- Mixed terminology consistency risk across shell core vs extensions subprojects.

**Study notes**
- Treat this file as high-coverage and actively maintained.
- Focus QA on format-string validation, plural handling, and D-Bus/schema technical terms.
- Prioritize checking high-impact flows: authentication, shutdown/restart dialogs, network prompts, screenshot/recording notifications.

---

## FILE: `sources/desktop/gnome-shell/po/km.po`

**Purpose**
- Khmer (`km`) gettext catalog for an older GNOME Shell snapshot (2014-era).
- Localizes classic shell components (message tray model, telepathy chat integration, older network/session UI vocabulary).

**Important symbols / configuration**
- Header dates indicate staleness: `POT-Creation-Date: 2014-04-22`, `PO-Revision-Date: 2014-04-03`.
- Uses legacy bug tracker URL (`bugzilla.gnome.org`) and old extracted reference style (`.in.h` paths).
- Locale config: UTF-8, `Plural-Forms: nplurals=1; plural=0;`.
- Contains many old module references (e.g., `telepathyClient`, old `messageTray` patterns) that differ from modern GNOME Shell structure.

**Dependencies**
- gettext-based localization pipeline.
- Source references tied to historical GNOME Shell code layout (`../js/...`, `../data/...`, `../src/...` from old tree conventions).

**Integration role**
- Acts as a legacy translation baseline for Khmer in this repository snapshot.
- Useful for historical comparison and migration, but likely not aligned with current upstream msgids/features.

**Risks**
- High drift risk against modern GNOME Shell strings/features.
- Potential missing coverage for new UI areas present in newer catalogs.
- Legacy terminology may be inconsistent with current GNOME wording and UX expectations.
- Format-string correctness still critical (`%s`, `%d`, date/time patterns), especially if reused during updates.

**Study notes**
- This file should be treated as an update candidate rather than current parity translation.
- Best next research step: diff against current POT/another up-to-date locale to quantify missing/new/removed msgids and modernization scope.

