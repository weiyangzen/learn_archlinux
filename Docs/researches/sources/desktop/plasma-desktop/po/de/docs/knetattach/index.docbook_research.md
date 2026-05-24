# Research: sources/desktop/plasma-desktop/po/de/docs/knetattach/index.docbook

Source group: `group-012012-c69c0f0540ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/de/docs/knetattach/index.docbook`

### Purpose
German DocBook manual for `knetattach` (KDE “Network Folder Wizard”), describing how users add remote folders (WebDAV, FTP, Samba/Windows shares, SSH) and access them via `remote:/` in Dolphin/Konqueror.

### Important symbols and configuration
- DocBook + KDE DTD setup:
  - `<!DOCTYPE book ... "dtd/kdedbx45.dtd">`
  - Entities: `kappname` (`&knetattach;`), `package` (`kdebase`), `%German "INCLUDE"`, `%addindex "IGNORE"`.
- Book metadata:
  - `id="knetattach"`, `lang="&language;"`.
  - Release marker: `Plasma 5.3`, date `2015-04-10`.
- KDE entity-heavy text:
  - UI/app entities like `&kde;`, `&konqueror;`, `&dolphin;`, `&FTP;`, `&Samba;`.
- Indexed docs wiring:
  - `&documentation.index;` at end.
- Static assets:
  - Multiple screenshot references (`screenshot.png` … `screenshot4.png`).

### Dependencies
- KDE documentation toolchain that resolves KDE entities and `kdedbx45.dtd`.
- Localized entity files (`entities/general.entities`, language user entities) implied by comments.
- Screenshot image files must exist alongside doc resources for full render.

### Integration role
- Part of `po/de` localized documentation set for Plasma Desktop.
- User-facing help content likely packaged into KDE Help Center / app handbook system.
- Complements runtime wizard behavior by documenting fields, flow, and `remote:/` virtual folder usage.

### Risks and quality issues
- Potentially stale product metadata (`kdebase`, Plasma 5.3-era wording) vs newer Plasma behavior.
- Historical note in comments (“in kde 4 no application any more”) suggests legacy migration context; may confuse maintainers.
- Translator email typo inconsistency:
  - header uses `boegel.thomas@gmx.de`
  - credits use `boegel.thomas@gnx.de` (likely incorrect).
- Minor language/wording quality issues (e.g., “lassen Sich” capitalization) may need localization QA.
- Functional docs may drift from actual UI labels/options over time.

### Study notes
- This file is documentation-only; no executable logic.
- Best maintenance checks:
  - Validate against current `knetattach` UI/options.
  - Verify all referenced screenshots and entity definitions resolve.
  - Compare with upstream English source to detect translation drift.
- If doing repo-wide source research, treat this as a localization artifact with high user impact but low code risk.

