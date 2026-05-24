# Research: sources/desktop/plasma-workspace/po/ie/plasma_applet_org.kde.plasma.analogclock.po

Source group: `group-012851-2f14641d486b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/ie/kcm_regionandlang.po`
- **Purpose:** Interlingue localization for Plasma’s Region & Language KCM (locale categories, language ordering, binary units, formatting examples, and generation status/errors).
- **Important symbols/config:** Extensive `msgctxt` usage (`@info`, `@info:title`, `@action:button`, placeholders/tooltips) and plural metadata (`nplurals=2`); many strings map to backend files like `localegenhelper.cpp`, `localegeneratorubuntu.cpp`, and QML pages.
- **Dependencies:** KDE i18n pipeline; OS tools referenced by messages (`localectl`, `locale-gen`, `check-language-support`), and policy/privilege paths (`/etc/locale.gen`).
- **Integration role:** User-facing text bridge across UI + helper daemons for locale generation/install flow.
- **Risks:** Many `#, fuzzy` and several empty `msgstr` entries indicate potentially stale or missing translations; wording-sensitive warnings/errors could mislead users if inaccurate.
- **Study notes:** Prioritize fuzzy/error-path strings and new entries about unsupported languages/system-missing settings; verify terminology consistency for units (`KB/kB`, IEC/JEDEC/SI).

### `sources/desktop/plasma-workspace/po/ie/kded_devicenotifications.po`
- **Purpose:** Interlingue text for device connect/disconnect notifications (display + USB).
- **Important symbols/config:** Notification title contexts (`@title:notifications`), parameterized `%1` device name variants.
- **Dependencies:** `devicenotifications.cpp` event emission from kded hardware monitoring.
- **Integration role:** Converts hotplug events into localized passive notifications.
- **Risks:** Multiple fuzzy entries around “connected/disconnected” suggest semantic drift from older “plugged/unplugged”; user confusion risk on device state.
- **Study notes:** Compare terminology consistency across display vs USB actions; clean obsolete `#~` strings if upstream no longer uses them.

### `sources/desktop/plasma-workspace/po/ie/kio_desktop.po`
- **Purpose:** Single label for KIO Desktop virtual folder.
- **Important symbols/config:** `msgid "Desktop Folder"`.
- **Dependencies:** `kio_desktop.cpp` KIO worker/plugin.
- **Integration role:** Naming shown when browsing desktop via KIO.
- **Risks:** Minimal; low churn file but easy to overlook during updates.
- **Study notes:** Verify consistency with other Interlingue “Desktop/Pupitre” terms.

### `sources/desktop/plasma-workspace/po/ie/krdb.po`
- **Purpose:** Localization of comment header text written by `krdb`.
- **Important symbols/config:** Multiline formatted string with `%1` timestamp/version placeholder.
- **Dependencies:** `krdb.cpp` generation of Xresources/config artifacts.
- **Integration role:** Cosmetic metadata in generated files.
- **Risks:** Very low functional risk; formatting/newline preservation matters.
- **Study notes:** Ensure exact line breaks remain intact in translation.

### `sources/desktop/plasma-workspace/po/ie/libkicker.po`
- **Purpose:** Localization for Kicker launcher/menu models (actions, favorites, recents, system/session entries).
- **Important symbols/config:** High-volume action strings (`Pin to Task Manager`, `Forget *`, `Power / Session`), model category labels, `%1` app/category placeholders, action contexts.
- **Dependencies:** `actionlist.cpp`, `rootmodel.cpp`, `recentusagemodel.cpp`, `systementry.cpp`, etc.; tied to Plasma launcher behavior.
- **Integration role:** Core text surface for app launcher, contextual actions, and usage-history management.
- **Risks:** Several untranslated/fuzzy entries in common actions increase UX inconsistency; incorrect “forget/remove” wording can cause destructive-action ambiguity.
- **Study notes:** Audit all empty/fuzzy entries first in high-frequency menus; keep consistent terms for “Recent/Often Used/Favorites/Folders/Files”.

### `sources/desktop/plasma-workspace/po/ie/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Interlingue UI text for analog clock applet settings and tooltip.
- **Important symbols/config:** Config toggles (`Show seconds hand`, `Show time zone`) and runtime tooltip with `%1`/`%2`.
- **Dependencies:** QML config/main files for applet.
- **Integration role:** Applet configuration and hover information display.
- **Risks:** Low; placeholder ordering must remain correct in tooltip sentence.
- **Study notes:** Check natural phrasing for combined time/date sentence.

### `sources/desktop/plasma-workspace/po/ie/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Logout/shutdown/restart dialog and splash text localization.
- **Important symbols/config:** Heavy pluralized countdown strings; accelerator-marked actions (`&Restart`, `&Shut Down`); warnings about logged-in users, firmware/boot options.
- **Dependencies:** `Logout.qml`, `Splash.qml`; session-management and update workflows.
- **Integration role:** Critical confirmation and countdown UX during session termination.
- **Risks:** Many fuzzy strings in safety-critical prompts; mistranslation can affect shutdown/restart intent and data-loss warnings.
- **Study notes:** Validate plural forms + mnemonic markers (`&`) + safety warning clarity before cosmetic strings.

