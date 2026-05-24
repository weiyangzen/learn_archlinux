# Research: sources/desktop/plasma-desktop/po/ru/docs/kcontrol/paths/index.docbook

Source group: `group-012246-cfa46db39484`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/ru/docs/kcontrol/paths/index.docbook`

**Purpose**
- Russian DocBook article for KDE/Plasma System Settings module **“Paths”** (`id="paths"`), explaining user-directory path settings (Desktop, Documents, Downloads, Videos, Pictures, Music).

**Important symbols / configuration**
- DocBook doctype: KDE-specific DTD `dtd/kdedbx45.dtd`.
- Language/entity setup:
  - `%Russian "INCLUDE"` (translation build switch)
  - `lang="&language;"` (resolved via entity framework)
- KDE entities used in body: `&plasma;`, `&kde;`.
- Metadata anchors:
  - Date: `05 сентября 2021 г.`
  - Release: `Plasma 5.22`
  - Translator/reviewer credits in `authorgroup`.
- Screenshot linkage:
  - `<imagedata fileref="paths.png" format="PNG"/>`
- Behavioral note captured in docs:
  - Auto-mounted-at-login media are not valid persistent path targets; settings revert after Plasma restart.
- UX workflow note:
  - After `Применить`, user may choose whether to move existing files to the new location.

**Dependencies**
- KDE DocBook toolchain + KDE entity catalog.
- Local binary asset `paths.png`.
- Runtime conceptual dependency on XDG user-dir behavior (documented folder roles/defaults).

**Integration role**
- Localized help content for Plasma Desktop docs (`po/ru/.../kcontrol/paths`), likely surfaced in KDE Help Center / packaged handbook docs.

**Risks**
- Documentation drift: tied to Plasma 5.22 UI; current UI/options may differ.
- Locale/path nuance: shown default `~/Рабочий стол` may not match all systems/user-dir configs.
- Translation maintenance risk if upstream English source changes and RU page is not rebased.
- Screenshot and text can become inconsistent.

**Study notes**
- Treat this as translation-layer documentation, not implementation logic.
- For audits/updates: compare against upstream English doc and current `kcm_paths` UI behavior together.

---

## FILE: `sources/desktop/plasma-desktop/po/ru/docs/kcontrol/paths/paths.png`

**Purpose**
- PNG screenshot asset referenced by `index.docbook` to visually show the “Paths” configuration UI.

**Important symbols / configuration**
- Binary PNG file (has standard PNG chunks like `IHDR`, `pHYs`, `IDAT`, `IEND` visible in dump).
- Bound to doc via relative `fileref="paths.png"` and `format="PNG"`.

**Dependencies**
- Consumed by DocBook rendering/packaging pipeline.
- Coupled directly to the RU doc page in the same directory.

**Integration role**
- Non-code documentation asset that provides UI context for readers; supports comprehension of labels/controls described in text.

**Risks**
- Binary asset is not human-diff-friendly in reviews.
- UI screenshot can become stale quickly across Plasma updates/theme/localization changes.
- If missing during packaging, doc render will degrade (broken image/fallback text only).

**Study notes**
- Keep filename/path stable unless also updating `fileref`.
- When refreshing docs for newer Plasma releases, update screenshot and text in one change to avoid mismatch.

