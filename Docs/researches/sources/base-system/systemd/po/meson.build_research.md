# Research: sources/base-system/systemd/po/meson.build

Source group: `group-008563-a4b27d3ed672`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/po/lo.po`

- **Purpose**: Lao localization catalog for systemd UI/authentication strings (polkit actions, PAM prompts, runtime status/error messages).
- **Important symbols/configuration**:
  - PO header defines `Language: lo`, `Plural-Forms: nplurals=1; plural=0;`.
  - Uses format placeholders like `%s` and `$(unit)` that must stay intact.
  - References many source domains: `org.freedesktop.*.policy`, `pam_systemd_home.c`, `dbus-unit.c`.
- **Dependencies**: GNU gettext PO tooling; source strings from systemd policy and C files.
- **Integration role**: Provides Lao text for privilege prompts and login/security-token flows across systemd components.
- **Risks**:
  - At least a few untranslated entries remain (e.g., “Inspect local virtual machines and containers” and corresponding auth text, plus image inspect pair).
  - Placeholder safety (`%s`, `$(unit)`) is critical; mistranslation can break runtime formatting.
- **Study notes**:
  - Coverage appears high overall; remaining blanks are concentrated in newer machine/image inspection actions.
  - Good candidate for targeted completion pass rather than broad rewrite.

---

## FILE: `sources/base-system/systemd/po/lt.po`

- **Purpose**: Lithuanian localization catalog for systemd prompts, policy actions, and runtime auth/error text.
- **Important symbols/configuration**:
  - `Language: lt`, complex plural rule with `nplurals=3`.
  - Many `#, fuzzy` markers and multiple empty `msgstr ""` entries.
  - Contains obsolete entry block (`#~`) at bottom.
- **Dependencies**: gettext PO pipeline; upstream source strings from policy files and C modules.
- **Integration role**: User-facing Lithuanian text for polkit/system actions and PAM/security-token interactions.
- **Risks**:
  - High translation drift: `POT-Creation-Date` is 2026-05-18 while `PO-Revision-Date` is 2025-02-28.
  - Fuzzy strings can ship semantically wrong auth prompts.
  - Empty translations fall back to English, causing mixed-language UX.
- **Study notes**:
  - Prioritize fuzzy cleanup for security-sensitive/auth messages first.
  - Then fill untranslated blocks in machine/network/resolve/sysupdate sections.

---

## FILE: `sources/base-system/systemd/po/meson.build`

- **Purpose**: Build-system wiring for systemd translations in the `po/` directory.
- **Important symbols/configuration**:
  - `want_translations = get_option('translations')`.
  - Conditional translation setup only when enabled.
  - `meson.override_find_program('msgmerge', find_program('../tools/msgmerge-no-fuzzy.py'))`.
  - `i18n.gettext(meson.project_name(), preset : 'glib', data_dirs : '.')`.
- **Dependencies**: Meson `i18n` module, gettext toolchain, wrapper script `../tools/msgmerge-no-fuzzy.py`.
- **Integration role**: Controls extraction/update/build of PO catalogs and intentionally disables auto-guessed fuzzy merges.
- **Risks**:
  - If wrapper script is missing/broken, PO update flow can fail.
  - If override is bypassed, noisy/wrong fuzzy translations can reappear.
- **Study notes**:
  - This file explains why catalogs still have manual fuzzy/untranslated debt: auto-fuzzy insertion is intentionally suppressed.

---

## FILE: `sources/base-system/systemd/po/nl.po`

- **Purpose**: Dutch localization for systemd policy text, auth prompts, and runtime errors.
- **Important symbols/configuration**:
  - `Language: nl`, `Plural-Forms: nplurals=2; plural=n != 1;`.
  - Mostly translated, but includes several `#, fuzzy` markers and some empty `msgstr`.
  - Preserves `%s` and `$(unit)` placeholders across many auth messages.
- **Dependencies**: gettext PO flow and source strings from systemd policy/C modules.
- **Integration role**: Dutch output for desktop/server auth dialogs and PAM/token prompts.
- **Risks**:
  - Some strings likely stale or semantically mismatched under fuzzy status.
  - A few entries are untranslated (notably some “Inspect ...” actions), causing English fallback.
  - At least one auth text appears copied from unrelated context (“manage network links” auth line), indicating possible quality issue.
- **Study notes**:
  - Overall high coverage; recommended work is QA/fuzzy resolution rather than full translation effort.

---

## FILE: `sources/base-system/systemd/po/pa.po`

- **Purpose**: Punjabi localization catalog for systemd authentication, policy, and runtime messaging.
- **Important symbols/configuration**:
  - `Language: pa`, `Plural-Forms: nplurals=2; plural=n > 1;`.
  - Large number of untranslated entries (`msgstr ""`) and several fuzzy markers.
  - Mix of translated and untranslated blocks across modules.
- **Dependencies**: gettext tooling and upstream systemd msgids.
- **Integration role**: Intended Punjabi UX for policy prompts and login/security workflows, but currently partial.
- **Risks**:
  - Significant incomplete coverage leads to heavy English fallback and inconsistent locale experience.
  - Fuzzy entries in auth/control actions can be misleading.
  - Placeholder-bearing strings still need careful validation where untranslated/fuzzy.
- **Study notes**:
  - Prioritize completion by subsystem: `login1`, `machine1`, `network1`, `resolve1`, `sysupdate1`, then remaining `dbus-unit` long-form auth strings.
  - A terminology consistency pass is needed after fill-in due to mixed style across existing translations.