### `sources/desktop/plasma-workspace/po/ie/plasma_runner_baloosearch.po`
- **Purpose:** Localization for KRunner Baloo file-search runner.
- **Important symbols/config:** Category labels (`Audio`, `Images`, etc.), action `Open Containing Folder`, plugin name `File Search`.
- **Dependencies:** `baloosearchrunner.cpp`, Baloo index/search stack.
- **Integration role:** Presents localized result types and actions in KRunner.
- **Risks:** Translator name/email placeholders still default/empty; at least one empty `msgstr` (“File Search”).
- **Study notes:** Fill metadata placeholders and untranslated plugin-visible names to avoid mixed-language runner UI.

### `sources/desktop/plasma-workspace/po/ie/plasma_runner_locations.po`
- **Purpose:** Localization for KRunner location/path matcher (files, network, URLs, mailto).
- **Important symbols/config:** Capability description with query token `:q:`; actions `Open %1`, `Go to %1`, `Send email to %1`.
- **Dependencies:** `locationrunner.cpp`, KRunner action dispatch.
- **Integration role:** Human-readable explanations/actions for location results.
- **Risks:** Placeholder fidelity required (`%1`, `:q:`); mistranslation can obscure action intent.
- **Study notes:** Keep verb choices distinct between open/launch/go/send.

### `sources/desktop/plasma-workspace/po/ie/plasma_runner_placesrunner.po`
- **Purpose:** Localization for KRunner Places plugin.
- **Important symbols/config:** Keyword trigger `places`; list/find descriptions using `:q:`.
- **Dependencies:** `placesrunner.cpp`, file manager places model.
- **Integration role:** Enables localized discovery of bookmarked locations via KRunner.
- **Risks:** Low; keyword translation choice may affect discoverability.
- **Study notes:** Confirm whether command keyword should stay English (`places`) for compatibility/user expectation.

### `sources/desktop/plasma-workspace/po/ie/plasma_runner_recentdocuments.po`
- **Purpose:** Localization for recent-documents KRunner plugin.
- **Important symbols/config:** Search description with `:q:` and action `Open Containing Folder`.
- **Dependencies:** `recentdocuments.cpp`.
- **Integration role:** Provides searchable recent document access in KRunner.
- **Risks:** Minor typo in translated description suggests quality gap.
- **Study notes:** Proofread for spelling/grammar; this string appears in runner help text.

### `sources/desktop/plasma-workspace/po/ie/plasma_runner_services.po`
- **Purpose:** Localization for application/service runner (matching app name/description and jump-list entries).
- **Important symbols/config:** Formatted result label `%1 - %2`; query description with `:q:`.
- **Dependencies:** `servicerunner.cpp`, desktop service metadata.
- **Integration role:** KRunner app discovery and quick action presentation.
- **Risks:** Placeholder order critical for action/app readability.
- **Study notes:** Verify punctuation/spacing style for `%1 - %2` matches locale conventions.

### `sources/desktop/plasma-workspace/po/ie/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Localization for solid-color wallpaper config UI.
- **Important symbols/config:** `Color:` label and color-picker prompt.
- **Dependencies:** `contents/ui/config.qml` of color wallpaper plugin.
- **Integration role:** Minimal UI text for wallpaper settings pane.
- **Risks:** Very low.
- **Study notes:** Keep terminology aligned with other color-picker dialogs.

### `sources/desktop/plasma-workspace/po/ie/plasmashell.po`
- **Purpose:** Large core localization for Plasma Shell (desktop banners, OSD, panel/desktop actions, startup errors, CLI options, screen naming).
- **Important symbols/config:** Many action/context strings (`@action:button`, `@title:menu`, `@info`), placeholders (`%1`, `%2`, `%1%`), and short OSD labels where brevity is required.
- **Dependencies:** Broad shell modules (`desktopview.cpp`, `osd.cpp`, `panelview.cpp`, `shellcorona.cpp`, `main.cpp`, etc.); interacts with graphics stack, power profiles, activities, panels.
- **Integration role:** Primary localization surface for shell runtime interactions and diagnostics.
- **Risks:** High impact due to many empty/fuzzy entries in critical flows (bug reporting, edit mode, crash/OpenGL failure, power/network OSD, preview-banner confirmations). Inconsistent or missing strings degrade core desktop usability.
- **Study notes:** Triage by user impact: startup/crash messages, power/session actions, OSD toggles, then cosmetic preview-banner/admin strings; ensure translator metadata is finalized (currently “OIS”/email placeholders pattern appears mixed across files).

