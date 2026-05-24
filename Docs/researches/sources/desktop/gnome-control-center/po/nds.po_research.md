# Research: sources/desktop/gnome-control-center/po/nds.po

Source group: `group-010175-854ec2c302ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-control-center/po/mn.po`

- **Purpose**: Mongolian localization catalog for older GNOME Control Center (GNOME 2 era), covering many capplets (`about-me`, `background`, `keyboard`, `mouse`, `network`, `theme-switcher`, `sound`, `windows`, `typing-break`, etc.).
- **Important symbols/config**:
  - Standard PO header fields: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language: mn`.
  - Plural rule: `nplurals=2; plural=(n != 1);`.
  - Heavy use of `#, c-format` and plural blocks (`msgid_plural` + `msgstr[0/1]`), so `%s/%d/%u` correctness is required.
  - Contains accelerator-marked strings (`_`) and markup (`<b>`, `<span>`) that must remain structurally valid.
- **Dependencies**:
  - Gettext/msgfmt pipeline; source strings originate from C files, Glade headers, desktop templates, schema headers.
  - Runtime consumers include `gnome-control-center` capplets and `gnome-settings-daemon` components.
- **Integration role**: Provides UI/error/help text in Mongolian for both control-center shell flows and subsystem dialogs (XKB, proxy, theme installer, sound, typing break).
- **Risks**:
  - Very old catalog (`2006`) likely diverges from newer source; potential stale strings and terminology drift.
  - Formatting/markup/accelerator breakage risk if translators alter `%` placeholders or mnemonic underscores.
  - Header looks slightly inconsistent (`Plural-Forms` line includes `X-Generator` text), worth validating with `msgfmt --check`.
- **Study notes**:
  - Good file to map legacy GNOME settings architecture (GConf, Bonobo, XKB/XRandR paths) through translatable surfaces.
  - Useful for identifying historical UX wording and module boundaries via `#:` source references.

### `sources/desktop/gnome-control-center/po/nds.po`

- **Purpose**: Low German localization for GNOME Control Center `gnome-2-28` (2009), spanning newer UI stack (`.ui` files) plus shell/libslab integration.
- **Important symbols/config**:
  - Header indicates `Project-Id-Version: gnome-control-center gnome-2-28`, `Language: nds`, and plural rule `nplurals=2; plural=(n!=1);`.
  - Includes many modules absent/older in `mn.po`: fingerprint login, appearance capplet split, XRandR display capplet, shell/common tasks, font-viewer path changes.
  - Large number of untranslated entries (`msgstr ""`), including security/auth/fingerprint flows.
  - Contains many `c-format` strings and schema/help text requiring exact token preservation.
- **Dependencies**:
  - Gettext/msgfmt + intltool extraction from C, `.ui`, `.desktop.in`, `.schemas.in`, XML keybinding files.
  - Runtime ties to `gnome-control-center` shell, capplets, and helper libs (`libslab`, `libwindow-settings`, font viewer).
- **Integration role**: Locale pack for `nds` users; also a coverage indicator of which GNOME 2.28 features were exposed to translation.
- **Risks**:
  - Incomplete localization can cause mixed-language UX, especially in critical dialogs (password/fingerprint/errors).
  - Potential translator QA gaps on accelerators and markup consistency across `.ui` labels.
  - `c-format` and plural handling errors would be runtime-visible or fail at build-time checks.
- **Study notes**:
  - Strong artifact for migration analysis: shows transition from older Glade/header-generated strings to `.ui`-centric translation units.
  - Useful for locating feature introductions (fingerprint auth, “Get more themes/backgrounds online”, shell task model).

