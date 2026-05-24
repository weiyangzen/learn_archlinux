# Research: sources/desktop/plasma-desktop/applets/kickoff/code/tools.js

Source group: `group-011744-78f7e6509c76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/applets/kickoff/code/tools.js`

### Purpose
Shared QML JS helper library for Kickoff applet UI logic:
- normalizes launcher icon choice (`iconOrDefault`)
- builds contextual favorite actions (`createFavoriteActions`)
- dispatches actions and handles internal favorite commands (`triggerAction`, `handleFavoriteAction`)

### Important Symbols / Configuration
- `defaultIconName = "start-here-kde-symbolic"`: fallback icon for vertical panels.
- Internal action-id namespace: `_kicker_favorite_*`
  - `_remove`, `_add`
  - `_remove_from_activity`, `_add_to_activity`, `_set_to_activity`
  - `_separator` (menu structure marker)
- `createFavoriteActions(i18n, favoriteModel, favoriteId)`:
  - returns `null` when action is not available
  - returns one flat action list for single/no-activities mode
  - returns one submenu (`"Show in Favorites"`) with checkable activity-scoped actions for multi-activity mode

### Dependencies
- QML library mode: `.pragma library`
- KDE Plasma type import: `org.kde.plasma.core as PlasmaCore`
- Expects external model contracts:
  - `favoriteModel` API (`isFavorite`, `addFavorite`, `removeFavorite`, activity-link methods, limits/count, etc.)
  - `favoriteModel.activities` shape (`activities`, `currentActivity`)
  - generic `model.trigger(index, actionId, actionArgument)` for non-favorite actions
- External `i18n(...)` function for localized labels.

### Integration Role
This file is the glue between UI menu rendering and backend model mutations:
- Generates menu descriptors consumed by Kickoff action menus.
- Routes internal favorite actions locally (without calling `model.trigger`).
- For non-internal actions, delegates to the model and propagates “close requested” behavior via boolean return.

### Risks / Edge Cases
- Stringly-typed action IDs: typo-prone, no enum safety.
- Mixed return semantics (`null`, `false`, `true`) require careful caller handling.
- Activity logic assumes `favoriteModel.activities.activities` exists when `activities !== undefined`.
- `startsWith` uses `substr`; functionally fine but old-style and easy to misuse.
- Null checks only test strict `null` in `handleFavoriteAction`; `undefined` arguments may slip through.

### Study Notes
- Multi-activity behavior is nuanced:
  - “On All Activities” toggles between set/remove with `favoriteActivity: ""`.
  - Clicking a specific activity while globally linked switches to `_set_to_activity` (drops global link, narrows scope).
- Menu item construction pattern is plain JS objects, not QML components; useful for testing and reuse.
- `iconOrDefault` enforces icon presence specifically for `PlasmaCore.Types.Vertical` form factor.

