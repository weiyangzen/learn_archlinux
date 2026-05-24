# Research: sources/desktop/gnome-shell/po/zh_CN.po

Source group: `group-010299-328331980fb3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/po/zh_CN.po`

**Purpose**
- Simplified Chinese (`zh_CN`) localization catalog for GNOME Shell and bundled subprojects (extensions app/tool, gvc, portal helper, etc.).
- Maps upstream English `msgid` strings to runtime UI/CLI Chinese strings via gettext.

**Important symbols/configuration**
- Header metadata is current-looking:
  - `Project-Id-Version: gnome-shell master`
  - `POT-Creation-Date: 2026-04-27`
  - `PO-Revision-Date: 2026-05-05`
  - `Plural-Forms: nplurals=1; plural=0;` (Chinese single plural form)
- Uses gettext markers heavily:
  - `msgctxt` for disambiguation (e.g., `search-result`, `button`, `title`)
  - `msgid_plural` with `msgstr[0]`
  - format flags like `javascript-format`, `c-format`, `no-c-format`
- Contains both active entries and many `#~` obsolete entries (history/back-compat trace, not active translations).

**Dependencies**
- Depends on gettext tooling (`xgettext/msgmerge/msgfmt`) and GNOME Shell i18n loading.
- Source references show coupling to:
  - JS UI modules (`js/ui/*`, `js/gdm/*`, `js/misc/*`)
  - schema/XML/desktop/UI files (`data/*.xml`, `.gschema.xml.in`, `.desktop`, `.ui`)
  - C sources (`src/*.c`)
  - subprojects (`subprojects/extensions-*`, `subprojects/gvc`).

**Integration role**
- Central locale surface for shell UX, login/auth prompts, quick settings, screenshots, network/power dialogs, extension management, CLI tool messages.
- Ensures consistency across core shell and extension tooling in the `zh_CN` locale.

**Risks**
- Translation drift/terminology inconsistency risk due to very large scope and mixed domains (UI + CLI + schema descriptions).
- Format-string safety risk if placeholders (`%s/%d`, time/date patterns) are mistranslated.
- Obsolete block (`#~`) increases maintenance noise; easy to confuse active vs retired strings.

**Study notes**
- This file is actively maintained and broad in coverage; treat it as the authoritative modern Chinese catalog.
- Good candidate for automated checks:
  - `msgfmt --check-format`
  - fuzzy/obsolete ratio tracking
  - glossary consistency checks for recurring terms (e.g., “快速设置/概览/扩展/录屏”).

---

## `sources/desktop/gnome-shell/po/zh_HK.po`

**Purpose**
- Traditional Chinese (Hong Kong) localization catalog for GNOME Shell, but snapshot appears from an older GNOME Shell era.

**Important symbols/configuration**
- Header indicates staleness:
  - `Project-Id-Version: gnome-shell 3.3.90`
  - `POT-Creation-Date: 2015-11-03`
  - `PO-Revision-Date: 2014-08-19` (older than POT)
- `Plural-Forms: nplurals=1; plural=0;` (Chinese plural model).
- Numerous `#, fuzzy` markers and some untranslated/empty `msgstr`.
- Legacy reference style (`../data/...in.h`) suggests old intltool extraction pipeline.

**Dependencies**
- Same gettext pipeline, but tied to older source layout and string set.
- References include components historically present/renamed in older GNOME Shell versions (indicates outdated dependency map).

**Integration role**
- Intended zh_HK locale support for shell UI and system dialogs.
- In current repo context, likely archival/legacy or partially maintained rather than production-grade parity with `zh_CN`.

**Risks**
- High regression risk if used as-is for modern builds:
  - stale strings vs current code paths
  - fuzzy/untranslated entries degrade UX quality
  - outdated terminology and mixed conventions
- Potential mismatch with current source domains and modern features (quick settings, newer dialogs, extension tooling evolution).

**Study notes**
- Treat as legacy catalog requiring major refresh, not incremental polish.
- Practical recovery path:
  - rebase against current POT, resolve fuzzies, then fill missing translations
  - prioritize high-visibility modules (login/session/network/quick settings)
  - run strict format checks to catch placeholder/date-format issues early.

