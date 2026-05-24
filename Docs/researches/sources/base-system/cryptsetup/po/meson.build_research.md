# Research: sources/base-system/cryptsetup/po/meson.build

Source group: `group-001278-3efa85f0be5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/cryptsetup/po/ka.po`
- **Purpose:** Georgian (`ka`) gettext catalog for `cryptsetup`, covering user-facing messages from core library (`lib/*`), CLI tools (`src/*`), and SSH token plugin (`tokens/ssh/*`).
- **Important symbols/config:** Standard PO header fields (`Project-Id-Version: cryptsetup 2.8.0-rc1`, `POT-Creation-Date`, `PO-Revision-Date`, `Plural-Forms: nplurals=2; plural=(n != 1);`), many `#, c-format` entries, and many empty `msgstr ""` (untranslated) entries.
- **Dependencies:** GNU gettext toolchain (`msgfmt`, `msgmerge`), source msgids extracted from cryptsetup C sources, and runtime locale loading by libc/gettext.
- **Integration role:** Supplies Georgian UI text at runtime when locale is `ka`; untranslated strings fall back to msgid (English).
- **Risks:** Large untranslated surface, possible format-placeholder mismatch risk in translated `c-format` strings, and mixed translation quality across old/new messages.
- **Study notes:** Prioritize `msgfmt --check --check-format ka.po`, then fill empty `msgstr` blocks and re-run merge against latest POT to reduce fallback English output.

### `sources/base-system/cryptsetup/po/meson.build`
- **Purpose:** Meson wiring for NLS installation in the `po/` subtree.
- **Important symbols/config:** `get_option('nls')`, `i18n = import('i18n')`, `i18n.gettext(meson.project_name(), preset: 'glib', data_dirs: '.', install: true)`.
- **Dependencies:** Meson i18n module and gettext infrastructure during build/install.
- **Integration role:** Enables compilation/installation of locale catalogs only when `-Dnls=true`; binds textdomain to `meson.project_name()`.
- **Risks:** If `nls` is disabled, all translations are skipped; incorrect textdomain/project name alignment would prevent runtime lookup.
- **Study notes:** Confirm top-level Meson `project()` name matches runtime gettext domain expected by cryptsetup.

### `sources/base-system/cryptsetup/po/nl.po`
- **Purpose:** Dutch (`nl`) gettext catalog for cryptsetup user messages.
- **Important symbols/config:** Header indicates older base (`Project-Id-Version: cryptsetup-2.3.0-rc0`, 2020 dates), many `#, fuzzy` markers, legacy source references (including older `cryptsetup_reencrypt.c` paths), and some obsolete `#~` entries.
- **Dependencies:** Same gettext pipeline as other PO files; relies on periodic `msgmerge` to stay aligned with current POT.
- **Integration role:** Provides Dutch UI text where translations exist and are accepted; fuzzy/untranslated entries degrade to defaults.
- **Risks:** High drift from modern source tree, fuzzy translations may be semantically stale, and old msgids suggest incomplete sync with newer cryptsetup versions.
- **Study notes:** Run `msgmerge` against current POT, clear/confirm fuzzy entries, prune obsolete entries, then validate with `msgfmt --check-format` before release.

