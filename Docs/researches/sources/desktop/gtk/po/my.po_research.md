# Research: sources/desktop/gtk/po/my.po

Source group: `group-010684-9ad658ed6ce5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/my.po`

- **Purpose**
  - Burmese (`my`) gettext catalog for GTK/GDK UI strings, errors, CLI help, print dialogs, file chooser, input methods, and stock labels.
  - Maps `msgid` (source English) to `msgstr` (localized Burmese) for runtime internationalization.

- **Important symbols / configuration**
  - Header metadata: `Project-Id-Version: gtk+`, language `my`, UTF-8 encoding.
  - `Plural-Forms: nplurals=1; plural=0;` (Burmese treated as single plural form).
  - Uses gettext constructs heavily:
    - `msgctxt` for disambiguation (e.g., `keyboard label`, `Stock label`, `paper size`).
    - `#, c-format` entries requiring strict placeholder preservation (`%s`, `%d`, `%1$s`).
    - `#, fuzzy` markers indicating uncertain/outdated translations.
    - Obsolete strings kept as `#~ msgid/...`.

- **Dependencies**
  - GTK/GDK string extraction pipeline (`xgettext`/POT updates).
  - Gettext/libintl runtime loading compiled `.mo` output.
  - Source references point to many GTK subsystems (`gtkfilechooser*`, `gtkprint*`, `gdk*`, input modules, print backends).

- **Integration role**
  - Central localization asset consumed across desktop UI flows.
  - Affects correctness/usability of keyboard labels, menu mnemonics (`_`), print/file workflows, and diagnostic messages.

- **Risks / quality issues observed**
  - Multiple `fuzzy` entries remain; likely not production-final.
  - Some untranslated/empty `msgstr` remain.
  - Semantic mistranslations appear in places (example pattern: affirmative/negative inversion in option help text).
  - Plural handling inconsistency risk: header says `nplurals=1` but at least one plural entry shows multiple `msgstr[n]`.
  - Formatting/mnemonic risks: placeholders and underscore accelerators must stay structurally valid.
  - Very old metadata dates (2010) suggest drift from newer GTK strings/behavior.

- **Study notes**
  - Validate with `msgfmt --check --check-format` to catch format/plural/placeholder issues.
  - Prioritize review of `fuzzy`, empty, and safety-critical strings (auth, file overwrite, print actions).
  - Re-check entries with negation/default semantics (`use` vs `don’t use`) and technical terms.
  - Confirm accelerator collisions and context-specific terms (`msgctxt`) in live UI.

