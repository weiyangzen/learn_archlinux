# Research: sources/base-system/systemd/test/test-engine/unit-with-multiple-dashes.service

Source group: `group-009039-2150b0480931`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/test-engine/a-conj.service`
- **Purpose**: Synthetic test unit that creates contradictory ordering around `a.service`.
- **Important symbols/config**: `Requires=a.service`, `After=a.service`, `Before=a.service`, `ExecStart=true`.
- **Dependencies**: Hard requirement on `a.service`; both forward and reverse ordering edges to same unit.
- **Integration role**: Exercises dependency graph handling for impossible/self-contradicting order constraints.
- **Risks**: Can induce ordering-cycle diagnostics; behavior depends on cycle-breaking logic.
- **Study notes**: Compare with `d.service`/`e.service` cyclic patterns to see how `Requires` vs `Wants` changes outcomes.

### `sources/base-system/systemd/test/test-engine/a.service`
- **Purpose**: Core fixture unit in multiple dependency chains.
- **Important symbols/config**: `Requires=b.service`, `Before=b.service`.
- **Dependencies**: Strongly pulls in `b.service` while also forcing `a` before `b`.
- **Integration role**: Central node for cycle/conflict tests (`c`, `d`, `e`, `i`, `a-conj` depend or conflict with it).
- **Risks**: Combined with `b.service` relations can produce subtle ordering/requirement interactions.
- **Study notes**: Trace transactions where `a` is requested indirectly through `c` or `d`.

### `sources/base-system/systemd/test/test-engine/b.service`
- **Purpose**: Secondary fixture for optional pull-in behavior.
- **Important symbols/config**: `Wants=f.service`.
- **Dependencies**: Soft dependency on `f.service` only.
- **Integration role**: Anchor for `a.service` requirement and for units using `After=b.service` (`d`, `e`, `i`).
- **Risks**: `Wants` does not fail transaction when `f` fails/missing, which can hide assumptions in tests.
- **Study notes**: Useful for distinguishing required vs wanted propagation.

### `sources/base-system/systemd/test/test-engine/basic.target`
- **Purpose**: Realistic target fixture mirroring systemd boot-stage semantics.
- **Important symbols/config**: `Requires=sysinit.target`, `Wants=sockets.target timers.target paths.target slices.target`, `After=... tmp.mount`, `RequiresMountsFor=/var /var/tmp`, `Wants=tmp.mount`.
- **Dependencies**: Mix of hard and soft dependencies plus mount path requirements.
- **Integration role**: Provides non-trivial target graph for engine behavior around boot-like unit composition.
- **Risks**: External units (`sockets.target`, etc.) may be absent in isolated tests unless mocked/stubbed.
- **Study notes**: `RequiresMountsFor` is key: it expands into mount unit dependencies implicitly.

### `sources/base-system/systemd/test/test-engine/c.service`
- **Purpose**: Simple transitive requirement fixture.
- **Important symbols/config**: `Requires=a.service`.
- **Dependencies**: Hard dependency on `a.service` (thus indirectly on `b.service`).
- **Integration role**: Minimal wrapper to test transitive pull-in/ordering effects.
- **Risks**: Failures in `a` cascade directly.
- **Study notes**: Good baseline to compare against soft variant patterns (`Wants`-based units).

### `sources/base-system/systemd/test/test-engine/d.service`
- **Purpose**: Cyclic dependency stress case with hard dependency.
- **Important symbols/config**: `After=b.service`, `Before=a.service`, `Requires=a.service`.
- **Dependencies**: Hard requires `a`, but also orders itself before `a`; interacts with `a -> b` and `a before b`.
- **Integration role**: Designed to trigger/verify cycle detection and job pruning logic.
- **Risks**: Strong (`Requires`) cycle is likely fatal for parts of a transaction.
- **Study notes**: Contrast with `e.service` to observe cycle severity differences with `Wants`.

### `sources/base-system/systemd/test/test-engine/e.service`
- **Purpose**: Cyclic dependency stress case with soft dependency.
- **Important symbols/config**: `After=b.service`, `Before=a.service`, `Wants=a.service`.
- **Dependencies**: Soft wants `a`; same ordering pattern as `d`.
- **Integration role**: Tests whether soft edges allow transaction survival where hard edges would fail.
- **Risks**: Non-deterministic expectations if tests assume `a` always appears despite `Wants`.
- **Study notes**: Direct A/B with `d.service` is the intended learning path.

### `sources/base-system/systemd/test/test-engine/f.service`
- **Purpose**: Leaf/no-dependency fixture.
- **Important symbols/config**: Only `Description` and `ExecStart=true`.
- **Dependencies**: None explicit.
- **Integration role**: Target of `b.service`’s optional pull-in.
- **Risks**: Minimal; mainly validates passive pull-in semantics.
- **Study notes**: Use to confirm `Wants` behavior does not over-constrain ordering.

### `sources/base-system/systemd/test/test-engine/g.service`
- **Purpose**: Conflict semantics fixture.
- **Important symbols/config**: `Conflicts=e.service`.
- **Dependencies**: Mutual exclusion with `e.service` (one active implies stopping/preventing the other).
- **Integration role**: Used with `h.service` to test conflict resolution during pull-in.
- **Risks**: Conflict can cause job cancellation/replacement depending on transaction composition.
- **Study notes**: Observe behavior when `e` is already queued/active and `h` pulls in `g`.

### `sources/base-system/systemd/test/test-engine/h.service`
- **Purpose**: Indirect conflict trigger fixture.
- **Important symbols/config**: `Wants=g.service`.
- **Dependencies**: Soft pull-in of `g`, which conflicts with `e`.
- **Integration role**: Tests second-order effects: requesting `h` can introduce `g` and thus conflict with `e`.
- **Risks**: Because `Wants` is soft, resulting state may vary if conflict handling drops optional jobs.
- **Study notes**: Good case for transaction graph visualization (requested vs added vs dropped jobs).

### `sources/base-system/systemd/test/test-engine/i.service`
- **Purpose**: Mixed conflict + ordering fixture.
- **Important symbols/config**: `Conflicts=a.service d.service`, `Wants=b.service`, `After=b.service`.
- **Dependencies**: Soft dependency/order on `b`; explicit incompatibility with `a` and `d`.
- **Integration role**: Tests engine decisions when a unit needs `b` but forbids units tied to `b`/`a` cycle paths.
- **Risks**: Can provoke complex pruning: keeping `i` may force removal/stopping of other queued units.
- **Study notes**: Evaluate with scenarios where `a` or `d` is pre-requested to inspect precedence rules.

### `sources/base-system/systemd/test/test-engine/sysinit.target`
- **Purpose**: Boot initialization target fixture.
- **Important symbols/config**: `Wants=local-fs.target swap.target`, `After=...`, `Conflicts=emergency.service emergency.target`, `Before=emergency.service emergency.target`.
- **Dependencies**: Soft pull-in of fs/swap; explicit conflict/ordering against emergency units.
- **Integration role**: Baseline special-target behavior for startup-phase dependency logic.
- **Risks**: References to external targets/services require matching test environment assumptions.
- **Study notes**: The simultaneous `Conflicts` + `Before` pattern is important for controlled exclusion.

### `sources/base-system/systemd/test/test-engine/unit-with-multiple-dashes.service`
- **Purpose**: Naming/path parsing fixture for unit names with multiple `-`.
- **Important symbols/config**: `Description=A unit with multiple dashes`, `Documentation=man:test`.
- **Dependencies**: None explicit.
- **Integration role**: Ensures engine/unit loader handles dashed unit names consistently.
- **Risks**: Mainly around name escaping/derivation logic elsewhere in systemd.
- **Study notes**: Pair with tests that map unit names to slices/instance names if present in nearby suite.

