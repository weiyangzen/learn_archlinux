# Research: sources/base-system/e2fsprogs/po/fur.gmo

Source group: `group-001559-a8f48f6bda7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/e2fsprogs/po/fr.gmo](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/po/fr.gmo)

- **Purpose**
  - Compiled GNU gettext catalog (`.gmo/.mo`) providing **French** runtime translations for e2fsprogs user-facing messages (not code logic).
  - Covers diagnostics/help for tools like `e2fsck`, `mke2fs`, `tune2fs`, `resize2fs`, journal/MMP/quota/feature checks.

- **Important symbols/config**
  - Binary catalog with NUL-separated msgids/msgstrs and gettext header metadata.
  - Header indicates:
    - `Project-Id-Version: GNU e2fsprogs 1.47.2-rc1`
    - `Language: fr`
    - `Plural-Forms: nplurals=2; plural=(n > 1);`
  - Heavy use of formatting tokens (`%s`, `%u`, `%llu`, `%Iu`, etc.) and e2fsprogs shorthand tokens (`@i`, `@b`, `@f`, `@S`, ...), which must remain structurally correct.

- **Dependencies**
  - Requires GNU gettext/libintl locale loading at runtime.
  - Consumed by e2fsprogs binaries; behavior depends on `LANG/LC_MESSAGES`.

- **Integration role**
  - Localized operator UX for high-stakes filesystem operations (errors, prompts, recovery instructions).
  - Affects clarity/safety of manual decisions during fs repair and formatting.

- **Risks**
  - Placeholder corruption risk: any mismatch in format specifiers can cause runtime format errors or misleading output.
  - Terminology consistency risk across many sub-tools/options (`-E`, `-O`, journal/quota/64bit/casefold messages).
  - Translation drift vs upstream code if msgids evolve.

- **Study notes**
  - Source-of-truth for editing is the corresponding `.po`; `.gmo` is generated artifact.
  - Because this catalog tracks a newer baseline (1.47.2-rc1), it is useful as the “current” localization reference in this tree.

---

### [sources/base-system/e2fsprogs/po/fur.gmo](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/po/fur.gmo)

- **Purpose**
  - Compiled gettext catalog for **Friulian** (`fur_IT`) translations of e2fsprogs messages.
  - Provides localized output for many core `e2fsck`/ext filesystem checks and prompts.

- **Important symbols/config**
  - Binary gettext structure similar to `fr.gmo`.
  - Header indicates:
    - `Project-Id-Version: e2fsprogs 1.45.3`
    - `Language: fur_IT`
    - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - Contains the same style of `%...` format placeholders and `@...` e2fsprogs symbolic tokens.

- **Dependencies**
  - Same gettext runtime path and locale mechanics as other `.gmo` catalogs.
  - Loaded by e2fsprogs tools when Friulian locale is active.

- **Integration role**
  - Enables localization for a smaller language audience; improves accessibility of fsck/repair messaging.
  - In multilingual builds, acts as one language module among many locale catalogs.

- **Risks**
  - **Version skew**: catalog header is much older (1.45.3) than French catalog’s 1.47.2-rc1, so likely missing newer msgids/features.
  - Partial/outdated translations can trigger English fallback, inconsistent terminology, or untranslated safety-critical prompts.
  - Same format-token integrity risk as other catalogs.

- **Study notes**
  - Treat this as a legacy/older translation baseline; prioritize diffing against current POT/PO when auditing localization completeness.
  - Verify placeholder parity during updates before regenerating `.gmo`.

