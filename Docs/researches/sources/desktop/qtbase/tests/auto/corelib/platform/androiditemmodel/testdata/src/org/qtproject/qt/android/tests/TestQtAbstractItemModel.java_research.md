# Research: sources/desktop/qtbase/tests/auto/corelib/platform/androiditemmodel/testdata/src/org/qtproject/qt/android/tests/TestQtAbstractItemModel.java

Source group: `group-015327-07bd043ff869`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/platform/androiditemmodel/testdata/src/org/qtproject/qt/android/tests/TestQtAbstractItemModel.java`

**Purpose**
- Test double for Qt Android bridge `QtAbstractItemModel` behavior (rows/cols, role-based data, insert/remove/reset, fetch-more, and `dataChanged` signal plumbing).

**Important symbols / configuration**
- Role constants: `QT_USER_ROLE=0x100`, then `ROLE_STRING/BOOLEAN/INTEGER/DOUBLE/LONG`.
- Mutable state: `m_rows`, `m_cols`, `m_dataChangedCount`.
- Listener hookup in ctor: `setOnDataChangedListener(this)`.
- Core overrides: `rowCount`, `columnCount`, `index`, `parent`, `data`, `roleNames`, `canFetchMore`, `fetchMore`, `setData`.
- Test helpers: `addRow/removeRow`, `addCol/removeCol`, `reset`.

**Dependencies**
- Qt Android APIs: `QtAbstractItemModel`, `QtModelIndex`, model lifecycle calls (`beginInsertRows`, `endInsertRows`, etc.).
- Java stdlib: `HashMap` (plus unused `ArrayList`/`List` imports).

**Integration role**
- Supplies deterministic model behavior for QtBase Android item model auto-tests.
- Exercises Qt-side observation of Java model signals (`dataChanged`, insert/remove/reset, fetch pagination).

**Risks / edge cases**
- Boundary checks in `data`: `c > m_cols` / `r > m_rows` likely allow `c==m_cols` or `r==m_rows` (possible off-by-one permissiveness).
- Uses boxed constructors (`new Boolean/Integer/Double/Long`), which are legacy/deprecated style.
- `setData` ignores `value` and always returns `true`; valid for signaling tests but not semantic data mutation tests.
- `removeRow/removeCol` always remove index `0` while decrementing counts; structure-only behavior, no backing storage consistency concerns here.
- Unused imports may hide lint noise in stricter builds.

**Study notes**
- Good reference for correct begin/end notification pairing around structural mutations.
- `fetchMore` pattern: guarded by `canFetchMore`, capped growth to 30, chunk size 10.
- `m_dataChangedCount` is a lightweight assertion hook for listener callback verification.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/platform/androiditemmodel/testdata/src/org/qtproject/qt/android/tests/TestQtAbstractListModel.java`

**Purpose**
- List-model counterpart test double for `QtAbstractListModel`, focused on row operations, role data, fetch-more behavior, reset, and `dataChanged` callback counting.

**Important symbols / configuration**
- Same role map as item model (`ROLE_*` from `QT_USER_ROLE=0x100`).
- State: `m_rows`, `m_dataChangedCount`.
- Overrides: `data`, `rowCount`, `roleNames`, `canFetchMore`, `fetchMore`, `setData`.
- Listener callback: `onDataChanged` increments counter.
- Helpers: `addRow`, `removeRow`, `reset`.

**Dependencies**
- Qt Android APIs: `QtAbstractListModel`, `QtModelIndex`, row insert/remove/reset signaling.
- Java stdlib: `HashMap` (plus unused `ArrayList`/`List` imports).

**Integration role**
- Used by Qt Android list-model tests to validate Java->Qt model bridge behavior without real backing data storage.

**Risks / edge cases**
- `data` bounds check uses `c > 1` and `r > m_rows`; may permit `r==m_rows` (off-by-one tolerance) and assumes max two columns in a list-model context.
- Boxed primitive constructors are legacy style.
- `setData` emits change but does not store `value`; intentionally signal-centric.
- `removeRow` decrements count but always removes row 0 (sufficient for count/signal tests, not content-order tests).

**Study notes**
- Minimal template for testing Qt list model notifications from Java.
- Mirrors item-model fetch batching logic (10 at a time up to 30), useful for comparing list vs table model bridge behavior.

