# Research: sources/base-system/glibc/timezone/testdata/gen-XT5.sh

Source group: `group-003278-5eadba8f8352`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/timezone/testdata/XT1`

- **Purpose**: Crafted malformed `TZif2` timezone fixture used by `tst-tzset` regression testing (invalid header count handling).
- **Important symbols/config**:
  - `TZif2` magic (v2 file with dual headers).
  - Header count anomaly: `ttisutcnt = 0xFFFFFFFF`, `ttisstdcnt = 3`, `typecnt = 1`, `timecnt = 0` in first block.
  - Abbrev payload includes `XT1`; POSIX trailer is `XT10`.
- **Dependencies**:
  - Parsed by glibc timezone loader (`tzset`/`__tzfile_read` path).
  - Installed into build test dir via `timezone/Makefile` rule `$(testdata)/XT%`.
- **Integration role**:
  - `tst-tzset` sets `TZ=XT1` (with `TZDIR=$(testdata)`) and expects rejection/fallback (`tzname[0]` must not remain `"XT1"`).
- **Risks**:
  - Binary fixture is intentionally invalid; “cleanup” edits can silently remove regression coverage.
  - Relies on exact malformed counts; re-generating via normal `zic` would likely lose this edge case.
- **Study notes**:
  - Compare with `tzfile.h` field ordering when decoding counts.
  - These files were added with `tst-tzset` for BZ #17715-era robustness checks.

---

### `sources/base-system/glibc/timezone/testdata/XT2`

- **Purpose**: Companion malformed `TZif2` fixture targeting the other flag-count field.
- **Important symbols/config**:
  - `ttisutcnt = 3`, `ttisstdcnt = 0xFFFFFFFF`, `typecnt = 1`, `timecnt = 0`.
  - Abbrev `XT2`; POSIX trailer `XT20`.
- **Dependencies**:
  - Same `tzset` parser path and `Makefile` copy rule as XT1.
- **Integration role**:
  - Used by `tst-tzset` (`TZ=XT2`) to verify safe handling of oversized/invalid standard/UT indicator counts.
- **Risks**:
  - Count overflow/signedness assumptions are the core test vector; byte-level drift reduces value.
- **Study notes**:
  - XT1/XT2 together exercise both `ttisutcnt` and `ttisstdcnt` validation branches.

---

### `sources/base-system/glibc/timezone/testdata/XT3`

- **Purpose**: Malformed `TZif2` fixture where indicator-counts are inconsistent with `typecnt`.
- **Important symbols/config**:
  - `ttisutcnt = 16`, `ttisstdcnt = 1`, but `typecnt = 1`.
  - Abbrev `XT3`; POSIX trailer `XT30`.
- **Dependencies**:
  - Loaded via `TZDIR` testdata path; consumed by `tst-tzset`.
- **Integration role**:
  - `tst-tzset` uses `TZ=XT3`; file should not be accepted as a normal valid zone.
- **Risks**:
  - Tests parser bounds/consistency logic that can regress during refactors.
- **Study notes**:
  - Good specimen for verifying “indexed-by-type” constraints from `tzfile.h` comments.

---

### `sources/base-system/glibc/timezone/testdata/XT4`

- **Purpose**: Inverse inconsistency case to XT3 for crafted tzfile validation.
- **Important symbols/config**:
  - `ttisutcnt = 1`, `ttisstdcnt = 16`, `typecnt = 1`.
  - Abbrev `XT4`; POSIX trailer `XT40`.
- **Dependencies**:
  - Same as XT1–XT3 (`Makefile` copy + `tst-tzset` runtime parse).
- **Integration role**:
  - `tst-tzset` (`TZ=XT4`) confirms parser does not treat malformed counts as successful zone load.
- **Risks**:
  - Another byte-sensitive regression fixture; automated normalization tools are hazardous here.
- **Study notes**:
  - XT3/XT4 are paired “mismatched count” variants; keep both to preserve branch diversity.

---

### `sources/base-system/glibc/timezone/testdata/XT6`

- **Purpose**: Realistic tzfile fixture for bug 29951 (“daylight should stay set when last DST transition has no offset change”).
- **Important symbols/config**:
  - `TZif2` with 32 transitions, 4 local time types, 17 abbreviation chars.
  - Contains abbreviations like `LMT`, `CEST`, `CET`, `EET` and trailer `EET-2`.
- **Dependencies**:
  - Built by copying static fixture via `$(testdata)/XT%`.
  - Exercised by `timezone/tst-bz29951.c`.
- **Integration role**:
  - `tst-bz29951` sets `TZ=XT6`, expects `daylight != 0`, `timezone == -7200`, and verifies `localtime` reinitializes globals consistently.
- **Risks**:
  - Semantics depend on specific transition history; even minor binary edits can invalidate expected `daylight/timezone` behavior.
- **Study notes**:
  - Added in 2023-01-05 commit for bug 29951 alongside `time/tzfile.c` logic changes (`__tzfile_read`, `__tzfile_compute`).

---

### `sources/base-system/glibc/timezone/testdata/gen-XT5.sh`

- **Purpose**: Deterministically emits crafted `XT5` tzfile for BZ #28707 (truncated/slim tzcode edge case).
- **Important symbols/config**:
  - POSIX `sh` script with one `printf` of escaped binary.
  - Comment documents provenance: derived from `America/Asuncion`, tzlib/tzcode-2021e style slim output.
  - Key anomaly: second header has `typecnt=2` but transition-type index array effectively covers only one transition entry.
- **Dependencies**:
  - Invoked by `timezone/Makefile` rule:
    - `$(testdata)/XT5: testdata/gen-XT5.sh`
    - output redirected to temp then moved atomically.
  - Consumed by `tst-bz28707.c`.
- **Integration role**:
  - `tst-bz28707` sets `TZ=XT5`, calls `tzset`, then validates DST abbreviation (`tzname[1] == "-03"`) to ensure truncated-file handling remains functional.
- **Risks**:
  - Shell `printf` escape portability can be fragile across non-POSIX shells; build assumes POSIX `sh`.
  - Manual binary string is hard to review; accidental quoting/escape edits are high risk.
- **Study notes**:
  - Prefer regenerating/checking with `xxd` + `file` during maintenance.
  - Keep script comments aligned with actual emitted bytes and targeted bug behavior.

