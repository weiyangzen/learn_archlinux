# Research: sources/desktop/plasma-desktop/po/pt/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012191-ecdc82e5d36a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/pt/kcmqtquicksettings.po`
- **Purpose:** Portuguese localization for the Plasma QtQuick settings KCM (render backend, render loop, GL core profile warning UI).
- **Important symbols/config:** `kcfg_SceneGraphBackend`, `kcfg_RenderLoop`, `kcfg_ForceGlCoreProfile`; strong warning text about desktop breakage.
- **Dependencies:** KDE i18n pipeline (`kde-format`), UI source `kcmqtquicksettingswidget.ui`, Lokalize metadata.
- **Integration role:** Provides visible strings for a high-impact graphics/settings module in System Settings.
- **Risks:** Terminology consistency risk (`Open GL` spacing, “Infraestrutura de renderização” phrasing); deprecated/obsolete strings remain at end.
- **Study notes:** Small file but safety-critical wording; verify warning clarity and backend names against upstream English.

### `sources/desktop/plasma-desktop/po/pt/knetattach.po`
- **Purpose:** Localization for KDE Network Folder Wizard (`knetattach`) flow and protocol-specific guidance.
- **Important symbols/config:** Protocol choices (`webdav`, `ssh/fish`, `ftp`, `smb`), actions like `Save && Connect`, connection failure message.
- **Dependencies:** `knetattach.cpp`, `knetattach.ui`, `main.cpp`; KIO remote/network mounting flows.
- **Integration role:** User-facing onboarding for creating remote folder entries and initiating connections.
- **Risks:** Translator metadata lists two names but one email; protocol terms may need strict consistency with other KDE networking UIs.
- **Study notes:** Good coverage of wizard steps; check whether translated action labels fit button width in wizard UI.

### `sources/desktop/plasma-desktop/po/pt/org.kde.plasma.emojier.po`
- **Purpose:** Localization for Emoji Selector app/applet UI, categories, history, skin tone variants, and copy actions.
- **Important symbols/config:** `CategoryPage.qml`, `Emojier.qml`, `emojicategory.cpp`; context-rich accessibility strings.
- **Dependencies:** QML UI and emoji category backend, KDE clipboard notifications.
- **Integration role:** Powers emoji picker labels, menu actions, and accessibility text in Portuguese.
- **Risks:** Contains `#, fuzzy` entries (e.g., search action, skin-tone label), and some new badge/accessibility strings may be partially stale.
- **Study notes:** Prioritize reviewing fuzzy lines tied to accessibility and dynamic `%1` placeholders.

### `sources/desktop/plasma-desktop/po/pt/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Very large localization file for Folder View/Desktop containment config and context menus.
- **Important symbols/config:** `ConfigFilter.qml`, `ConfigIcons.qml`, `ConfigLocation.qml`, `FolderView.qml`, `foldermodel.cpp`, `viewpropertiesmenu.cpp`.
- **Dependencies:** Plasma Folder plugin, desktop containment QML, KIO file model behavior, previews/plugins dialogs.
- **Integration role:** Core desktop file management UX: sorting, filtering, icon behavior, context actions, warnings.
- **Risks:** New strings appear untranslated (`Typing on the desktop:` / `Activates KRunner`), plus fuzzy entries; this impacts discoverability of new behaviors.
- **Study notes:** High-priority file for regression checks because it spans settings, runtime menus, and notifications.

### `sources/desktop/plasma-desktop/po/pt/plasma_applet_org.kde.panel.po`
- **Purpose:** Localization for Panel applet edit overlay actions and spacer settings.
- **Important symbols/config:** `ConfigOverlay.qml` (`Remove`, `Configure…`, `Show Alternatives…`, spacer width/flexible size), `main.qml` panel edit entry.
- **Dependencies:** Plasma panel edit-mode UI and widget explorer hooks.
- **Integration role:** Small but central for panel customization interactions.
- **Risks:** Limited string set means any mistranslation is immediately visible; ellipsis style varies (`...` vs `…`) across files.
- **Study notes:** Quick consistency check against `paneltoolbox` and shell panel configuration labels is useful.

### `sources/desktop/plasma-desktop/po/pt/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Localization for keyboard layout applet configuration page.
- **Important symbols/config:** `Display style`, `No flag available`, `Layouts`, `Configure…`.
- **Dependencies:** QML config pages and `kcm_keyboard` launcher.
- **Integration role:** Controls wording around layout indicator style and handoff to full keyboard settings.
- **Risks:** “No flag available” translated as “Sem opção disponível” may drift semantically from “flag”.
- **Study notes:** Small file; focus on semantic accuracy of language/flag-related terms.

