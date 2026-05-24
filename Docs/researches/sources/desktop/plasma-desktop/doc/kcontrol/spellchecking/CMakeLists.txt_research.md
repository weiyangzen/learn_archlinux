# Research: sources/desktop/plasma-desktop/doc/kcontrol/spellchecking/CMakeLists.txt

Source group: `group-011807-0b8aea3a1079`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/doc/kcontrol/spellchecking/CMakeLists.txt`

**Purpose**
- Build/install rule for the Spell Checker handbook page in Plasma Desktop docs.

**Important symbols / configuration**
- `kdoctools_create_handbook(...)`: KDE Docs macro that processes `index.docbook` and installs generated help content.
- `INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en`: installs into bundled English docs path.
- `SUBDIR kcontrol/spellchecking`: places docs under the KControl spellchecking section.

**Dependencies**
- KDE build tooling with KDocTools available.
- `index.docbook` in the same doc directory.

**Integration role**
- Connects this DocBook source into the overall KDE/Plasma documentation install tree so Help Center can find it.

**Risks**
- Hardcoded `en` destination means this file itself only wires English install path; translations depend on broader i18n doc pipeline.
- If macro/tooling versions change, doc generation/install could fail at configure/build time.

**Study notes**
- Verify where `KDE_INSTALL_DOCBUNDLEDIR` resolves in this repo’s build config.
- Check other `doc/kcontrol/*/CMakeLists.txt` for consistent handbook macro usage.

---

## `sources/desktop/plasma-desktop/doc/kcontrol/spellchecking/index.docbook`

**Purpose**
- User-facing handbook article describing global spell-check configuration in KDE Plasma (Sonnet-based settings).

**Important symbols / configuration**
- DocBook header uses KDE DTD: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`.
- Entity bindings:
  - `kappname` mapped to `&sonnet;`.
  - language handling via `&language;` and `English` entity include.
- Metadata:
  - `<date>2021-04-08</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`.
- Core option descriptions:
  - default dictionary/language selection,
  - language autodetection,
  - automatic spell checking,
  - skip uppercase words,
  - skip run-together words,
  - ignored words add/remove workflow.

**Dependencies**
- KDE DocBook entity sets (`&kde;`, `&sonnet;`, `&eg;`, mouse/button entities, etc.).
- External spell backends referenced in text: Aspell, Hspell, Hunspell, with language dictionaries installed.

**Integration role**
- Provides the canonical help text for the KControl spellchecking module; complements runtime Sonnet UI by documenting defaults and behavior.

**Risks**
- Potential doc drift: metadata says Plasma 5.20 (older), behavior may differ in newer Plasma/Sonnet.
- Minor grammar/wording issues (“will be check”, “Misspelled will have...”) can reduce polish/translatability clarity.
- External URLs may become stale over time.

**Study notes**
- Cross-check each described option against current Sonnet/KCM UI to detect obsolete text.
- Review translator comments/entities and i18n workflow if updating wording.
- If modernizing, keep option names exactly aligned with UI labels to avoid support confusion.

