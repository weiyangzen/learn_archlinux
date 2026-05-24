# Research: sources/desktop/mutter/po/nn.po

Source group: `group-011606-a40f191c11b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/po/nl.po`

- **Purpose**
  - Dutch (`nl`) localization catalog for Mutter UI/CLI strings: keybinding labels, GSettings schema descriptions, Wayland/Xwayland options, monitor/device text, MDK UI, and runtime diagnostics.

- **Important symbols/configuration**
  - PO header is current (`POT-Creation-Date: 2026-04-02`, `PO-Revision-Date: 2026-04-19`), with `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Uses gettext markers that must stay structurally correct: `#, c-format`, `msgctxt`, accelerator underscores (`_`), and XML entities.
  - Contains policy/security-sensitive schema text (experimental features, Xwayland grab rules, byteswapped clients, scaling factor).
  - Includes tokenized placeholders like `@XWAYLAND_GRAB_DEFAULT_ACCESS_RULES@` that must remain unchanged.

- **Dependencies**
  - Depends on gettext/msgfmt toolchain and upstream Mutter source `msgid` stability.
  - Bound to strings from `data/*.xml`, `*.gschema.xml.in`, `src/*`, and `mdk/*` references.

- **Integration role**
  - Provides Dutch runtime UX for GNOME/Mutter components; likely compiled into locale binaries and consumed by Mutter and related UI surfaces.
  - Also serves as translator-facing history via many `#~` obsolete entries.

- **Risks**
  - Very large catalog increases drift risk when upstream msgids change.
  - Placeholder/format mistakes (`%s`, `%d`, `%i`, XML entities, accelerator markers) can break runtime formatting or shortcuts.
  - Obsolete backlog (`#~`) may hide regressions during future sync/review.
  - Terminology consistency risk across old/new domains (Metacity-era wording vs modern Mutter/Wayland terms).

- **Study notes**
  - High-value review areas: schema docs, keyboard shortcut labels, and c-format diagnostics.
  - Validate with `msgfmt --check` and accelerator collision checks in UI contexts.
  - Compare with current POT to quantify untranslated/fuzzy/stale segments before functional i18n changes.

---

## `sources/desktop/mutter/po/nn.po`

- **Purpose**
  - Norwegian Nynorsk (`nn`) translation catalog, largely for **older Metacity-era** strings (window manager UI, theme parser, GConf settings, legacy keybindings/errors).

- **Important symbols/configuration**
  - Header is old (`POT-Creation-Date: 2008-04-04`, `PO-Revision-Date: 2009-06-16`), indicating this file is not aligned with modern Mutter cadence.
  - Heavy use of `#, c-format`, keyboard accelerator markers, and many long schema/help texts.
  - References legacy paths and concepts (`../src/metacity.schemas.in.h`, GConf, Metacity dialogs/theme viewer).

- **Dependencies**
  - Depends on gettext and historical Metacity msgids; compatibility depends on whether build/packaging still includes this domain/file.
  - If included in modern builds, mapping relies on msgid continuity from old sources.

- **Integration role**
  - Primarily archival/legacy localization content; may still supply strings where old msgids persist.
  - Acts as linguistic fallback/history but appears weakly integrated with current Mutter feature set.

- **Risks**
  - Major staleness risk: terminology and technical behavior docs can diverge from current Mutter/Wayland reality.
  - Old configuration model references (GConf) can mislead users if surfaced.
  - Long formatted strings increase chance of placeholder or punctuation mismatches.
  - Mixed-language quality inconsistencies and typo artifacts suggest limited recent QA.

- **Study notes**
  - Treat as legacy debt candidate: verify whether it is still built/shipped.
  - If active, prioritize modernization against current POT and remove/reconcile obsolete Metacity-specific guidance.
  - Run strict format checks and targeted review for schema/documentation strings before relying on it for current UX.

