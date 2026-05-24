# Research: sources/desktop/gtk/po/nso.po

Source group: `group-010688-dd263c8f2cd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/po/nn.po` (Norwegian Nynorsk)

- **Purpose**
  - Gettext PO catalog for GTK/GDK UI text in locale `nn` (GTK 3.x era), including core widgets, file chooser, printing, input methods, accessibility labels, and backend/tool messages.

- **Important symbols / configuration**
  - Header metadata: `Project-Id-Version: gtk+ 3.x`, `POT-Creation-Date: 2012-07-10`, `Language: nn`.
  - `Plural-Forms: nplurals=2; plural=(n != 1);` (standard 2-form plural logic).
  - Heavy use of `msgctxt` (e.g., `"keyboard label"`, `"Stock label"`, `"print operation status"`), critical to disambiguate same English source string across UI contexts.
  - Contains `#, fuzzy` flags and some empty `msgstr ""` entries (unfinished or uncertain translations).

- **Dependencies**
  - GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and GTK i18n loading (`.po` -> `.mo`).
  - Source references span many modules: `gdk/*`, `gtk/*`, `modules/printbackends/*`, input methods, icon cache utility.

- **Integration role**
  - Runtime localization pack for Nynorsk users; used by GTK apps and GTK utilities (`updateiconcache`, print dialogs, app chooser, accessibility text).

- **Risks / quality issues**
  - Incomplete coverage: multiple untranslated strings (notably newer media/brightness key labels, app chooser/lock button/color chooser phrases).
  - `fuzzy` entries may carry semantically wrong text.
  - A few translations look potentially incorrect in meaning (example: `Do use the Wintab API [default]` translated with negation).
  - Terminology consistency risk across old/new GTK terminology and deprecated widgets.

- **Study notes**
  - Prioritize resolving `fuzzy` + empty entries first.
  - Validate imperative/action labels and mnemonics (`_Select`, `_Open`, etc.) for UX correctness.
  - Run placeholder/format checks (`%s`, `%d`, plural forms) before compiling.


## `sources/desktop/gtk/po/nso.po` (Northern Sotho)

- **Purpose**
  - Gettext PO catalog for GTK UI text in locale `nso`, covering broad GTK/GDK surface (dialogs, file chooser, print stack, stock labels, parser errors, backend messages).

- **Important symbols / configuration**
  - Header metadata shows age mismatch: `Project-Id-Version: gtk+ 2.8-branch`, `POT-Creation-Date: 2010-10-01`, `PO-Revision-Date: 2004-11-30`.
  - `Plural-Forms: nplurals=2; plural=n>1;`.
  - Extensive `#, fuzzy` markers and many blank `msgstr ""`.
  - Large historical `#~` obsolete block indicates long-lived migration/merge history.

- **Dependencies**
  - Same gettext pipeline and GTK locale loading behavior.
  - References across GTK core, GDK backends, print backends, input methods, plus test strings (`tests/testfilechooser.c`).

- **Integration role**
  - Provides (partial) Northern Sotho localization; where missing, GTK will fall back to source language (typically English).

- **Risks / quality issues**
  - Very high incompleteness: many untranslated strings in core flows (errors, file chooser, printing, auth).
  - Many fuzzy auto-matches are clearly unreliable (keyboard labels mapped to unrelated UI words), risking confusing UI.
  - Stale catalog version suggests drift from upstream source text and modern GTK behavior.
  - Potential inconsistency in terminology due to mixed translated/untranslated/obsolete entries.

- **Study notes**
  - Treat as a rehabilitation candidate: triage into (1) critical UI paths, (2) backend/error strings, (3) long-tail labels.
  - Remove/resolve fuzzy entries systematically with context-aware review (`msgctxt` sensitive).
  - Rebase with fresh POT, then run strict format/placeholder validation to prevent runtime i18n errors.

