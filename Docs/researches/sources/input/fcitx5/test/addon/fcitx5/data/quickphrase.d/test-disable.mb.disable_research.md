# Research: sources/input/fcitx5/test/addon/fcitx5/data/quickphrase.d/test-disable.mb.disable

Source group: `group-022641-92eb43970089`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/fcitx5/test/addon/fcitx5/data/quickphrase.d/test-disable.mb`
- **Purpose**: Test fixture for QuickPhrase table loading in Fcitx5 tests.
- **Important symbols/config**: Single entry `DEF G` (likely mapping key `DEF` to phrase/output `G` in `.mb` table syntax).
- **Dependencies**: Consumed by QuickPhrase dictionary/table parser and the addon test harness under `test/addon/fcitx5`.
- **Integration role**: Paired with `test-disable.mb.disable`; likely used to validate enable/disable behavior for dictionary files in `quickphrase.d`.
- **Risks**: Behavior depends on loader rules for `.disable` companion files; without parser/test code, exact precedence cannot be confirmed.
- **Study notes**: Check the loader logic for `*.mb` discovery and whether presence of `<name>.disable` suppresses `<name>`.

### `sources/input/fcitx5/test/addon/fcitx5/data/quickphrase.d/test-disable.mb.disable`
- **Purpose**: Disable-marker fixture (empty file) for tests around dictionary activation control.
- **Important symbols/config**: No content; filename/suffix is the signal.
- **Dependencies**: Filename convention in QuickPhrase file scanning logic.
- **Integration role**: Works with `test-disable.mb` to assert that disable state is recognized even when source data exists.
- **Risks**: If suffix handling changes, this fixture may silently stop testing intended behavior.
- **Study notes**: Verify whether `.disable` is interpreted globally (ignore file) or as a companion marker disabling the matching base file.

### `sources/input/fcitx5/test/addon/fcitx5/data/quickphrase.d/test.mb`
- **Purpose**: Baseline active QuickPhrase fixture.
- **Important symbols/config**: Entry `ABC DEF` (likely mapping key `ABC` to output `DEF`).
- **Dependencies**: Same `.mb` parser and quickphrase runtime lookup path used in addon tests.
- **Integration role**: Provides a known-good enabled mapping to contrast with disabled fixture behavior.
- **Risks**: Minimal fixture may not cover edge cases (whitespace rules, escaping, duplicate keys, locale effects).
- **Study notes**: Use as control case when reading tests that validate loading order and lookup results from `quickphrase.d`.

