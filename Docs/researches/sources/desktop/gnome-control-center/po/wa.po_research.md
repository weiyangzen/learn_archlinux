# Research: sources/desktop/gnome-control-center/po/wa.po

Source group: `group-010179-06eecdbf60f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-control-center/po/wa.po`

- **Purpose**: Walloon (`wa`) gettext catalog for GNOME Control Center-era strings (also includes strings from related components like `gnome-settings-daemon`, `typing-break`, `vfs-methods`).
- **Important symbols/config**:
  - PO header metadata is old (`Project-Id-Version: 1.5.5`, `PO-Revision-Date: 2003`) vs POT creation in 2005.
  - Uses standard PO markers: `msgid`, `msgstr`, source refs `#:`, flags like `#, fuzzy`, `c-format`, plural blocks (`msgid_plural` + `msgstr[n]`).
  - Many entries are empty `msgstr ""`; no explicit `Plural-Forms` header is visible.
- **Dependencies**:
  - GNU gettext toolchain (`msgfmt`, runtime gettext lookup).
  - Upstream extraction/merge flow from C/Glade/schema sources.
- **Integration role**:
  - Runtime locale payload for `wa`; unresolved/fuzzy entries fall back to English or lower-confidence translations.
  - Acts as a cross-module localization surface, not just one capplet.
- **Risks**:
  - High untranslated/fuzzy density; likely inconsistent UX language coverage.
  - Stale catalog relative to source evolution can leave obsolete wording.
  - Potential plural/format validation gaps (especially with missing explicit `Plural-Forms`).
- **Study notes**:
  - Prioritize `msgfmt --check --check-format` and fuzzy triage.
  - Compare against current POT to quantify drift and missing coverage.
  - Audit plural entries and add/verify `Plural-Forms` for Walloon policy.

## FILE: `sources/desktop/gnome-control-center/po/xh.po`

- **Purpose**: Xhosa (`xh`) gettext catalog for the same GNOME Control Center message domain/scope.
- **Important symbols/config**:
  - Header includes `Plural-Forms: nplurals=2; plural=n!=1;` (good baseline).
  - Broad coverage with many translated UI/error strings; still contains `#, fuzzy` entries and some empty translations.
  - Uses format-sensitive entries (`c-format`, `%s`, `%d`) and plural blocks.
- **Dependencies**:
  - Same gettext/i18n pipeline as `wa.po`; tied to extracted strings from capplets/daemon/libs.
- **Integration role**:
  - Provides substantially localized Xhosa UI for desktop settings components.
  - Serves both interactive labels and operational/error diagnostics.
- **Risks**:
  - Fuzzy entries may ship with semantically weak translations.
  - A few strings appear awkward/truncated in phrasing, indicating QA debt.
  - Format placeholder integrity must be checked to avoid runtime formatting faults.
- **Study notes**:
  - Run automated format/plural checks (`msgfmt --check-format`).
  - Review fuzzy + empty strings first (highest user-visible quality impact).
  - Spot-check long technical error messages for clarity and completeness in Xhosa.

