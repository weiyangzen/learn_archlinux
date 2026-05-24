# Research: sources/desktop/gnome-control-center/po/POTFILES.skip

Source group: `group-010153-073b9437fcff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [po/LINGUAS](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/po/LINGUAS)
- **Purpose:** Declares the set of enabled translation locales for GNOME Control Center.
- **Important config:** One locale tag per line (language, regional variants like `pt_BR`, script/orthography variants like `sr@latin`, `uz@cyrillic`).
- **Dependencies:** Consumed by GNU gettext/translation tooling during catalog generation and install packaging.
- **Integration role:** Acts as the allowlist that determines which `po/*.po` catalogs are built/shipped.
- **Risks:** Locale listed here without maintained catalog can cause incomplete coverage; removing a locale here can silently drop shipped translations.
- **Study notes:** Treat as release-facing config; changes should be coordinated with translation availability and CI/build i18n checks.

## [po/POTFILES.in](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/po/POTFILES.in)
- **Purpose:** Master manifest of source/UI files scanned for translatable strings.
- **Important config:** Alphabetically sorted list; includes many file types (`.c`, `.blp`, `.ui`, `.desktop.in`, `.policy.in`, `.xml.in`), plus a guarded submodule entry (`subprojects/gvc/gvc-mixer-control.c`).
- **Dependencies:** Used by gettext extraction pipeline (`xgettext`-style tooling via project build scripts) to produce/update the POT template.
- **Integration role:** Central i18n coverage map across all settings panels and shell components; new UI/code strings are only extracted if their file is listed (or otherwise auto-included by project tooling).
- **Risks:** Missing entries lead to untranslated UI text; stale/removed paths can break extraction steps; violating sort/comment conventions increases merge friction.
- **Study notes:** When adding user-visible strings in new files, verify this manifest is updated and remains sorted; keep special comments intact (notably the submodule warning).

## [po/POTFILES.skip](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/po/POTFILES.skip)
- **Purpose:** Explicit exclusion list for files that should not be translated through this domain.
- **Important config:** Contains targeted skips and rationale comments (e.g., fingerprint strings translated in `fprintd` domain; `subprojects/libhandy` excluded).
- **Dependencies:** Read alongside `POTFILES.in` by translation extraction tooling to suppress unwanted sources.
- **Integration role:** Prevents duplicate/wrong-domain extraction and avoids pulling non-localizable or externally managed strings into this project POT.
- **Risks:** Incorrectly skipping a real UI source causes missing translations; failing to skip foreign-domain strings causes domain conflicts and translator confusion.
- **Study notes:** Any new skip should include reason context like existing comments; keep list sorted to reduce maintenance errors.

