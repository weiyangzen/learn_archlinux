# Research: sources/desktop/plasma-workspace/menu/desktop/kf5-development-webdevelopment.directory

Source group: `group-012695-6809634aac89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/menu/desktop/CMakeLists.txt`
- **Purpose:** Installs KDE menu metadata files (`*.directory`) and the menu definition (`plasma-applications.menu`).
- **Important config:** `install(FILES ... DESTINATION ${KDE_INSTALL_DESKTOPDIR})` for directory descriptors; menu XML installed to `${KDE_INSTALL_SYSCONFDIR}/xdg/menus`.
- **Dependencies/integration:** Depends on KDE CMake install dir variables and freedesktop menu lookup paths.
- **Risks/study notes:** Missing entries here means runtime menu references may resolve to generic labels/icons or fail silently.

### `sources/desktop/plasma-workspace/menu/desktop/hidden.directory`
- **Purpose:** Defines an internal category label “Internal Services”.
- **Important config:** `Type=Directory`, many localized `Name[...]`, `NoDisplay=true`.
- **Integration role:** Hidden folder metadata for menu nodes not meant for user-facing app launcher.
- **Risks/study notes:** `NoDisplay=true` prevents exposure; translation drift is possible but low functional risk.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-development-translation.directory`
- **Purpose:** Label/icon metadata for Development → Translation submenu.
- **Important config:** `Type=Directory`, localized `Name`, `Icon=applications-development-translation-symbolic`.
- **Integration role:** Referenced by `<Directory>kf5-development-translation.directory</Directory>` in `plasma-applications.menu`.
- **Risks/study notes:** Functional classification depends on app `.desktop` categories, not this file.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-development-webdevelopment.directory`
- **Purpose:** Label/icon metadata for Development → Web Development.
- **Important config:** `Type=Directory`, localized `Name`, `Icon=applications-development-web-symbolic`.
- **Integration role:** Bound to `Category=Development` + `Category=WebDevelopment` rules in menu XML.
- **Risks/study notes:** Category mismatches in app entries cause apps to fall back to broader Development or unallocated buckets.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-development.directory`
- **Purpose:** Top-level Development category descriptor.
- **Important config:** `Type=Directory`, localized `Name`, `Icon=applications-development-symbolic`.
- **Integration role:** Parent directory for Development and its submenus in menu XML.
- **Risks/study notes:** Pure presentation metadata; behavior driven by menu include/exclude logic.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-editors.directory`
- **Purpose:** Descriptor for Editors category.
- **Important config:** `Type=Directory`, localized `Name`, `Icon=accessories-text-editor-symbolic`.
- **Integration role:** Installed for compatibility/lookup; this snippet of `plasma-applications.menu` places editors via `TextEditor` under Utilities rather than a dedicated Editors menu.
- **Risks/study notes:** Potentially unused in this specific menu layout but still needed by other menu variants/tools.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-edu-languages.directory`
- **Purpose:** Education → Languages submenu metadata.
- **Important config:** `Icon=applications-education-language-symbolic`, `Type=Directory`, localized names.
- **Integration role:** Paired with `Category=Education` + `Category=Languages`.
- **Risks/study notes:** If app only tags `Languages` without `Education`, it won’t land here.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-edu-mathematics.directory`
- **Purpose:** Education → Mathematics descriptor.
- **Important config:** `Icon=applications-education-mathematics-symbolic`, `Type=Directory`.
- **Integration role:** Used with `Category=Education` + `Category=Math`.
- **Risks/study notes:** Overlap with top-level Science/Math categorization is handled in XML include rules.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-edu-miscellaneous.directory`
- **Purpose:** Education catch-all “Miscellaneous” submenu metadata.
- **Important config:** `Icon=applications-education-miscellaneous-symbolic`.
- **Integration role:** Used with `Education` plus explicit NOT of `Languages/Math/Science/Teaching`.
- **Risks/study notes:** This bucket is sensitive to category hygiene in application `.desktop` files.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-edu-science.directory`
- **Purpose:** Education → Science submenu descriptor.
- **Important config:** `Icon=applications-science-symbolic`, localized names.
- **Integration role:** Bound to `Category=Education` + `Category=Science`.
- **Risks/study notes:** Distinct from top-level Science menu, which excludes Education apps.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-edu-tools.directory`
- **Purpose:** Education → Teaching Tools submenu metadata.
- **Important config:** `Icon=applications-other-symbolic`, localized names.
- **Integration role:** Populated by `Category=Education` + `Category=Teaching`.
- **Risks/study notes:** Heavily category-dependent; wrong tags can leak apps into Education misc.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-education.directory`
- **Purpose:** Top-level Education category descriptor.
- **Important config:** `Type=Directory`, `Icon=applications-education-symbolic`.
- **Integration role:** Parent node for education submenus in menu XML.
- **Risks/study notes:** Display-only; no include logic here.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-games-arcade.directory`
- **Purpose:** Games → Arcade descriptor.
- **Important config:** `Icon=applications-games-arcade-symbolic`, `X-KDE-SuppressGenericNames=Game,Arcade Game`.
- **Integration role:** Bound to `Category=Game` + `Category=ArcadeGame`.
- **Risks/study notes:** SuppressGenericNames affects duplicate naming display behavior.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-games-board.directory`
- **Purpose:** Games → Board Games descriptor.
- **Important config:** `Icon=applications-games-board-symbolic`, `X-KDE-SuppressGenericNames=Game,Board Game`.
- **Integration role:** Uses `Game` + `BoardGame`.
- **Risks/study notes:** Same category hygiene dependency as other game submenus.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-games-card.directory`
- **Purpose:** Games → Card Games descriptor.
- **Important config:** `Icon=applications-games-card-symbolic`, `X-KDE-SuppressGenericNames=Game,Card Game`.
- **Integration role:** Uses `Game` + `CardGame`.
- **Risks/study notes:** Mis-tagged card games fall into generic Games include fallback.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-games-kids.directory`
- **Purpose:** Games → Games for Kids descriptor.
- **Important config:** `Icon=applications-games-children-symbolic`, `X-KDE-SuppressGenericNames=Game,Game for Children`.
- **Integration role:** Uses `Game` + `KidsGame`.
- **Risks/study notes:** Locale strings include style/case variation; functional impact minimal.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-games-logic.directory`
- **Purpose:** Games → Logic Games descriptor.
- **Important config:** `Icon=applications-games-logic-symbolic`, `X-KDE-SuppressGenericNames=Game,Logic Game`.
- **Integration role:** Uses `Game` + `LogicGame`.
- **Risks/study notes:** One translation line has trailing whitespace (`Name[ku]`), mostly cosmetic.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-games-roguelikes.directory`
- **Purpose:** Metadata for rogue-like games category.
- **Important config:** `Type=Directory`, localized names; no icon key shown in snippet.
- **Integration role:** Installed metadata, but not referenced by the shown `plasma-applications.menu` include tree.
- **Risks/study notes:** Potential dead/legacy descriptor in this menu variant; verify if used by other menu files.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-games-strategy.directory`
- **Purpose:** Games → Tactics & Strategy descriptor.
- **Important config:** `Icon=applications-games-strategy-symbolic`.
- **Integration role:** Uses `Game` + `StrategyGame`.
- **Risks/study notes:** Internal menu name is `TacticStrategy`; user-facing name comes from this directory file.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-games.directory`
- **Purpose:** Top-level Games category descriptor.
- **Important config:** `Type=Directory`, `Icon=applications-games-symbolic`.
- **Integration role:** Parent for game submenus and fallback game include.
- **Risks/study notes:** Fallback include captures uncategorized game subtypes.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-graphics.directory`
- **Purpose:** Top-level Graphics descriptor.
- **Important config:** `Icon=applications-graphics-symbolic`.
- **Integration role:** Combined with XML split between normal entries and `X-KDE-More` submenu.
- **Risks/study notes:** `X-KDE-More` is KDE-specific extension; third-party apps may ignore it.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-help.directory`
- **Purpose:** Help category descriptor.
- **Important config:** `Icon=help-about-symbolic`.
- **Integration role:** Used for `Category=Documentation` entries.
- **Risks/study notes:** Sparse translations compared to others; harmless.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-internet-terminal.directory`
- **Purpose:** Label for Internet → Terminal Applications submenu.
- **Important config:** `Icon=utilities-terminal-symbolic`, `Version=1.0`.
- **Integration role:** Submenu exists in XML but has no explicit `<Include>` here (likely populated by external merges/manual edits).
- **Risks/study notes:** Without include rules, visibility depends on merged menu fragments.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-internet.directory`
- **Purpose:** Top-level Internet descriptor.
- **Important config:** `Icon=applications-internet-symbolic`.
- **Integration role:** Includes `Category=Network` excluding `X-KDE-More`, plus a More submenu.
- **Risks/study notes:** Network-tagged apps can appear in Internet, while separate `Network` directory file is also installed.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-main.directory`
- **Purpose:** Descriptor for “KDE Menu” root naming/icon.
- **Important config:** `Icon=applications-other-symbolic`, localized `Name=KDE Menu`.
- **Integration role:** Intended as root directory metadata; menu XML currently references `kde-main.directory` (different filename prefix).
- **Risks/study notes:** Possible naming mismatch (`kde-main.directory` vs `kf5-main.directory`) should be checked in install set or compatibility symlink files.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-more.directory`
- **Purpose:** Shared descriptor for “More Applications” overflow submenus.
- **Important config:** `Icon=applications-other-symbolic`.
- **Integration role:** Reused by Graphics/Internet/Multimedia/Office/System/Utilities “More” submenus.
- **Risks/study notes:** Single file fan-out means label/icon changes affect many branches.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-multimedia.directory`
- **Purpose:** Top-level Multimedia descriptor.
- **Important config:** `Icon=applications-multimedia-symbolic`.
- **Integration role:** Uses `Category=AudioVideo` with `X-KDE-More` split.
- **Risks/study notes:** Apps with only Audio or Video tags but missing `AudioVideo` may not match depending on desktop-entry tagging.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-network.directory`
- **Purpose:** Descriptor for “Network” category metadata.
- **Important config:** `Icon=applications-network-symbolic`.
- **Integration role:** Installed as available directory file; the shown menu uses “Internet” for `Category=Network` apps.
- **Risks/study notes:** Potential alternate menu schema compatibility artifact.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-office.directory`
- **Purpose:** Top-level Office descriptor.
- **Important config:** `Icon=applications-office-symbolic`, legacy `SortOrder=koshell.desktop,...`.
- **Integration role:** Menu XML defines explicit Office layout and priority filenames.
- **Risks/study notes:** Sort order references legacy KDE apps; stale IDs can be no-ops.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-science.directory`
- **Purpose:** Top-level Science & Math descriptor.
- **Important config:** `Icon=applications-science-symbolic`.
- **Integration role:** Used by Science menu that includes scientific categories but excludes Education-tagged apps.
- **Risks/study notes:** Name differs by locale (“Science”, “Science & Maths”); category logic lives in XML.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-settingsmenu.directory`
- **Purpose:** Settings category descriptor.
- **Important config:** `Icon=preferences-system-symbolic`.
- **Integration role:** Installed metadata; System menu includes `Category=Settings` directly.
- **Risks/study notes:** File name suggests dedicated settings menu; not explicitly referenced as directory in shown XML.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-system-terminal.directory`
- **Purpose:** Label for System → Terminal Applications submenu.
- **Important config:** Same structure as internet-terminal (`Icon=utilities-terminal-symbolic`, `Version=1.0`).
- **Integration role:** Referenced under System menu as `Terminal`.
- **Risks/study notes:** Duplication with `kf5-internet-terminal.directory` invites drift if one is edited alone.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-system.directory`
- **Purpose:** Top-level System descriptor.
- **Important config:** `Icon=applications-system-symbolic`.
- **Integration role:** System menu includes `Category=Settings` and `Category=System` (excluding `X-KDE-More`).
- **Risks/study notes:** Broad include may pull settings-like tools into System depending on tagging.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-toys.directory`
- **Purpose:** Descriptor for Toys/fun utilities category.
- **Important config:** `Icon=applications-toys-symbolic`.
- **Integration role:** Installed descriptor; no explicit submenu in shown XML.
- **Risks/study notes:** Likely legacy/alternate-menu compatibility; verify actual runtime usage.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-unknown.directory`
- **Purpose:** “Lost & Found” fallback category descriptor.
- **Important config:** `Icon=applications-other-symbolic`.
- **Integration role:** Used by `<OnlyUnallocated/>` menu branch with many exclusion filters.
- **Risks/study notes:** Critical for containing miscategorized apps without polluting main sections.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-utilities-accessibility.directory`
- **Purpose:** Utilities subcategory metadata for Accessibility.
- **Important config:** `Icon=preferences-desktop-accessibility-symbolic`, rich localized `Name` and `Comment`.
- **Integration role:** Utilities includes `Category=Accessibility`; this directory file provides label/icon.
- **Risks/study notes:** Large translation surface increases maintenance overhead but low runtime risk.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-utilities-desktop.directory`
- **Purpose:** Utilities subcategory metadata for Desktop-related tools.
- **Important config:** `Icon=user-desktop-symbolic`, localized `Name`/`Comment`.
- **Integration role:** Utilities include rule references `Category=X-KDE-Utilities-Desktop`.
- **Risks/study notes:** KDE-specific category; third-party tools may not use it.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-utilities-file.directory`
- **Purpose:** Utilities subcategory metadata for File tools.
- **Important config:** `Icon=system-file-manager-symbolic`, localized `Name`/`Comment`.
- **Integration role:** Paired with `Category=X-KDE-Utilities-File`.
- **Risks/study notes:** Generic “File” label can be ambiguous; category tagging decides placement.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-utilities-peripherals.directory`
- **Purpose:** Utilities subcategory metadata for Peripherals.
- **Important config:** `Icon=preferences-desktop-peripherals-symbolic`, localized `Name`/`Comment`.
- **Integration role:** Paired with `Category=X-KDE-Utilities-Peripherals`.
- **Risks/study notes:** Includes minor translation punctuation/style inconsistencies; no functional effect.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-utilities-pim.directory`
- **Purpose:** Utilities subcategory descriptor for Personal Information Management.
- **Important config:** `Icon=office-calendar-symbolic`, localized `Name`/`Comment`.
- **Integration role:** Paired with `Category=X-KDE-Utilities-PIM`.
- **Risks/study notes:** Mixed acronym/full-name translations; behavior unaffected.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-utilities-xutils.directory`
- **Purpose:** Descriptor for X Window utility tools.
- **Important config:** `Icon=x-symbolic`, localized `Name` and verbose `Comment`.
- **Integration role:** Submenu exists in Utilities (`<Name>XUtilities</Name>`) without explicit include here.
- **Risks/study notes:** Could rely on external merge files for population; check downstream menu overlays.

### `sources/desktop/plasma-workspace/menu/desktop/kf5-utilities.directory`
- **Purpose:** Top-level Utilities descriptor.
- **Important config:** `Icon=applications-utilities-symbolic`, localized `Name`/`Comment`.
- **Integration role:** Utilities menu aggregates `Utility`, `TextEditor`, `Accessibility`, and KDE-specific utility categories.
- **Risks/study notes:** Broad include scope can overlap with other top-level menus if app categories are broad.

### `sources/desktop/plasma-workspace/menu/desktop/plasma-applications.menu`
- **Purpose:** Core freedesktop menu definition for Plasma app launcher hierarchy and filtering.
- **Important symbols/config:** `DefaultAppDirs`, `DefaultDirectoryDirs`, `Layout`/`DefaultLayout`, `<Menu>` trees, `<Include>/<Not>/<And>/<Or>`, `<OnlyUnallocated/>`, `DefaultMergeDirs`, `MergeFile=applications-kmenuedit.menu`.
- **Dependencies:** Freedesktop Menu Spec parser, installed `.directory` files, app `.desktop` `Categories`, and external merge files from system/user/customization tools.
- **Integration role:** Central policy layer mapping app categories to visible KDE menu sections; also supports per-user edits via merge file.
- **Risks/study notes:**  
  - High sensitivity to category taxonomy correctness in app entries.  
  - Potential filename mismatch risk (`kde-main.directory` reference vs installed `kf5-main.directory`).  
  - Duplicate/legacy filters and menus (e.g., terminal submenus without local include) suggest reliance on external merged fragments; verify final rendered menu with `kmenuedit`/runtime output.

