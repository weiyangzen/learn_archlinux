# Research: sources/desktop/qtbase/tests/auto/shared/platforminputcontext.h

Source group: `group-016458-de41c806b23a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/shared/highdpi.h`
**Purpose**  
Test helper for fuzzy geometry comparisons in high-DPI scenarios, where platform/plugin scaling and rounding can introduce small coordinate/size deviations.

**Important symbols / configuration**  
- `class HighDpi`: non-instantiable utility container (all ctors/dtor deleted).
- `manhattanDelta(...)` overloads for `QPoint` and `QSize`.
- `fuzzyCompare(...)` overloads for `QPoint`, `QSize`, `QRect` with caller-provided `fuzz` tolerance.
- `msgPointMismatch`, `msgSizeMismatch`, `msgRectMismatch`: diagnostic message builders for `QVERIFY2`.
- `formatRect(...)`: internal compact geometry formatter.

**Dependencies**  
- QtCore geometry/value types: `QPoint`, `QSize`, `QRect`, `QByteArray`.
- `qAbs` via Qt headers.

**Integration role**  
Shared by Qt auto-tests to make assertions robust against expected fractional-scale rounding differences across platform plugins.

**Risks / caveats**  
- `QRect` comparison accepts independent fuzz on position and size; total geometric difference may be larger than a single scalar expectation.
- Manhattan distance may hide axis-specific regressions (e.g., one large-axis error compensated by near-zero on another in interpretation).
- `fuzz` policy is external; poor test-side fuzz values can cause flaky tests (too small) or over-permissive tests (too large).

**Study notes**  
- Good example of test-oriented tolerance utilities plus human-readable failure strings.
- Pattern worth reusing when platform abstraction layers perform lossy transforms.

## `sources/desktop/qtbase/tests/auto/shared/platformclipboard.h`
**Purpose**  
Tiny compile-time availability probe for clipboard support in tests.

**Important symbols / configuration**  
- `PlatformClipboard::isAvailable()`: returns `false` when `QT_NO_CLIPBOARD` is defined, else `true`.

**Dependencies**  
- `qglobal.h` for Qt feature macros.

**Integration role**  
Lets shared tests gate clipboard-dependent assertions/flows without runtime platform probing.

**Risks / caveats**  
- Purely compile-time signal; does not detect runtime clipboard service failures on otherwise clipboard-enabled builds.

**Study notes**  
- Minimal cross-test guard utility; keeps feature checks centralized and readable.

## `sources/desktop/qtbase/tests/auto/shared/platforminputcontext.h`
**Purpose**  
Test double for `QPlatformInputContext`, used to observe and simulate input-method behavior in GUI tests.

**Important symbols / configuration**  
- `class PlatformInputContext : public QPlatformInputContext`.
- State/counters: `m_updateCallCount`, `m_resetCallCount`, `m_commitCallCount`, `m_localeCallCount`, `m_inputDirectionCallCount`, `m_setFocusObjectCallCount`.
- Behavioral fields: `m_visible`, `m_animating`, `m_keyboardRect`, `m_commitString`, `m_lastQueries`, `m_action`, `m_cursorPosition`.
- Overridden methods model IME lifecycle: `update`, `reset`, `commit`, `invokeAction`, panel visibility methods, locale/direction, focus-object tracking.
- `commit()` emits `QInputMethodEvent` to `qGuiApp->focusObject()` if available; warns otherwise.

**Dependencies**  
- Qt QPA API: `qpa/qplatforminputcontext.h`.
- GUI runtime objects/events: `QGuiApplication` (`qGuiApp`), `QInputMethodEvent`, `QInputMethod`, `QObject`, `QLocale`, `QRectF`.

**Integration role**  
Provides deterministic observability for tests validating input-method interactions without relying on a real platform IME.

**Risks / caveats**  
- Public mutable members make tests easy to write but allow accidental state corruption.
- `commit()` behavior depends on focused object presence; missing focus produces warning-only path.
- Locale/direction are fixed (`C` locale, LTR), so tests needing locale-sensitive behavior must not rely on this fake.
- No include guard in this snippet; safe use likely depends on controlled include patterns or external guarding.

**Study notes**  
- Strong pattern for test fakes: implement minimal platform contract, expose counters/state for assertions, and keep side effects explicit.

