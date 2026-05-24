# Research: sources/desktop/plasma-desktop/doc/kcontrol/kcmaccess/CMakeLists.txt

Source group: `group-011797-29ba7788c89e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/doc/kcontrol/kcmaccess/CMakeLists.txt`

**Purpose**
- Build/install wiring for the KCM Accessibility handbook documentation.

**Important symbols / configuration**
- `kdoctools_create_handbook(index.docbook INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en SUBDIR kcontrol/kcmaccess)`
- Source doc entrypoint is `index.docbook`.
- Install target is English docs under KDE bundled doc dir, subpath `kcontrol/kcmaccess`.

**Dependencies**
- KDE CMake tooling, specifically KDocTools (`kdoctools_create_handbook` macro).
- `KDE_INSTALL_DOCBUNDLEDIR` variable from KDE install path config.
- Depends on presence/validity of `index.docbook`.

**Integration role**
- Connects this doc module into the Plasma desktop docs installation pipeline so Help/handbook content can be packaged and shipped.

**Risks**
- Hardcoded `en` destination may require parallel handling for translations elsewhere.
- If `index.docbook` structure breaks DocBook validation, build/install docs can fail.

**Study notes**
- Minimal file by design; all semantic content lives in DocBook.
- Useful anchor when tracing how KCM docs are surfaced in packaged KDE docs.


## FILE: `sources/desktop/plasma-desktop/doc/kcontrol/kcmaccess/index.docbook`

**Purpose**
- End-user handbook for Plasma Accessibility KCM (`kcmaccess`), documenting features and settings across ten tabs.

**Important symbols / configuration**
- Doc identity: `<article id="kcmaccess" ...>`.
- Metadata: `<date>2026-05-10</date>`, `<releaseinfo>Plasma 6.6</releaseinfo>`.
- Section anchors used for intra-doc linking and likely UI/help deep links:
  - `access-zoom`, `access-bell`, `access-modifier-keys`, `access-keyboard-filters`, `mouse-navigation`, `access-activation-shortcuts`, `access-screenreader`, `access-color-blindness`, `access-invert`, `access-shake-pointer`.
- Accessibility features documented include KWin/compositor-level effects (zoom, invert, color correction), keyboard aids (sticky/slow/bounce keys), mouse keys, and screen reader setup.
- Explicit platform note: zoom scroll gestures are “only available on Wayland.”

**Dependencies**
- DocBook DTD and KDE entities (`kdedbx45.dtd`, entities like `&plasma;`, `&kwin;`, `&Meta;`).
- External runtime tools referenced for screen reader flow: `speech-dispatcher`, `spd-say`, `espeak`, Orca.
- Feature behavior depends on Plasma/KWin capabilities and session type (Wayland note).

**Integration role**
- Primary user-facing documentation for System Settings → Accessibility module.
- Acts as canonical descriptive layer for KCM options and expected behavior, complementary to implementation in Plasma/KWin/input stack.

**Risks**
- Potential doc/UI drift: labels/options may change in code but remain stale here.
- Known incompleteness is visible in commented TODO blocks (missing explanations for some locking key/notification options).
- Some statements are broad/high-level and may need precision checks against implementation limits.
- External links/tool names can age (e.g., screen reader setup steps).

**Study notes**
- Good map for enumerating Accessibility KCM surface area and terminology.
- Section IDs are useful for cross-referencing help links and testing coverage per tab.
- Commented gaps indicate priority areas for future doc maintenance.

