# Research: sources/desktop/qtbase/tests/auto/tools/rcc/data/depfile/specialchar.d.expected

Source group: `group-016647-49e5a0111789`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/tools/rcc/data/depfile/simple.d.expected`
- **Purpose**: Golden depfile output for an `rcc` test case (`simple.qrc.cpp` target).
- **Important symbols/config**: Make-style rule format: `target: dep1 dep2`.
- **Dependencies recorded**: `../images/images/square.png`, `../images/images/circle.png`.
- **Integration role**: Used by test assertions to verify exact depfile content emitted by `rcc`.
- **Risks**: Sensitive to dependency ordering and formatting; even equivalent sets fail if order/text changes.
- **Study notes**: Dependency order here is `square` then `circle`.

### FILE: `sources/desktop/qtbase/tests/auto/tools/rcc/data/depfile/simple.d.expected32`
- **Purpose**: 32-bit variant golden file for the same depfile scenario.
- **Important symbols/config**: Same make-rule syntax as `simple.d.expected`.
- **Dependencies recorded**: Same two PNG paths as above.
- **Integration role**: Ensures platform/architecture variant still emits identical depfile text.
- **Risks**: Duplicate golden files can drift if one is edited without the other.
- **Study notes**: Content is currently identical to `simple.d.expected`.

### FILE: `sources/desktop/qtbase/tests/auto/tools/rcc/data/depfile/simple.qrc`
- **Purpose**: Resource collection input used to generate `simple.qrc.cpp` and depfile.
- **Important symbols/config**: `<RCC version="1.0">`, single `<qresource>`, two `<file>` entries.
- **Dependencies declared**: `../images/images/circle.png`, `../images/images/square.png`.
- **Integration role**: Source artifact for `rcc` depfile generation tests.
- **Risks**: Relative paths depend on test working-directory assumptions.
- **Study notes**: File order in `.qrc` (`circle`, `square`) differs from expected depfile order (`square`, `circle`).

### FILE: `sources/desktop/qtbase/tests/auto/tools/rcc/data/depfile/specialchar$file.txt`
- **Purpose**: Test input file with `$` in filename to validate depfile escaping behavior.
- **Important symbols/config**: Filename itself is the key special-character case.
- **Dependencies**: Consumed by `specialchar.qrc`.
- **Integration role**: Ensures `rcc` emits Make-compatible escaped names for special chars.
- **Risks**: Shell/tooling handling of `$` can be error-prone if unquoted.
- **Study notes**: Content (`ABC`) is trivial; filename semantics are what matter.

### FILE: `sources/desktop/qtbase/tests/auto/tools/rcc/data/depfile/specialchar.d.expected`
- **Purpose**: Golden depfile for special-character filename handling.
- **Important symbols/config**: `$` is doubled (`specialchar$$file.txt`) for Makefile escaping.
- **Dependencies recorded**: `specialchar$$file.txt`, `../images/images/subdir/triangle.png`.
- **Integration role**: Validates exact escaping and emitted dependency list format from `rcc`.
- **Risks**: Escaping rules are toolchain-specific; changes in depfile writer can break compatibility/tests.
- **Study notes**: Expected dependency order differs from `.qrc` declaration order.

### FILE: `sources/desktop/qtbase/tests/auto/tools/rcc/data/depfile/specialchar.qrc`
- **Purpose**: Resource input combining a normal image path with a `$`-containing filename.
- **Important symbols/config**: `<RCC version="1.0">`, `<qresource>`, two `<file>` entries.
- **Dependencies declared**: `../images/images/subdir/triangle.png`, `specialchar$file.txt`.
- **Integration role**: Drives depfile generation scenario for escaping correctness.
- **Risks**: Relative path correctness and special-character handling can vary across environments if not normalized.
- **Study notes**: Pairs with `specialchar.d.expected` to assert both dependency inclusion and proper `$` escaping.

