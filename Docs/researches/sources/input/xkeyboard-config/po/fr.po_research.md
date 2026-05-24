# Research: sources/input/xkeyboard-config/po/fr.po

Source group: `group-022823-e206b3d4927c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/xkeyboard-config/po/fr.po`

**Purpose**
- French gettext catalog for `xkeyboard-config`, translating keyboard model/layout/variant/option labels from `rules/base.xml` and `rules/base.extras.xml`.
- Provides localized strings shown to users when selecting XKB keyboard configurations.

**Important symbols / configuration**
- Standard PO header metadata is present and current (`Project-Id-Version: 2.46.99`, `POT-Creation-Date: 2026-02-04`, `PO-Revision-Date: 2026-02-12`, `Language: fr`, UTF-8).
- `Plural-Forms: nplurals=2; plural=(n>=2);` defines French plural logic.
- Core PO structure:
  - `msgid` = source English label.
  - `msgstr` = French translation.
  - `#:` = source reference (`rules/base.xml` / `rules/base.extras.xml` line anchors).
  - `#~` entries at end are obsolete/deprecated translations retained for history.

**Dependencies**
- Depends on gettext PO tooling and the upstream message template generated from XKB XML rule files.
- Semantically coupled to XKB rule identifiers and option names; translation accuracy relies on stable upstream msgids.

**Integration role**
- Acts as localization data, not logic.
- Used by gettext-aware consumers of `xkeyboard-config` metadata (keyboard settings UIs, desktop/system config tools) to render French labels for models, languages, variants, and behavior options.

**Risks / quality hotspots**
- High volume increases copy/paste drift risk; examples visible in snippet:
  - `Chicony KU-0420` translated as `Chicony KU-0108`.
  - `Right Alt+Right Shift` translated as `Ctrl droite + Maj. droite`.
  - `Right Alt is swapped with Right Win` translated as `Alt gauche échangé avec Win droite`.
- Terminology consistency issues (e.g., spacing/punctuation variants around modifiers like `Alt.`, `Ctrl`, `Verr. Maj.`).
- Obsolete `#~` strings can mislead reviewers if confused with active entries.

**Study notes**
- For audits, prioritize:
  - Modifier-key options (Alt/Ctrl/Shift/Win swaps) where directionality errors are common.
  - Nearby similar entries (same prefix families) for accidental duplication.
  - Active vs obsolete separation (`msgid` vs `#~ msgid`) before proposing fixes.
- This file is data-heavy and mechanically structured; automated lint/diff checks are likely more effective than manual full-pass review.

