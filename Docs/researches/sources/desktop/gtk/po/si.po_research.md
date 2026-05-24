# Research: sources/desktop/gtk/po/si.po

Source group: `group-010697-feeb61e300ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/desktop/gtk/po/si.po](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/po/si.po)

- **Purpose**
  - Sinhala (`si`) gettext catalog for GTK/GDK UI strings, errors, CLI help text, print dialogs, input methods, and stock labels.
  - Localizes user-visible desktop text across core GTK modules and print/input backends.

- **Important symbols/configuration**
  - PO header metadata: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language: si`, `Content-Type: UTF-8`.
  - Plural rule: `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Contextual keys via `msgctxt` (for disambiguation like `keyboard label`, `paper size`, `Stock label`).
  - Plural entries use `msgid_plural` + `msgstr[0]`/`msgstr[1]`.
  - Quality/state markers: many `#, fuzzy`, many empty `msgstr`, and many obsolete entries prefixed `#~`.

- **Dependencies**
  - GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and locale loading at runtime.
  - Upstream GTK source message IDs referenced by `#:` locations (e.g., `gtk/gtkprintunixdialog.c`), so this file is tightly coupled to upstream string churn.

- **Integration role**
  - Built into binary `.mo` catalog and loaded when locale is Sinhala.
  - Affects consistency and usability across dialogs/menus/keyboard labels/printing flows throughout GTK-based apps.

- **Risks**
  - Significant translation debt: fuzzy/empty entries can fall back to English, creating mixed-language UI.
  - Placeholder safety risk (`%s`, `%d`, `%H:%M`, `%d %%`) if translations diverge from source format specifiers.
  - Mnemonic collisions/incorrect accelerators (`_`) may break keyboard UX.
  - Very old metadata dates suggest catalog drift relative to current POT.

- **Study notes**
  - Prioritize review of fuzzy+empty entries in high-frequency surfaces: file chooser, print dialog, errors, auth prompts.
  - Run `msgfmt --check --check-format` to catch format/placeholder issues.
  - Reconcile obsolete `#~` block against current upstream POT before cleanup.
  - Verify `msgctxt` handling to avoid incorrect reuse of same English `msgid` in different UI contexts.

