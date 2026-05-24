# Research: sources/desktop/plasma-desktop/applets/kicker/code/tools.js

Source group: `group-011742-6d3534e6722a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/applets/kicker/code/tools.js`

### Purpose
Shared QML JS utility (`.pragma library`) for Kicker action-menu behavior:
- Builds context menu actions, especially Favorites-related entries.
- Routes triggered actions either to generic model actions or custom Favorites handlers.

### Important symbols and behavior
- `fillActionMenu(i18n, actionMenu, actionList, favoriteModel, favoriteId)`
  - Lazily augments `actionList` with favorites actions only when needed.
  - Inserts favorites actions before `"addToDesktop"|"addToTaskManager"|"addToPanel"` when present; otherwise appends with separator.
  - Avoids direct concat mutation path noted to crash Qt (commented workaround).

- `createFavoriteActions(i18n, favoriteModel, favoriteId)`
  - Returns `null` if favorites unavailable/disabled/invalid id.
  - Single-activity mode: returns one add/remove favorite action (subject to `maxFavorites` limit).
  - Multi-activity mode: returns one top-level `"Show in Favorites"` submenu with:
    - “On All Activities” toggle (`:global` linkage semantics).
    - “On the Current Activity”.
    - Per-activity entries with state-sensitive action IDs:
      - `set_to_activity`, `remove_from_activity`, `add_to_activity`.

- `triggerAction(model, index, actionId, actionArgument)`
  - Dispatches `_kicker_favorite_*` actions locally via `handleFavoriteAction`.
  - Otherwise delegates to `model.trigger(...)` and returns its `closeRequested`.

- `handleFavoriteAction(actionId, actionArgument)`
  - Executes favorite mutations on `favoriteModel`:
    - `addFavorite`, `removeFavorite`
    - `addFavoriteTo`, `removeFavoriteFrom`, `setFavoriteOn`.

### Dependencies
- `i18n(...)` translator function.
- `actionMenu.actionList` consumer (QML side).
- `favoriteModel` contract:
  - fields: `enabled`, `count`, `maxFavorites`, `activities`, `activities.currentActivity`, `activities.activities`
  - queries: `isFavorite`, `linkedActivitiesFor`, `activityNameForId`
  - mutations: `add/removeFavorite`, `add/removeFavoriteTo/From`, `setFavoriteOn`
- Generic `model.trigger(index, actionId, actionArgument)` for non-favorites actions.

### Integration role
Acts as the menu-construction and action-dispatch bridge between Kicker UI delegates and backend models, with explicit compatibility logic aligned to Kickoff ordering for “Add to …” entries.

### Risks / edge cases
- Assumes `favoriteModel.activities` shape is stable when defined; partial/null nested data could throw.
- `handleFavoriteAction` only checks `null`, not `undefined`, for `favoriteModel/favoriteId`.
- Action IDs are stringly-typed; typos or collisions break routing silently.
- Multi-activity logic depends on `":global"` convention consistency.
- Separator insertion can produce extra separators depending on incoming `actionList` composition.

### Study notes
- Read this as two layers: `create*` (pure-ish menu spec assembly) and `trigger/handle*` (mutation dispatch).
- Key design choice: favorites actions are synthetic actions embedded into a broader model-driven action menu via reserved `_kicker_favorite_` namespace.

