# Research: sources/desktop/qtbase/src/corelib/global/patches/tlexpected/0002-Require-in_place_t-with-variadic-unexpected-ctors.patch

Source group: `group-014200-be1bc4970e18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/corelib/global/patches/tlexpected/0001-Rename-tl-unexpected-value-to-tl-unexpected-error.patch`

- Purpose: Renames `tl::unexpected<E>::value()` to `error()` and updates all internal call sites/tests so `unexpected` terminology matches `std::expected`-style error semantics.
- Important symbols/config:
  - API change on `unexpected`: `value()` overload set replaced by `error()` overload set (lvalue/rvalue/const variants).
  - `expected<T,E>` constructors from `unexpected<G>` now read `e.error()`.
  - `expected::value()` exception path now builds `bad_expected_access<E>` from `err().error()`.
  - Relational operators between `unexpected` and between `expected`/`unexpected` now compare `error()`.
- Dependencies: `include/tl/expected.hpp` core template logic plus Catch2 tests (`constructors.cpp`, `issues.cpp`, `observers.cpp`, `relops.cpp`).
- Integration role: First semantic cleanup step in the tlexpected patch stack; aligns downstream Qt adaptation with clearer error-centric API names.
- Risks:
  - Source-compat break for any code still calling `unexpected.value()`.
  - Potential subtle overload-resolution regressions from renamed member (mitigated by expanded tests).
- Study notes:
  - Tests added for conversion constructor behavior and invalid `value()` access throwing `bad_expected_access<char>`.
  - Relops tests now explicitly validate `unexpected`-to-`unexpected` and `expected`-to-`unexpected` comparisons.

## FILE: `sources/desktop/qtbase/src/corelib/global/patches/tlexpected/0001-tl-expected-disable-exceptions-with-qt-s-macros.patch`

- Purpose: Makes exception support in Qt’s vendored expected implementation honor Qt’s global exception-disable setting.
- Important symbols/config:
  - Adds `#include <QtCore/qtconfiginclude.h>`.
  - If both `TL_EXPECTED_EXCEPTIONS_ENABLED` and `QT_NO_EXCEPTIONS` are defined, it `#undef`s `TL_EXPECTED_EXCEPTIONS_ENABLED`.
- Dependencies: Qt config macro headers (`qtconfiginclude.h`, `qtconfigmacros.h`) and existing tl-expected exception macro gate.
- Integration role: Bridges third-party exception detection (`__EXCEPTIONS`/`_CPPUNWIND`) with Qt build configuration, preventing mismatch in no-exception builds.
- Risks:
  - Behavior change in no-exception builds: paths previously throwing now terminate/assert via tl-expected fallback behavior.
  - Macro-order sensitivity: depends on include order and final macro state.
- Study notes:
  - This is a targeted compatibility patch, not an API change.
  - It anticipates later macro namespacing work (see `Q23_` macro patch).

## FILE: `sources/desktop/qtbase/src/corelib/global/patches/tlexpected/0002-Require-in_place_t-with-variadic-unexpected-ctors.patch`

- Purpose: Tightens `unexpected` constructor API to require `in_place_t` for variadic/initializer-list construction, matching standard-library style.
- Important symbols/config:
  - `unexpected(Args&&...)` -> `unexpected(in_place_t, Args&&...)`.
  - `unexpected(std::initializer_list<U>, Args&&...)` -> `unexpected(in_place_t, std::initializer_list<U>, Args&&...)`.
  - All `expected_storage_base` `unexpect_t` construction paths now construct `m_unexpect(in_place, ...)`.
- Dependencies: Core template machinery in `expected.hpp`; large constructor test expansion in `tests/constructors.cpp`.
- Integration role: Standard-conformance cleanup and ambiguity reduction before Qt namespace/internalization steps.
- Risks:
  - Direct construction patterns of `unexpected` may need callsite updates.
  - Constructor overload-selection changes can affect edge cases with brace-init and variadic forwarding.
