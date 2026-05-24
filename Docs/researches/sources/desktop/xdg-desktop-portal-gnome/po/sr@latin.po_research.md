# Research: sources/desktop/xdg-desktop-portal-gnome/po/sr@latin.po

Source group: `group-017661-f58fdf758150`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/xdg-desktop-portal-gnome/po/sr.po`
- **Purpose:** Serbian (Cyrillic) gettext catalog for GNOME portal UI and permission dialogs.
- **Important symbols/config:** `Plural-Forms` for Serbian (`nplurals=4`), many `c-format` strings with `%s` / `%1$s` placeholders, mnemonic markers (`_Cancel`, `_Share`, etc.).
- **Dependencies:** Consumed by gettext at runtime; mapped to strings from `src/*.c`, `src/*.ui`, and desktop entry template.
- **Integration role:** Localizes sensitive consent flows (screen share, remote input, USB access, screenshot share), so translation accuracy directly affects user trust decisions.
- **Risks:** Large obsolete block (`#~`) can hide drift from current UX text; mnemonic collisions are possible in dense dialogs.
- **Study notes:** Looks relatively current (`POT 2026-02`, `PO 2026-03`); run `msgfmt --check` and accelerator-conflict review.

### `sources/desktop/xdg-desktop-portal-gnome/po/sr@latin.po`
- **Purpose:** Serbian Latin-script variant of the same portal strings.
- **Important symbols/config:** Same Serbian plural rule (`nplurals=4`), same placeholder-heavy permission prompts, filename encodes script variant.
- **Dependencies:** Same gettext/runtime path as `sr.po`, but selected by locale variant (`sr@latin`).
- **Integration role:** Ensures script-specific UX parity for Serbian users.
- **Risks:** Older snapshot (`POT 2025-10`) and older source refs (`settings.c:335`) suggest lag vs newer catalogs; potential divergence from `sr.po`.
- **Study notes:** Do side-by-side diff with `sr.po` and upstream POT to reconcile changed/added strings.

### `sources/desktop/xdg-desktop-portal-gnome/po/sv.po`
- **Purpose:** Swedish localization for portal dialogs and actions.
- **Important symbols/config:** `Plural-Forms: nplurals=2; plural=(n != 1);`, extensive mnemonic usage, `c-format` entries preserved.
- **Dependencies:** gettext + GNOME portal source/UI references.
- **Integration role:** Provides full Swedish UX for file-open chooser, screencast, screenshot, USB, remote desktop permissions.
- **Risks:** `PO-Revision-Date` (2025-03-09) predates `POT` (2026-01-28), indicating potential stale/incomplete updates.
- **Study notes:** Prioritize template sync check; validate that new msgids since 2025 are translated and non-fuzzy.

### `sources/desktop/xdg-desktop-portal-gnome/po/th.po`
- **Purpose:** Thai localization for portal consent and sharing flows.
- **Important symbols/config:** Modern POT (`2026-04-09`), placeholder strings intact, mnemonics included in translated labels.
- **Dependencies:** gettext runtime + GNOME portal UI/C sources.
- **Integration role:** Critical for Thai-language prompts where permission intent must be unambiguous.
- **Risks:** Header lacks `Plural-Forms`; `Last-Translator` is empty; could trigger l10n QA/tooling warnings.
- **Study notes:** Add missing metadata, then run compile-time checks (`msgfmt --check`) and accelerator consistency pass.

### `sources/desktop/xdg-desktop-portal-gnome/po/tr.po`
- **Purpose:** Turkish localization for xdg-desktop-portal-gnome.
- **Important symbols/config:** `Plural-Forms: nplurals=1; plural=0;` (Turkish), strong mnemonic coverage, formatted prompt strings preserved.
- **Dependencies:** gettext with source/UI msgid mapping.
- **Integration role:** Fully localizes high-risk permission dialogs and app chooser behavior for Turkish users.
- **Risks:** Low obvious metadata risk; main risk is semantic precision in security-sensitive prompts.
- **Study notes:** Appears up-to-date (`POT` and `PO` both 2026-01-28); keep periodic terminology consistency checks.

### `sources/desktop/xdg-desktop-portal-gnome/po/ug.po`
- **Purpose:** Uyghur localization catalog for portal UI.
- **Important symbols/config:** Translations largely present; mnemonic markers and placeholders are used.
- **Dependencies:** gettext/runtime locale resolution for `ug`.
- **Integration role:** Supplies Uyghur text for permission and sharing prompts.
- **Risks:** Metadata is incomplete/boilerplate (`SOME DESCRIPTIVE TITLE`, empty `Project-Id-Version`, empty `Language-Team`, no `Plural-Forms`), raising maintainability and QA risk.
- **Study notes:** Normalize header fields first, then verify with `msgfmt --check` and placeholder/mnemonic audit.

### `sources/desktop/xdg-desktop-portal-gnome/po/uk.po`
- **Purpose:** Ukrainian localization for portal dialogs.
- **Important symbols/config:** Correct Ukrainian plural rule (`nplurals=4`), high coverage, many `c-format` security/consent strings.
- **Dependencies:** gettext and portal source/UI msgids.
- **Integration role:** Localizes all major consent surfaces (screen, input, USB, app chooser).
- **Risks:** Contains legacy/obsolete entries (`#~`) and prior-msgid markers (`#|`), which can obscure drift during review.
- **Study notes:** Actively maintained and current; keep obsolete cleanup and accelerator conflict checks in review cycle.

### `sources/desktop/xdg-desktop-portal-gnome/po/uz.po`
- **Purpose:** Uzbek (Latin) localization for portal UX.
- **Important symbols/config:** Core strings translated; several entries flagged `#, fuzzy`; no `Plural-Forms` header.
- **Dependencies:** gettext + portal msgids from C/UI files.
- **Integration role:** Provides Uzbek UI for permission prompts and sharing actions.
- **Risks:** Older template (`POT 2025-03-17`), empty `Last-Translator`, multiple fuzzy strings, and likely terminology/spelling inconsistency.
- **Study notes:** High-priority refresh: sync to latest POT, resolve all fuzzy entries, add metadata completeness.

### `sources/desktop/xdg-desktop-portal-gnome/po/zh_CN.po`
- **Purpose:** Simplified Chinese localization for portal dialogs and actions.
- **Important symbols/config:** `Plural-Forms: nplurals=1; plural=0;`, comprehensive translation set, extensive mnemonic annotations like `(_C)`.
- **Dependencies:** gettext runtime and portal source/UI references.
- **Integration role:** Localizes all critical consent workflows for `zh_CN`.
- **Risks:** Some action labels may drop explicit mnemonic markers (e.g., translated plain imperative text), possibly reducing keyboard accessibility consistency.
- **Study notes:** Generally current (`POT 2026-02`, `PO 2026-02`); run mnemonic uniqueness/accessibility validation.

### `sources/desktop/xdg-desktop-portal-gnome/po/zh_TW.po`
- **Purpose:** Traditional Chinese (Taiwan) localization for portal UI.
- **Important symbols/config:** `Plural-Forms: nplurals=1; plural=0;`, good placeholder and mnemonic handling, includes ellipsis style in some labels.
- **Dependencies:** gettext and source/UI msgid mapping.
- **Integration role:** Provides `zh_TW` user-facing text for privacy/permission prompts and app-opening flows.
- **Risks:** Older base (`POT 2025-03-27`) and older line refs (`settings.c:335`) indicate possible drift from newer upstream strings.
- **Study notes:** Refresh against latest POT and reconcile style/wording consistency with current GNOME terminology.

