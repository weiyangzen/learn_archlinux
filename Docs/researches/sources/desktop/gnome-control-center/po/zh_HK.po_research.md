# Research: sources/desktop/gnome-control-center/po/zh_HK.po

Source group: `group-010180-60eedecdc454`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-control-center/po/zh_HK.po`

**Purpose**
- Traditional Chinese (Hong Kong) gettext catalog for GNOME Control Center UI strings.
- Maps English source strings (`msgid`) to localized output (`msgstr`) used across many settings panels (background, network, power, privacy, users, etc.).
- Includes active translations plus historical/obsolete entries (`#~`) for removed UI text.

**Important symbols/configuration**
- Header metadata defines catalog behavior:
  - `Project-Id-Version: gnome-control-center 3.3.91`
  - `Language: zh_HK`
  - `Plural-Forms: nplurals=1; plural=0;` (single plural form for this locale in this catalog)
  - `POT-Creation-Date` / `PO-Revision-Date` indicate translation vintage (2014 snapshot).
- Core gettext constructs used heavily:
  - `msgid` / `msgstr` pairs
  - `msgctxt` for disambiguation (same English word, different UI context)
  - `msgid_plural` + indexed `msgstr[0]` for pluralizable strings
  - `#, c-format` for runtime format placeholders (`%s`, `%d`, etc.)
- Source references (`#: ../panels/...`) tie each translation to specific C/UI files.

**Dependencies**
- GNU gettext toolchain (`xgettext`, `msgfmt`, `msgmerge`) and GNOME i18n integration.
- Runtime dependency on exact source string identity from gnome-control-center code/UI files.
- Locale selection path in system i18n stack (GLib/GNOME locale resolution).

**Integration role**
- Feeds compiled `.mo` output used by GNOME Control Center at runtime.
- Provides cross-panel localization consistency (menu labels, dialogs, status/error messages, keyboard shortcuts, accessibility text).
- Supports search keyword localization in `.desktop` entries, affecting settings discoverability.

**Risks**
- Placeholder mismatch risk in `c-format` entries can cause runtime formatting errors.
- Accelerator-marker collisions (`_`) can create duplicate shortcuts in dialogs.
- Terminology drift/inconsistency across panels due to very large catalog scope.
- Staleness risk: header dates and many obsolete strings suggest potential lag against newer upstream UI.
- Context-sensitive words (`msgctxt`) are easy to mistranslate if context is ignored.

**Study notes**
- High-value audit targets: `c-format` entries, pluralized entries, and security/privacy/network strings.
- Compare active vs `#~` obsolete blocks to identify legacy terminology and migration history.
- If updating, run `msgfmt --check` and focused UI validation for accelerator conflicts and long-string overflow.