- Study notes:
  - Test coverage is extensive for `expected<T,E>` and `expected<void,E>` with tuples, vectors, init-list+variadic forms, trivial/non-trivial types.
  - Keeps `tl::unexpected<int>(1)` working while reserving `in_place` requirement for variadic construction semantics.

## FILE: `sources/desktop/qtbase/src/corelib/global/patches/tlexpected/0003-Adapt-tl-expected-to-q23-expected.patch`

- Purpose: Adapts upstream tl::expected header into a Qt-private form and moves API into `q23` namespace under Qt namespace guards.
- Important symbols/config:
  - File rename: `include/tl/expected.hpp` -> `include/tl/qexpected_p.h`.
  - Adds Qt private-header warning block.
  - Adds Qt includes (`qglobal_p.h`, `qassert.h`, `qtconfigmacros.h`) and defines `TL_ASSERT` as `Q_ASSERT`.
  - Namespace switch from `tl` to `q23` wrapped in `QT_BEGIN_NAMESPACE`/`QT_END_NAMESPACE`.
  - Trait macro adjusted to reference `q23::detail::...`.
- Dependencies: Qt Core private infrastructure and macro ecosystem.
- Integration role: Core migration step from third-party standalone header to Qt-internal `q23::expected` implementation.
- Risks:
  - Namespace migration can break old `tl::` callsites if not fully transitioned.
  - Private-header status means no ABI/API stability guarantees; downstream internal users must track Qt changes.
- Study notes:
  - Similarity index is 99%; this is mostly mechanical adaptation plus namespace/private-header framing.
  - Preserves most tl-expected internals while binding them to Qt conventions.

## FILE: `sources/desktop/qtbase/src/corelib/global/patches/tlexpected/0004-Prefix-SPDX.patch`

- Purpose: Adds explicit copyright + SPDX license markers at the top of Qt’s `qexpected_p.h`.
- Important symbols/config:
  - Inserts:
    - `Copyright (C) 2017 Sy Brand ...`
    - `SPDX-License-Identifier: CC0-1.0`
- Dependencies: None beyond file header conventions.
- Integration role: License/compliance hygiene for vendored/adapted code.
- Risks:
  - Minimal functional risk; main concern is ensuring attribution text remains consistent across future rebases.
- Study notes:
  - No code logic changes, only legal metadata.

## FILE: `sources/desktop/qtbase/src/corelib/global/patches/tlexpected/0006-Namespace-TL_-macros-with-Q23_.patch`

- Purpose: Namespaces all `TL_...` preprocessor symbols in `qexpected_p.h` to `Q23_TL_...` to reduce macro collision risk in Qt builds.
- Important symbols/config:
  - Include guard renamed: `TL_EXPECTED_HPP` -> `Q23_TL_EXPECTED_HPP`.
  - Version macros renamed to `Q23_TL_EXPECTED_VERSION_*`.
  - Feature/platform/compiler macros renamed (`*_EXCEPTIONS_ENABLED`, `*_GCC49`, `*_MSVC2015_CONSTEXPR`, etc.).
  - Assertion macro renamed `TL_ASSERT` -> `Q23_TL_ASSERT`.
  - Conditional compilation gates throughout methods/traits updated to new macro names.
- Dependencies: Heavy interaction with Qt config macros and all local template conditionals depending on these defines.
- Integration role: Hardening pass after q23 adaptation, isolating internal macros from global build namespace pollution.
- Risks:
  - High mechanical-change surface (312 touched lines): any missed rename can cause build/config skew.
  - External/internal code that relied on old `TL_` macro names will stop matching.
- Study notes:
  - Pure refactor intent: semantic behavior should remain unchanged if all macro references were consistently migrated.
  - Exception gating now consistently uses `Q23_TL_EXPECTED_EXCEPTIONS_ENABLED`, matching the earlier Qt no-exception patch direction.

