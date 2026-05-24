# Research: sources/desktop/systemsettings/categories/settings-hardware-input-pointing-devices.desktop

Source group: `group-017549-e59ea3a8f023`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/systemsettings/categories/CMakeLists.txt`
- **Purpose:** Installs category `.desktop` metadata files for System Settings navigation.
- **Important symbols/config:** `install(FILES ...)` and `DESTINATION ${KDE_INSTALL_DATADIR}/systemsettings/categories`.
- **Dependencies:** CMake + KDE install dir variables (from KDE/ECM build environment); runtime expects System Settings to scan that destination.
- **Integration role:** Build-time registry of which categories are shipped; file list directly controls available category entries.
- **Risks:** Missing file in this list means category is invisible at runtime; ordering mistakes or stale entries can ship dead metadata.
- **Study notes:** `hidden.desktop` is present in directory but not installed here (likely intentional, but worth verifying).

### `sources/desktop/systemsettings/categories/hidden.desktop`
- **Purpose:** Defines a non-visible “Hidden” service category.
- **Important symbols/config:** `Enabled=false`, `Type=Service`, `X-KDE-Weight=100`, localized `Name[...]`.
- **Dependencies:** KDE desktop-service metadata parser; optional consumer logic that may reference hidden category IDs.
- **Integration role:** Likely placeholder/sink category for items meant to be suppressed from UI.
- **Risks:** Not installed by current `CMakeLists.txt`; if some code expects it in deployed data dir, behavior may diverge.
- **Study notes:** No `X-KDE-System-Settings-Category` key here, so it is not a normal visible category node.

### `sources/desktop/systemsettings/categories/settings-appearance-font.desktop`
- **Purpose:** Child category for font/text settings.
- **Important symbols/config:** `X-KDE-System-Settings-Category=font`, parent `appearance`, `X-KDE-Weight=30`, font icon.
- **Dependencies:** Parent category ID `appearance` must exist; backend module mapping likely resolved elsewhere.
- **Integration role:** UI taxonomy node under Appearance.
- **Risks:** No explicit module key here; routing depends on external defaults/ID mapping.
- **Study notes:** Large i18n coverage indicates user-facing top-level navigation label quality matters.

### `sources/desktop/systemsettings/categories/settings-appearance-themes.desktop`
- **Purpose:** Child category for global theme/look-and-feel settings.
- **Important symbols/config:** Category `themes`, parent `appearance`, `X-KDE-System-Settings-Category-Module=kcm_lookandfeel`, weight `20`.
- **Dependencies:** Requires KCM plugin/module `kcm_lookandfeel`.
- **Integration role:** Directly binds category click to a concrete module.
- **Risks:** If module/plugin ID changes, category remains visible but opens nothing/breaks navigation.
- **Study notes:** This is the clearest example of explicit category-to-module wiring in this group.

### `sources/desktop/systemsettings/categories/settings-appearance.desktop`
- **Purpose:** Top-level Appearance category.
- **Important symbols/config:** Category `appearance`, empty parent (root-level), weight `40`.
- **Dependencies:** Referenced by child categories (`themes`, `font`).
- **Integration role:** Parent bucket for visual customization pages.
- **Risks:** Category ID drift breaks all child-parent links.
- **Study notes:** Acts as structural anchor, not module-binding entry.

### `sources/desktop/systemsettings/categories/settings-applications-defaults.desktop`
- **Purpose:** Child category for default app associations.
- **Important symbols/config:** Category `applications-defaults`, parent `applications`, weight `10`.
- **Dependencies:** Parent `applications`; downstream KCM/module mapping external.
- **Integration role:** Early-sorted entry in Apps section.
- **Risks:** Missing direct module key means behavior depends on ID-based resolution elsewhere.
- **Study notes:** Weight suggests this is intended as first app-related child.

### `sources/desktop/systemsettings/categories/settings-applications-permissions.desktop`
- **Purpose:** App permissions category, grouped under security/privacy.
- **Important symbols/config:** Category `applications-permissions`, parent `security-privacy`, weight `20`.
- **Dependencies:** Parent security category and permissions KCM(s).
- **Integration role:** Cross-domain placement: “Applications” concept appears under security rather than apps.
- **Risks:** Taxonomy ambiguity can confuse maintainers/users (permissions vs app behavior split across branches).
- **Study notes:** Important link between app model and privacy model in IA.

### `sources/desktop/systemsettings/categories/settings-applications.desktop`
- **Purpose:** Top-level Apps & Windows category.
- **Important symbols/config:** Category `applications`, root-level parent, weight `50`.
- **Dependencies:** Parent for `applications-defaults` and `windowmanagement`.
- **Integration role:** Main container for application/window behavior settings.
- **Risks:** Renaming ID would orphan child categories.
- **Study notes:** Broad scope reflected by mixed child types (default apps + window management).

### `sources/desktop/systemsettings/categories/settings-hardware-display.desktop`
- **Purpose:** Display/monitor settings category.
- **Important symbols/config:** Category `display`, parent `input-devices`, weight `210`, display icon; includes extensive localized `Comment[...]`.
- **Dependencies:** Parent `input-devices`; display KCM module resolution external.
- **Integration role:** Device-oriented display node in Input & Output branch.
- **Risks:** Filename (`hardware-display`) and parent (`input-devices`) differ from intuitive “hardware” grouping; potential taxonomy confusion.
- **Study notes:** Only file here with a long localized `Comment`, indicating richer metadata legacy.

### `sources/desktop/systemsettings/categories/settings-hardware-input-pointing-devices.desktop`
- **Purpose:** Mouse/Touchpad settings category.
- **Important symbols/config:** Category `pointing-devices`, parent `input-devices`, weight `10`; inline FIXME comment about icon.
- **Dependencies:** Parent category and appropriate KCMs.
- **Integration role:** Primary pointing-device entry under Input & Output.
- **Risks:** Known icon mismatch tracked by bug reference; UX polish debt acknowledged in-source.
- **Study notes:** In-file bug link is useful traceability for design backlog.

### `sources/desktop/systemsettings/categories/settings-hardware-input-touchscreen.desktop`
- **Purpose:** Touchscreen settings category.
- **Important symbols/config:** Category `hardware-input-touchscreen`, parent `input-devices`, weight `40`.
- **Dependencies:** Parent `input-devices`; touchscreen KCM availability.
- **Integration role:** Separate touch device configuration entry.
- **Risks:** Category ID naming pattern differs from peers (`hardware-input-*` vs simpler nouns), raising discoverability/consistency risk.
- **Study notes:** Good candidate to verify naming conventions against code references.

### `sources/desktop/systemsettings/categories/settings-hardware-input.desktop`
- **Purpose:** Top-level Input & Output category.
- **Important symbols/config:** Category `input-devices`, root-level parent, weight `10`.
- **Dependencies:** Anchors children: pointing devices, keyboard, touchscreen, multimedia, display.
- **Integration role:** Major hardware-adjacent branch for human I/O configuration.
- **Risks:** Overloaded scope (input + display + multimedia) can blur IA boundaries.
- **Study notes:** Critical structural root for many device settings.

### `sources/desktop/systemsettings/categories/settings-hardware-keyboard.desktop`
- **Purpose:** Keyboard settings category.
- **Important symbols/config:** Category `keyboard`, parent `input-devices`, weight `20`.
- **Dependencies:** Parent and keyboard KCM modules.
- **Integration role:** Ordered after pointing devices.
- **Risks:** No explicit module binding in metadata; relies on external mapping.
- **Study notes:** Clean, conventional category definition.

### `sources/desktop/systemsettings/categories/settings-hardware-multimedia.desktop`
- **Purpose:** Multimedia (audio/video) settings category.
- **Important symbols/config:** Category `audio-and-video`, parent `input-devices`, weight `60`.
- **Dependencies:** Parent input-devices and multimedia-related KCMs.
- **Integration role:** Groups A/V controls within I/O branch.
- **Risks:** Audio/video under “Input & Output” is logical, but naming may overlap with app-level media controls.
- **Study notes:** Very broad localization set; likely long-lived legacy category.

### `sources/desktop/systemsettings/categories/settings-hardware-removable-storage.desktop`
- **Purpose:** Removable storage/camera settings.
- **Important symbols/config:** Category `removable-storage`, parent `hardware`, weight `30`.
- **Dependencies:** Parent `hardware`; storage/camera KCMs.
- **Integration role:** Child under Connected Devices branch.
- **Risks:** Device taxonomy split (some devices under `input-devices`, others under `hardware`) can cause maintenance complexity.
- **Study notes:** “Disks & Cameras” label implies hotplug/removable workflow focus.

### `sources/desktop/systemsettings/categories/settings-hardware.desktop`
- **Purpose:** Top-level Connected Devices category.
- **Important symbols/config:** Category `hardware`, root-level parent, weight `20`.
- **Dependencies:** Parent anchor for removable-storage and potentially other device nodes.
- **Integration role:** High-level non-I/O device branch.
- **Risks:** Relationship with `input-devices` branch may be semantically overlapping.
- **Study notes:** Useful to map which KCMs attach to `hardware` vs `input-devices`.

### `sources/desktop/systemsettings/categories/settings-network-networksettings.desktop`
- **Purpose:** Wi-Fi/Internet child category.
- **Important symbols/config:** Category `networksettings`, parent `network`, weight `10`.
- **Dependencies:** Parent `network`; network settings module(s).
- **Integration role:** Primary actionable entry under Networking.
- **Risks:** Generic ID `networksettings` may collide conceptually with broader network config names.
- **Study notes:** User-facing label is modernized (“Wi-Fi & Internet”) while parent stays generic.

### `sources/desktop/systemsettings/categories/settings-network.desktop`
- **Purpose:** Top-level Networking category.
- **Important symbols/config:** Category `network`, root-level parent, weight `30`.
- **Dependencies:** Parent for network child categories.
- **Integration role:** Root branch for connectivity settings.
- **Risks:** If additional children are added, weight/order planning becomes important for UX consistency.
- **Study notes:** Currently appears lightweight in this manifest (single explicit child shown).

### `sources/desktop/systemsettings/categories/settings-personalization.desktop`
- **Purpose:** Top-level Personalization category.
- **Important symbols/config:** Category `personalization`, root-level parent, weight `65`.
- **Dependencies:** Expected downstream modules/children not shown in this subset.
- **Integration role:** Dedicated branch for user-specific customizations.
- **Risks:** Potential overlap with Appearance/Workspace scopes if boundaries are not enforced elsewhere.
- **Study notes:** May be a newer IA bucket compared with traditional KDE taxonomy.

### `sources/desktop/systemsettings/categories/settings-regionalsettings.desktop`
- **Purpose:** Top-level Language & Time category.
- **Important symbols/config:** Category `regionalsettings`, root-level parent, weight `80`.
- **Dependencies:** Locale/timezone KCMs and regional backend services.
- **Integration role:** Localization/regional preferences branch.
- **Risks:** Weight near bottom may affect discoverability for first-run users.
- **Study notes:** Name modernized vs internal ID (`regionalsettings`) legacy style.

### `sources/desktop/systemsettings/categories/settings-root-category.desktop`
- **Purpose:** Defines root category metadata object.
- **Important symbols/config:** Category `rootcategory`, empty parent, `X-KDE-Weight=1`.
- **Dependencies:** Core category tree loader that recognizes root category semantics.
- **Integration role:** Structural root marker for the hierarchy.
- **Risks:** If loader assumes special ID and this changes, full tree construction can fail.
- **Study notes:** Mostly infrastructure metadata; not a user-facing navigation target.

### `sources/desktop/systemsettings/categories/settings-security-privacy.desktop`
- **Purpose:** Top-level Security & Privacy category.
- **Important symbols/config:** Category `security-privacy`, root-level parent, weight `70`.
- **Dependencies:** Parent for child entries like `applications-permissions`.
- **Integration role:** Aggregates privacy/security controls into one branch.
- **Risks:** Cross-linking app permissions here requires clear IA to avoid duplication with Apps branch.
- **Study notes:** Important central policy bucket.

### `sources/desktop/systemsettings/categories/settings-system-administration.desktop`
- **Purpose:** Top-level System category.
- **Important symbols/config:** Category `system-administration`, root-level parent, weight `100`.
- **Dependencies:** Parent for entries like `session`.
- **Integration role:** Late-ordered branch for system-level administration controls.
- **Risks:** High weight pushes it low in list; may hide critical controls in long menus.
- **Study notes:** Internal ID retains “administration” while label is simplified to “System”.

### `sources/desktop/systemsettings/categories/settings-workspace-search.desktop`
- **Purpose:** Workspace child category for search settings.
- **Important symbols/config:** Category `search`, parent `workspace`, weight `20`.
- **Dependencies:** Parent `workspace`; search/indexing KCMs.
- **Integration role:** Scoped search behavior settings.
- **Risks:** Generic ID `search` could conflict if global namespace is not category-scoped.
- **Study notes:** Example of concise, tightly scoped child category.

### `sources/desktop/systemsettings/categories/settings-workspace-session.desktop`
- **Purpose:** Session settings category.
- **Important symbols/config:** Category `session`, parent `system-administration`, weight `70`.
- **Dependencies:** System-administration parent and session-management KCM.
- **Integration role:** System branch entry despite `settings-workspace-session` filename.
- **Risks:** Filename/category-parent mismatch suggests historical move; can confuse grep-based maintenance.
- **Study notes:** Verify no stale references still assume parent `workspace`.

### `sources/desktop/systemsettings/categories/settings-workspace-windowmanagement.desktop`
- **Purpose:** Window management settings category.
- **Important symbols/config:** Category `windowmanagement`, parent `applications`, weight `30`.
- **Dependencies:** Parent `applications`; window behavior KCM modules.
- **Integration role:** Places window behavior under Apps & Windows, not Workspace.
- **Risks:** Filename prefix (`workspace`) diverges from parent (`applications`), indicating taxonomy refactor residue.
- **Study notes:** Another useful target for consistency audit between filenames and IA.

### `sources/desktop/systemsettings/categories/settings-workspace.desktop`
- **Purpose:** Top-level Workspace category.
- **Important symbols/config:** Category `workspace`, root-level parent, weight `60`.
- **Dependencies:** Parent for `search` and potentially other workspace KCM categories.
- **Integration role:** Branch for desktop/workspace behavior.
- **Risks:** Overlap boundary with Applications (window management) and Personalization can be fuzzy.
- **Study notes:** Core desktop-environment behavior grouping node.

