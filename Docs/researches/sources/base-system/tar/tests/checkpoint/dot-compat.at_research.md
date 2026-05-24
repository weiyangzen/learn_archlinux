# Research: sources/base-system/tar/tests/checkpoint/dot-compat.at

Source group: `group-009199-9e4e6f092207`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/tar/tests/checkpoint/defaults.at`
- **Purpose**: Verifies default checkpoint behavior when `tar` is run with `--checkpoint` during archive creation.
- **Important symbols/configuration**: `AT_SETUP`, `AT_KEYWORDS`, `CPT_CHECK`, `AT_CLEANUP`; command `tar --checkpoint -c -f ../a.tar .`; expected message includes `tar: Write checkpoint 10`.
- **Dependencies**: GNU Autotest `.at` framework macros plus project test helper macro `CPT_CHECK`; `tar` binary under test; writable parent path for `../a.tar`.
- **Integration role**: Baseline regression check for implicit/default checkpoint interval and default checkpoint reporting text.
- **Risks**: Output-string coupling is brittle (message wording, punctuation, localization, or stream-routing changes can fail test without functional break).
- **Study notes**: Use this as the canonical “default checkpoint” expectation before comparing interval/action variants.

### `sources/base-system/tar/tests/checkpoint/dot-compat.at`
- **Purpose**: Tests legacy/compatibility syntax for dot progress action with interval in one option (`--checkpoint=.2`).
- **Important symbols/configuration**: `AT_SETUP([dot action (compatibility syntax)])`; command `tar --checkpoint=.2 -c -f ../a.tar .`; expected repeated dot output (`.....`).
- **Dependencies**: Same Autotest + `CPT_CHECK` harness and `tar` runtime.
- **Integration role**: Guards backward compatibility for older CLI syntax, not just modern split options.
- **Risks**: If compatibility parser is removed/changed, this fails; exact dot count depends on fixture size/checkpoint cadence.
- **Study notes**: Compare directly with `dot-int.at` to confirm compatibility syntax maps to modern semantics.

### `sources/base-system/tar/tests/checkpoint/dot-int.at`
- **Purpose**: Validates explicit modern form of “dot action + custom interval.”
- **Important symbols/configuration**: `tar --checkpoint-action=dot --checkpoint=2 -c -f ../a.tar .`; expected dot sequence `.....`.
- **Dependencies**: Autotest macros, `CPT_CHECK`, GNU tar checkpoint-action implementation.
- **Integration role**: Functional equivalence anchor for explicit option pair; complements compatibility test coverage.
- **Risks**: Sensitive to checkpoint counting behavior and captured output formatting.
- **Study notes**: Pairwise comparison with `dot-compat.at` is useful for parser/option-normalization debugging.

### `sources/base-system/tar/tests/checkpoint/dot.at`
- **Purpose**: Confirms basic dot progress action works with default checkpoint interval.
- **Important symbols/configuration**: `tar --checkpoint-action=dot -c -f ../a.tar .`; expected single dot output (`.`).
- **Dependencies**: Autotest + helper macros and the `tar` executable.
- **Integration role**: Minimal action-only smoke test for checkpoint progress output.
- **Risks**: Test assumes stable fixture size that produces exactly one checkpoint at default interval.
- **Study notes**: This is the simplest “progress action enabled” case; useful first failure triage point for dot output regressions.

### `sources/base-system/tar/tests/checkpoint/interval.at`
- **Purpose**: Verifies non-default checkpoint interval behavior (`--checkpoint=2`) and resulting checkpoint numbers.
- **Important symbols/configuration**: Expects messages at checkpoints `2,4,6,8,10`; command `tar --checkpoint=2 -c -f ../a.tar .`.
- **Dependencies**: Autotest harness (`AT_*`, `CPT_CHECK`) and deterministic input set used by checkpoint tests.
- **Integration role**: Core numeric-interval regression test; validates progression math rather than alternate action rendering.
- **Risks**: Highly coupled to input size/block accounting; any fixture or blocking change can alter expected sequence.
- **Study notes**: Together with `defaults.at`, this establishes interval semantics; with `dot*` files, it completes action-vs-interval matrix coverage.