### `sources/desktop/plasma-desktop/po/pt/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Localization for Kicker application menu (dashboard/menu representation, categories, search, appearance options).
- **Important symbols/config:** `ConfigGeneral.qml`, `code/tools.js`, newly-installed app badges (`New!`), category toggles for recent/often used places/files/apps.
- **Dependencies:** Kicker QML components, activity integration, search plugins, KRunner-related search expansion.
- **Integration role:** Affects one major launcher variant’s configuration and runtime labels.
- **Risks:** Several untranslated `msgstr ""` entries (e.g., `Reset to default icon`, `New!` and related accessibility lines) and fuzzy strings.
- **Study notes:** Prioritize completion of empty translations and badge/accessibility strings.

### `sources/desktop/plasma-desktop/po/pt/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Localization for Kickoff launcher UI/config including icon/label controls, sidebar behavior, favorites/apps layouts, session/power section.
- **Important symbols/config:** `ConfigGeneral.qml`, `Header.qml`, `LeaveButtons.qml`, `PlacesPage.qml`, new-install badge strings.
- **Dependencies:** Kickoff QML stack, search plugin config, panel orientation constraints.
- **Integration role:** Another primary app launcher path; touches accessibility text and many user options.
- **Risks:** Multiple fuzzy entries around “newly-installed” wording; PO revision predates POT (May 2026), so likely lagging.
- **Study notes:** Compare terminology with Kicker for cross-launcher consistency (favorites, new badge, recent items).

### `sources/desktop/plasma-desktop/po/pt/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for input method panel applet (appearance/options/context menu).
- **Important symbols/config:** IM list orientation, custom font chooser, panel icon size behavior, context actions (`Reload Config`, `Exit Input Method`).
- **Dependencies:** QML front-end for IM framework integration (Fcitx/IBus-like external backend).
- **Integration role:** Text shown in panel and menu for multilingual input tooling.
- **Risks:** Minor translation quality issue: `Choose Font…` lacks trailing ellipsis in Portuguese string.
- **Study notes:** Validate terminology for “input method” and consistency with broader localization glossary.

### `sources/desktop/plasma-desktop/po/pt/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for virtual desktop/activity pager settings and context actions.
- **Important symbols/config:** Layout mode, text display mode, wrap-around navigation, behavior on selecting current desktop/activity, pluralized tooltips.
- **Dependencies:** Pager QML, virtual desktop/activity managers.
- **Integration role:** Governs workspace-switching UI wording and accessibility labels.
- **Risks:** “Activity number/name” labels may need product-level validation if pager is in desktop mode wording.
- **Study notes:** Plural rules appear properly handled for `%1 windows`; check punctuation consistency (`...` vs `…`).

### `sources/desktop/plasma-desktop/po/pt/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for the “Show Activity Manager” applet and its appearance config.
- **Important symbols/config:** icon mode options (current vs generic), current activity name toggle, tooltip text.
- **Dependencies:** Activity subsystem and applet QML.
- **Integration role:** Small control surface for quickly opening activity manager from panel.
- **Risks:** Low volume file; any mistranslation directly affects one-click activity navigation clarity.
- **Study notes:** Keep wording synchronized with pager/activitymanager files (“Atividade” capitalization and naming).

### `sources/desktop/plasma-desktop/po/pt/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Localization for show-desktop/minimize-all behavior, including “peek” mode.
- **Important symbols/config:** `MinimizeAllController.qml`, `PeekController.qml`, active-indicator accessibility label.
- **Dependencies:** Window manager actions exposed through applet logic.
- **Integration role:** Provides user-visible action names and explanatory tooltips for desktop reveal behavior.
- **Risks:** Functional distinction between “Minimize All” vs “Peek” must remain clear in translation.
- **Study notes:** Good semantic coverage; verify short tooltip readability in constrained panel contexts.

### `sources/desktop/plasma-desktop/po/pt/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Large localization for Task Manager settings, context menus, media controls, task actions, and tooltips.
- **Important symbols/config:** `ConfigAppearance.qml`, `ConfigBehavior.qml`, `ContextMenu.qml`, `Task.qml`, `ToolTipInstance.qml`, backend recent-places labels.
- **Dependencies:** Task manager backend (`backend.cpp`), window management APIs, media/session integration, activities/desktops.
- **Integration role:** Core panel workflow component for most users; heavily affects accessibility and behavior explanations.
- **Risks:** Contains fuzzy entries (`Ma&ximize`, `Mi&nimize`), and at least one typo (`Ordernar`); high regression risk due to breadth.
- **Study notes:** Prioritize QA on dynamic placeholders (`%1`) and context-dependent strings that complete sentence fragments.

