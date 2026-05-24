# Research: sources/desktop/xdg-desktop-portal-kde/po/id/xdg-desktop-portal-kde.po

Source group: `group-017702-14541932e337`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/xdg-desktop-portal-kde/po/id/xdg-desktop-portal-kde.po`

**Purpose**
- Indonesian (`Language: id`) gettext catalog for `xdg-desktop-portal-kde` UI/permission dialogs.
- Maps upstream English `msgid` strings to Indonesian `msgstr` for portal flows (screen sharing, remote desktop, file chooser, global shortcuts, USB, wallpaper, input capture, etc.).

**Important symbols/configuration**
- Header metadata includes `Project-Id-Version`, `POT-Creation-Date: 2026-05-14`, `PO-Revision-Date: 2023-02-21`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
- `msgctxt` is heavily used to disambiguate identical strings across UI contexts.
- Pluralized entries use `msgid`/`msgid_plural` + `msgstr[0]/msgstr[1]`.
- `#, fuzzy` flags indicate uncertain/outdated translations needing review.
- `#~` obsolete entries preserve removed historical strings.
- Source references (`#: src/...`) tie each string to C++/QML call sites.

**Dependencies**
- GNU gettext PO pipeline (extraction/update/compile).
- KDE localization workflow/tools (e.g., Lokalize metadata present).
- Runtime depends on KDE/Qt i18n loading this locale catalog when `id` is active.

**Integration role**
- Provides localized consent/security-critical UX text for portal permission prompts and status notifications.
- Missing or fuzzy translations likely fall back to English, creating mixed-language dialogs.
- Obsolete history helps translators keep continuity during upstream string churn.

**Risks**
- Catalog appears stale relative to template (`POT` 2026 vs `PO-Revision` 2023).
- Many empty `msgstr` and fuzzy entries in security-sensitive dialogs (remote control, input capture, shortcuts, USB, wallpaper) may reduce clarity and trust.
- Potential terminology inconsistency (`peranti`, `berkas`, `workspace`, capitalization/ellipsis variants) can hurt UX consistency.
- Markdown-sensitive strings (`"- ..."` list items in privilege prompts) require careful preservation of formatting semantics.

**Study notes**
- Prioritize reviewing all `fuzzy` and blank entries first, especially permission/privilege text.
- Validate plural forms in real UI for Indonesian phrasing quality.
- Check changed strings around newer features (virtual output, background activity, input capture) for completeness.
- Keep an eye on obsolete-to-active migrations to avoid reintroducing outdated wording.

