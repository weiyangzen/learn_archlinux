# Research: sources/desktop/plasma-workspace/po/sv/docs/kcontrol/fonts/index.docbook

Source group: `group-013039-ee871594e153`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/sv/docs/kcontrol/fonts/index.docbook`

**Purpose**
- Swedish DocBook user documentation for KDE/Plasma Fonts KCM (`kcm_fonts`), explaining how desktop/UI font groups and rendering settings are configured.
- Targets end users, not developers; describes UI behavior and expected effects after applying settings.

**Important symbols/configuration**
- Doc metadata and structure:
- `article id="fonts"`, `sect1 id="kcm_fonts"`, `sect2 id="fonts-aa"`, `sect2 id="fonts-dpi"`.
- `date` = `2021-04-09`, `releaseinfo` = `Plasma 5.20`.
- Language/entity setup via DocBook entities and Swedish include (`<!ENTITY % Swedish "INCLUDE">`).
- Font groups documented: `Allmänt`, `Med fast breddsteg`, `Liten`, `Verktygsrad`, `Meny`, `Namnlist`, `Aktivitetsfält`, `Skrivbord`.
- Key UI actions/options:
- `Välj...`, `Justera alla teckensnitt...`, `Visa bara teckensnitt med fast bredd`.
- Antialiasing controls: enable flag, exclude-range option, subpixel rendering type, hinting style, forced DPI.
- Runtime/system command mentioned: `xdpyinfo | grep resolution` for checking X server DPI.
- Assets referenced: `main.png`, `adjust-all.png`.

**Dependencies**
- KDE DocBook DTD: `dtd/kdedbx45.dtd`.
- KDE doc entity set (`&kde;`, author/mail entities, `&Qt;`, `&language;`).
- Linked external concepts via Wikipedia URLs (subpixel rendering, font hinting, DPI).
- Assumes platform support from display server and Qt font stack.

**Integration role**
- Part of localized help content under `po/sv/docs`, tied to Plasma workspace settings documentation.
- Serves as Swedish translation layer for the Fonts control module help page and screenshots.

**Risks**
- Version drift: content is explicitly for Plasma 5.20 and may not match newer UI/workflows.
- Platform drift: DPI guidance is X-server-centric; may be less applicable in Wayland-first setups.
- Minor editorial duplication: “Visa bara teckensnitt med fast bredd” explanation appears twice.
- Terminology consistency risk across Swedish locale strings (UI labels must stay aligned with actual translated UI).

**Study notes**
- Compare with current upstream English source for semantic drift before updating translations.
- Verify that referenced screenshot filenames still exist and match current UI.
- If modernizing, audit wording around display server assumptions and restart behavior for settings application.

