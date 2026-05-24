# Research: sources/base-system/iproute2/netem/README.distribution

Source group: `group-003351-0f6bfbfa77a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iproute2/netem/.gitignore`
- **Purpose:** Ignores locally generated netem distribution artifacts.
- **Important symbols/configuration:** `*.dist`, `maketable`, `normal`, `pareto`, `paretonormal`.
- **Dependencies:** Tied to build outputs defined in the local `Makefile`.
- **Integration role:** Keeps generated binaries/tables out of version control while allowing source + seed data to remain tracked.
- **Risks/study notes:** `experimental.dist` is ignored by `*.dist`; reproducibility depends on keeping generator sources + `experimental.dat` stable.

### `sources/base-system/iproute2/netem/Makefile`
- **Purpose:** Builds distribution-generator tools and emits `.dist` table files for netem.
- **Important symbols/configuration:** `DISTGEN`, `DISTDATA`, `HOSTCC`, `CCOPTS=$(CBUILD_CFLAGS)`, `LDLIBS += -lm`, pattern rule `%.dist: %`.
- **Dependencies:** Includes `../config.mk`; needs C compiler and math library; generators depend on `../include`.
- **Integration role:** Produces installable table assets under `$(LIBDIR)/tc` (`install` target), likely consumed by `tc netem` distribution features.
- **Risks/study notes:** Build assumes host-executable tools (cross-build nuance handled via `HOSTCC`); `clean` removes generated binaries/tables only.

### `sources/base-system/iproute2/netem/README.distribution`
- **Purpose:** Explains theory and workflow for generating inverse-CDF lookup tables used for synthetic delay distributions.
- **Important symbols/configuration:** Concepts `F` (CDF), `G` (inverse CDF), discrete table `T`; practical defaults mention table size/factor and interpolation for gaps.
- **Dependencies:** Documentation references tools here (`maketable`, `stats`) and historical NIST Net workflow.
- **Integration role:** Serves as design rationale for why `.dist` tables approximate target distributions.
- **Risks/study notes:** Notes computational heaviness and approximate methods; emphasizes normalization and post-hoc scaling parameters (`mu`, `sigma`, `rho`) for real use.

### `sources/base-system/iproute2/netem/experimental.dat`
- **Purpose:** Raw observed sample series used to derive `experimental.dist`.
- **Important symbols/configuration:** Plain newline-separated floating-point values; consumed by `maketable`.
- **Dependencies:** Input to `maketable` (explicit in Makefile target `experimental.dist: maketable experimental.dat`).
- **Integration role:** Seeds one empirical distribution table instead of purely analytic normal/pareto forms.
- **Risks/study notes:** Contains long-tail outliers; table quality is only as good as this dataset’s representativeness and stationarity.

### `sources/base-system/iproute2/netem/maketable.c`
- **Purpose:** Converts sample data into a normalized inverse-distribution table (short-int values) suitable for netem.
- **Important symbols/configuration:** `TABLESIZE=16384/4`, `TABLEFACTOR=8192`, `DISTTABLEDOMAIN`, `DISTTABLEGRANULARITY=50000`, pipeline: `readdoubles` -> `arraystats` -> `makedist` -> `cumulativedist` -> `inverttable` -> `interpolatetable`.
- **Dependencies:** `math.h` (`sqrt`, `rint`), file metadata via `fstat`, libc allocation/IO.
- **Integration role:** Generator for `experimental.dist`; emits textual table values for later packaging/installation.
- **Risks/study notes:** Fixed-domain discretization can clip extremes; memory sizing from file size is heuristic; minimal input validation; interpolation fills sparse inverse bins with linear assumptions.

### `sources/base-system/iproute2/netem/normal.c`
- **Purpose:** Generates inverse lookup table approximating a standard normal distribution.
- **Important symbols/configuration:** `TABLESIZE=16384`, `TABLEFACTOR=NETEM_DIST_SCALE`, CDF via `erf`, sweep `x=-10..10` with step `0.00005`.
- **Dependencies:** `linux/pkt_sched.h` for `NETEM_DIST_SCALE`; math library for `erf`, `rint`.
- **Integration role:** Produces `normal.dist` used by netem distribution mode.
- **Risks/study notes:** `table[]` entries are assigned by rounded index; sparse overwrite behavior relies on dense sweep and may leave implicit assumptions about initialization/coverage.

### `sources/base-system/iproute2/netem/pareto.c`
- **Purpose:** Generates inverse lookup table for a Pareto-like long-tail distribution.
- **Important symbols/configuration:** Shape parameter `a=3.0`; transforms uniform quantiles via `pow`; centers/scales by `-1.5` and `(4/3)*TABLEFACTOR`.
- **Dependencies:** `linux/pkt_sched.h` scale constant, math library.
- **Integration role:** Produces `pareto.dist` for netem heavy-tail emulation.
- **Risks/study notes:** Hard-coded parameterization (`a`, centering/scaling) limits flexibility; upper clamp to `32767` may compress extreme tail.

### `sources/base-system/iproute2/netem/paretonormal.c`
- **Purpose:** Generates a mixed distribution table (`25% normal + 75% pareto`) to mimic observed latency behavior.
- **Important symbols/configuration:** `TABLESIZE=16384`, `TABLEFACTOR=NETEM_DIST_SCALE`, `paretovalue(i)`, blend `value=(normvalue+3*parvalue)/4`.
- **Dependencies:** Same math + kernel header dependencies as `normal.c`/`pareto.c`.
- **Integration role:** Produces `paretonormal.dist` as a practical compromise between Gaussian core and heavy tail.
- **Risks/study notes:** Mix weights and pareto shape are hard-coded; typo in comment (“Paretoormal”) indicates legacy carryover, not functional impact.

### `sources/base-system/iproute2/netem/stats.c`
- **Purpose:** Computes summary stats (`mu`, `sigma`, lag-1 `rho`) for a numeric sample stream.
- **Important symbols/configuration:** `stats(FILE*)` reads doubles, computes mean/stddev/correlation, prints formatted results.
- **Dependencies:** `fstat` for heuristic capacity sizing, `math.h` for `sqrt`.
- **Integration role:** Support tool to characterize datasets before/after distribution table generation (as described in README).
- **Risks/study notes:** Limited error handling (`fscanf`/allocation checks minimal); capacity heuristic may truncate very large inputs; `Rread` typo in comment reflects legacy source quality.

