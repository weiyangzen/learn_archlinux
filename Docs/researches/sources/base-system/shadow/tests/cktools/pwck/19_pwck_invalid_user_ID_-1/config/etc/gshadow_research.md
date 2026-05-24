# Research: sources/base-system/shadow/tests/cktools/pwck/19_pwck_invalid_user_ID_-1/config/etc/gshadow

Source group: `group-004988-8524bf5fd44b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Baseline group database fixture for a `pwck` negative-ID test case; provides valid-looking group definitions plus a `foo` group.
- **Important symbols/config**: `foo:x:1000:` aligns with `foo`’s primary GID in `passwd`. Standard system groups (`root`, `daemon`, `nogroup`, etc.) are present to resemble a realistic distro file.
- **Dependencies**: Must stay name/GID-consistent with `passwd` (`foo` uses GID `1000`) and with `gshadow` (same group names).
- **Integration role**: Supports cross-file consistency checks so the test isolates UID validation rather than group-file corruption.
- **Risks**: If `foo` group or GID mapping changes, failures may shift from “invalid UID” to unrelated group-consistency errors.
- **Study notes**: The fixture is intentionally “mostly normal” to keep test signal focused on one bad field in `passwd`.

### `config/etc/gshadow`
- **Purpose**: Companion secure group database for the same fixture set.
- **Important symbols/config**: Group-name mirror of `group`; includes `foo:*::`. Most entries use locked password marker `*`; `crontab`/`Debian-exim` use `x`.
- **Dependencies**: Must remain synchronized with `group` names; `pwck`/related tooling may validate presence and structural correctness across both files.
- **Integration role**: Prevents missing-`gshadow` noise during test execution.
- **Risks**: Name drift vs `group` can introduce secondary diagnostics that obscure the UID `-1` target behavior.
- **Study notes**: Password-marker differences (`*` vs `x`) appear fixture-realism oriented, not central to this case.

### `config/etc/passwd`
- **Purpose**: Primary trigger file for this case (`19_pwck_invalid_user_ID_-1`).
- **Important symbols/config**: `foo:x:-1:1000::/home:/bin/sh` is the key invalid record; UID is `-1` while GID points to existing `foo` group (`1000`).
- **Dependencies**: `foo` must exist in `shadow`; primary group must exist in `group`/`gshadow`.
- **Integration role**: Supplies the malformed UID while keeping other account fields structurally valid, isolating parser/validator behavior in `pwck`.
- **Risks**: UID signedness/parse edge cases are possible (`-1` may be mishandled if converted to unsigned types). Tool behavior may vary by implementation details.
- **Study notes**: This is a classic boundary/invalid-domain test for numeric account identifiers.

### `config/etc/shadow`
- **Purpose**: Secure password database companion ensuring account-name parity with `passwd`.
- **Important symbols/config**: Includes `foo:!:12977:0:99999:7:::`; `!` indicates locked password, not malformed structure.
- **Dependencies**: Username set should match `passwd` entries used in the fixture (`foo` included).
- **Integration role**: Keeps shadow linkage valid so `pwck` findings can focus on the bad UID field.
- **Risks**: Missing/mismatched `foo` here would create additional errors and dilute test specificity.
- **Study notes**: Aging fields are uniform and conventional, indicating this file is support context rather than the fault source.

