# Research: sources/desktop/plasma-desktop/po/ru/docs/kcontrol/splashscreen/get-new-theme.png

Source group: `group-012250-f11b105c6992`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/ru/docs/kcontrol/splashscreen/get-new-theme.png`
- **Purpose**: Binary PNG screenshot used in Russian docs to illustrate installing a new splash theme (“Загрузка/установка новой заставки” flow).
- **Important symbols/config**: Standard PNG chunk structure is visible (`IHDR`, `pHYs`, `IDAT`, `IEND`), so this is a normal raster asset (non-source, non-text).
- **Dependencies**: Referenced by [`index.docbook`](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/ru/docs/kcontrol/splashscreen/index.docbook) via `fileref="get-new-theme.png"`.
- **Integration role**: Rendered in generated localized KDE help for the splashscreen KCM; supports user guidance for “Get New…” behavior.
- **Risks**:
  - Binary corruption risk is high-impact (broken image in docs) and hard to review in diffs.
  - Screenshot may drift from current UI/Store flow over Plasma versions.
  - If filename/path changes, DocBook build/linking breaks.
- **Study notes**: Treat as documentation fixture; verify via image tooling (`file`/`identify`) and rendered docs, not by raw text diff.

## `sources/desktop/plasma-desktop/po/ru/docs/kcontrol/splashscreen/index.docbook`
- **Purpose**: Russian DocBook article documenting KDE Plasma splashscreen settings module.
- **Important symbols/config**:
  - `<!DOCTYPE ... kdedbx45.dtd>`: KDE DocBook toolchain dependency.
  - Entities: `%addindex "IGNORE"`, `%Russian "INCLUDE"`.
  - Root: `<article id="splashscreen" lang="&language;">`.
  - Metadata: date `8 апреля 2021 г.`, `releaseinfo` = `Plasma 5.20`.
  - UI doc content includes labels like `Продемонстрировать заставку`, `Загрузить заставки…`, `Установить`, `Применить`.
  - Screenshot refs:
    - `fileref="splash-main.png"`
    - `fileref="get-new-theme.png"`
  - External link: `https://store.kde.org`.
- **Dependencies**:
  - KDE DocBook DTD and entity resolution (`&language;`, `&Anne-Marie.Mahfouf.mail;`).
  - Local PNG assets in same directory.
- **Integration role**: Localized help source consumed by KDE documentation build for `po/ru` under `kcontrol/splashscreen`.
- **Risks**:
  - Content/version staleness (targets Plasma 5.20).
  - UI wording/screenshots can diverge from runtime module.
  - External URL availability/redirect behavior.
  - Entity/DTD resolution failures can break build.
- **Study notes**:
  - Keep screenshot references and translated labels synchronized with actual KCM.
  - Validate with DocBook build + rendered output, not only XML well-formedness.

## `sources/desktop/plasma-desktop/po/ru/docs/kcontrol/splashscreen/splash-main.png`
- **Purpose**: Main module screenshot asset for Russian splashscreen documentation.
- **Important symbols/config**: Binary PNG with standard chunks (`IHDR`, `pHYs`, `IDAT`, `IEND`), intended for embedded documentation rendering.
- **Dependencies**: Referenced by [`index.docbook`](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/ru/docs/kcontrol/splashscreen/index.docbook) as `fileref="splash-main.png"`.
- **Integration role**: Visual anchor for the “module overview” section; helps map text instructions to UI thumbnails/current selection behavior.
- **Risks**:
  - Binary-only review surface (easy to miss accidental replacement).
  - Potential mismatch with current Plasma layout/theme.
  - Missing/renamed file causes broken image in generated docs.
- **Study notes**: Keep as versioned doc artifact; when UI changes, update both screenshot and surrounding explanatory text in DocBook together.