### `sources/desktop/plasma-desktop/po/pt/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash applet title/status/actions.
- **Important symbols/config:** states (`Emptying…`, `One item`/`%1 items`, `Empty`), menu actions (`Open`, `Empty`, settings).
- **Dependencies:** Trash model state and applet QML.
- **Integration role:** Communicates trash status at-a-glance in panel/desktop widget.
- **Risks:** Action noun/verb ambiguity around “Empty” can be tricky; old obsolete variant indicates prior disambiguation attempts.
- **Study notes:** Plural handling is straightforward; verify consistency with Dolphin/KIO trash wording.

### `sources/desktop/plasma-desktop/po/pt/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Localization for Window List applet configuration and empty-state/title text.
- **Important symbols/config:** active app display mode, hover-open delay (ms), window filters, sorting strategies.
- **Dependencies:** Window list QML, panel orientation awareness.
- **Integration role:** Provides alternate task-switching widget text and filtering behavior labels.
- **Risks:** Missing colon punctuation in `Show only windows` translation vs source may be minor UX inconsistency.
- **Study notes:** Ensure delay units (`ms`) and accessibility phrasing remain concise.

### `sources/desktop/plasma-desktop/po/pt/plasma_runner_kwin.po`
- **Purpose:** Localization for KRunner entry that opens KWin debug console.
- **Important symbols/config:** action title and descriptive line in `kwin-runner.cpp`.
- **Dependencies:** KRunner plugin system and KWin debug console.
- **Integration role:** Exposes developer/debug command in launcher/search.
- **Risks:** Very small surface; translation must preserve “debug console” technical meaning.
- **Study notes:** No obvious gaps; good candidate as baseline quality sample.

### `sources/desktop/plasma-desktop/po/pt/plasma_runner_plasma-desktop.po`
- **Purpose:** Localization for KRunner keywords/actions opening Plasma/KWin interactive consoles.
- **Important symbols/config:** keywords `desktop console`, `wm console`, variants with `:q:` placeholder; action labels.
- **Dependencies:** KRunner parsing, Plasma desktop script console, KWin console.
- **Integration role:** Developer-oriented command discovery via launcher.
- **Risks:** Keyword translations can affect command discoverability; keep alignment with expected Portuguese query patterns.
- **Study notes:** Verify placeholder semantics (`:q:` file path argument) are documented consistently elsewhere.

### `sources/desktop/plasma-desktop/po/pt/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Major shell-level localization: activity manager, widget explorer, panel configuration, lockscreen, applet config dialogs.
- **Important symbols/config:** extensive QML coverage (`PanelConfiguration.qml`, `WidgetExplorer.qml`, `LockScreenUi.qml`, `AppletConfiguration.qml`, etc.).
- **Dependencies:** Plasma shell core modules, activities, lockscreen auth UI, KNewStuff (“Get New…”), panel layout engine.
- **Integration role:** Foundational translation layer for desktop shell management and customization UX.
- **Risks:** Very broad scope; has untranslated entries (`Margins Separator`, opacity support tooltip), fuzzy entries, and likely POT/PO drift (POT later than PO revision).
- **Study notes:** Highest-priority review target; focus first on untranslated strings and accessibility/tooltips with control-flow implications.

### `sources/desktop/plasma-desktop/po/pt/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Localization for panel toolbox entrypoint (“Configure Panel…” and accessible description).
- **Important symbols/config:** `contents/ui/main.qml` whatsthis name/description.
- **Dependencies:** Panel toolbox UI in edit mode.
- **Integration role:** Minimal but critical gateway text for panel settings access.
- **Risks:** Current translation drops ellipsis in `Configure Panel…`; minor style consistency issue.
- **Study notes:** Keep exact wording aligned with panel config strings in shell/panel applet files.

### `sources/desktop/plasma-desktop/po/pt/plasmaactivitymanager.po`
- **Purpose:** Localization for activity recency phrasing and activity switch actions.
- **Important symbols/config:** relative-time strings in `sortedactivitiesmodel.cpp`, switch actions in `switcherbackend.cpp`.
- **Dependencies:** Activity usage history model and activity switcher backend.
- **Integration role:** Drives human-readable “last used” labels across activity-related UIs.
- **Risks:** Time granularity phrasing must stay natural and consistent; plural forms are present and should be regression-tested.
- **Study notes:** Good example of relative-time localization; verify consistency with other KDE relative-time components.

