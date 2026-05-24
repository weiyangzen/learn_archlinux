# Research: sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/focus-stealing-pop2top-attribute.png

Source group: `group-011141-ff9aaa3ba980`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/emacs-info.png](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/emacs-info.png)
- Purpose: Screenshot asset for the Emacs workaround example (`full-screen-re-size-error`) showing window property detection input state.
- Important symbols/config: Referenced as `fileref="emacs-info.png"` in [index.docbook](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/index.docbook):2158; PNG 768x362 RGB.
- Dependencies: Must exist at the same directory path as the DocBook file for screenshot inclusion.
- Integration role: Supports step-by-step Russian instructions for creating a KWin rule tied to Emacs window matching.
- Risks: Missing/renamed file breaks rendered screenshot; no meaningful `<phrase>` alt text in the screenshot block reduces accessibility.
- Study notes: If updating behavior text, confirm this image still matches current KWin “Detect Window Properties” dialog.

### FILE: [sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/focus-stealing-pop2top-attribute.png](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/focus-stealing-pop2top-attribute.png)
- Purpose: Screenshot for the “force window to top” example (`force-a-window-to-the-top`).
- Important symbols/config: Referenced as `fileref="focus-stealing-pop2top-attribute.png"` in [index.docbook](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/index.docbook):1835; PNG 852x725 RGB.
- Dependencies: DocBook screenshot/mediaobject pipeline; relative asset path resolution.
- Integration role: Visual evidence for selecting `Предотвращение похищения фокуса = Отключить` with parameter `Принудительно`.
- Risks: UI drift across Plasma versions can make screenshot inconsistent with text.
- Study notes: Cross-check against the exact attribute names used in localized UI packages.

### FILE: [sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/index.docbook](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/index.docbook)
- Purpose: Main Russian DocBook manual for KWin “Window-Specific Settings” (KCM) and rule editor usage.
- Important symbols/config:
- XML/DocBook setup: `DOCTYPE ... kdedbx45.dtd`, entities `%addindex`, `%Russian`, `book id="windowspecific"`.
- Core navigation IDs include `window-specific`, `kwin-rule-editor`, `window-matching0`, `window-attributes1`, `examples`, `application-workarounds`, `full-screen-re-size-error`.
- Rule semantics documented: top-down rule evaluation and first-rule precedence for conflicting attributes.
- Attribute parameter model documented: `Не применять`, `Применить изначально`, `Запомнить`, `Принудительно`, `Применить сейчас`, `Временно включить`.
- Dependencies:
- KDE DocBook entity/toolchain (`&kde;`, `&kwin;`, `&FDLNotice;`, `&documentation.index;`).
- Local PNG screenshots (including this work item’s images).
- External docs/links (Qt regexp page, KDE bug reference).
- Integration role: Canonical localized end-user documentation consumed by KDE docs build and help systems.
- Risks:
- Content version is anchored to Plasma 5.8 metadata, so examples/labels can be stale on newer Plasma.
- Many screenshot blocks have empty `<phrase>` fallback text.
- Tight coupling between literal UI labels and screenshots means translation/UI updates can desync quickly.
- Study notes: This file is the control plane; image assets are subordinate evidence for specific procedural steps and should be validated against chapter IDs and nearby instructions before edits.

### FILE: [sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/knotes-attribute.png](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/knotes-attribute.png)
- Purpose: Screenshot of the KNotes rule attribute configuration step.
- Important symbols/config: Referenced as `fileref="knotes-attribute.png"` in [index.docbook](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/index.docbook):1802; PNG 853x713 RGB.
- Dependencies: Linked from section `suppress-a-window-from-showing-on-pager`.
- Integration role: Shows enabling `Не показывать в переключателе рабочих столов` with `Принудительно`.
- Risks: If KWin UI layout changes, this may no longer depict the intended checkbox/selector location.
- Study notes: Should be reviewed together with the preceding `knotes-info.png` step for consistency.

### FILE: [sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/knotes-info.png](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/knotes-info.png)
- Purpose: Screenshot for KNotes window property detection/matching step.
- Important symbols/config: Referenced as `fileref="knotes-info.png"` in [index.docbook](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/index.docbook):1756; PNG 766x357 RGB.
- Dependencies: Used in ordered steps before attribute selection.
- Integration role: Visual anchor for matching by main window class in the KNotes workaround flow.
- Risks: Misalignment with current detector dialog fields can mislead users.
- Study notes: Keep class-matching narrative and this screenshot synchronized with actual KNotes window metadata.

### FILE: [sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/kopete-attribute-2.png](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/kopete-attribute-2.png)
- Purpose: Screenshot for “Главное окно Kopete” rule attributes in multi-rule Kopete example.
- Important symbols/config: Referenced as `fileref="kopete-attribute-2.png"` in [index.docbook](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/index.docbook):1691; PNG 847x712 RGB.
- Dependencies: Paired with the stricter “chat window” rule section and rule ordering discussion.
- Integration role: Demonstrates the attribute set for the main Kopete window in the two-rule strategy.
- Risks: If this image and the ordering narrative diverge, users may misapply precedence.
- Study notes: Verify together with `kopete-chat-attribute.png` and the `rule-evaluation` section when editing examples.

