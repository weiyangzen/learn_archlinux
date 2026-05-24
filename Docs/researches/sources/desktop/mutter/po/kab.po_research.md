# Research: sources/desktop/mutter/po/kab.po

Source group: `group-011598-4eedc2d3cb7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/po/kab.po`
- **Purpose:** Kabyle localization catalog for Mutter UI, keybinding labels, GSettings descriptions, runtime messages, and CLI/help text.
- **Important symbols/configuration:** Standard PO header plus Kabyle locale metadata (`Language: kab`, `Plural-Forms: nplurals=2; plural=n>1;`, Damned Lies `X-DL-*` fields). Source references span `data/*.xml`, `org.gnome.mutter*.gschema.xml.in`, and `src/*`.
- **Dependencies:** Gettext PO toolchain (`xgettext/msgmerge/msgfmt`), Mutter source msgids, GNOME translation workflow.
- **Integration role:** Feeds compiled `kab` message catalog used by Mutter/related components at runtime for translated strings.
- **Risks:** Appears partially inconsistent/outdated (example: “Move window to workspace 4” translated same as workspace 3; “Workspaces only on primary” description appears copied from dynamic-workspace text). POT/PO dates are 2024, so likely behind newer source strings.
- **Study notes:** Good file to audit for semantic drift in long schema descriptions and keybinding numerals; run `msgfmt --check` and targeted linguistic QA on duplicated/near-duplicate entries.

## FILE: `sources/desktop/mutter/po/kk.po`
- **Purpose:** Kazakh localization for current Mutter surface, including core compositor/window-manager strings and Mutter Development Kit (MDK) UI.
- **Important symbols/configuration:** Header reflects recent sync (`POT-Creation-Date: 2026-02-28`, `PO-Revision-Date: 2026-03-04`). Includes newer domains such as per-output luminance and Xwayland scaling-factor settings.
- **Dependencies:** Same gettext pipeline; tied to msgids from `data/`, `src/`, and `mdk/` sources.
- **Integration role:** Runtime translation coverage for both end-user WM behavior and developer-facing MDK dialogs/menus.
- **Risks:** Large `#~` obsolete block indicates substantial historical churn; if not curated, maintainers can miss real regressions among active entries.
- **Study notes:** This file is a useful “modern baseline” for feature coverage comparison against older locales (especially MDK and new Wayland/Xwayland options).

## FILE: `sources/desktop/mutter/po/kn.po`
- **Purpose:** Kannada translation file from older Mutter/Metacity era, covering legacy WM strings, theme parser errors, and classic X11 paths.
- **Important symbols/configuration:** Very old metadata (`POT-Creation-Date: 2014-09-02`), legacy source refs like `../data/*.xml.in.h` and `../src/...`, old GNOME Bugzilla URL, many historical entries and large obsolete section.
- **Dependencies:** Legacy gettext extraction format and older source tree layout.
- **Integration role:** Primarily historical/legacy localization data; likely incomplete for modern Mutter features unless refreshed.
- **Risks:** High staleness and mismatch risk with current code paths; terminology and feature set are pre-Wayland/modern-MDK in many areas.
- **Study notes:** Treat as migration candidate: rebase with current POT, preserve still-valid translations, and revalidate high-volume parser/error strings for current source compatibility.

## FILE: `sources/desktop/mutter/po/ko.po`
- **Purpose:** Korean localization for current Mutter, including navigation/system/window keybindings, GSettings descriptions, Wayland/Xwayland controls, MDK UI, and runtime diagnostics.
- **Important symbols/configuration:** Current translator activity through 2026; includes modern strings (luminance, Xwayland scaling, MDK). `PO-Revision-Date` is blank in header.
- **Dependencies:** Gettext + Mutter `data/`, `src/`, and `mdk/` msgid sources.
- **Integration role:** Production-facing locale for both desktop behavior and developer toolkit surfaces.
- **Risks:** At least one semantic contradiction vs source text in experimental-feature description (`autoclose-xwayland` restart requirement translated oppositely). Overlay-description translation also appears to contain unrelated “tab popup” wording, suggesting carryover artifact.
- **Study notes:** Prioritize QA on long explanatory schema strings (most error-prone), not just short labels; verify no meaning flips in security/behavior-sensitive options.

