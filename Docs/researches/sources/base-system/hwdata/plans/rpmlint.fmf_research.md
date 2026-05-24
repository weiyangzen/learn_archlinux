# Research: sources/base-system/hwdata/plans/rpmlint.fmf

Source group: `group-003305-e750a85f8545`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/hwdata/plans/basic.fmf`

**Purpose**
- Defines a basic validation plan for `hwdata` using `tmt`/`fmf`.
- Focus is environment prep plus running discovered tests (not explicitly listed in this file).

**Important Symbols / Configuration**
- `summary: Basic checks`: human-readable plan intent.
- `discover.how: fmf`: test discovery is metadata-driven from FMF test definitions in repo.
- `prepare.how: shell`: uses a raw shell pipeline for setup.
- `prepare.script`:
  - `dnf -y update`
  - `dnf -y install usbutils`
  - `dnf -y install python3-hwdata --setopt='tsflags='`
  - `dnf clean all`
- `execute.how: tmt`: execution delegated to tmt runner.

**Dependencies**
- Runtime/package deps installed in prep: `usbutils`, `python3-hwdata`.
- Infra/tooling deps implied: `dnf`, `tmt`, FMF metadata support.

**Integration Role**
- Serves as baseline functional/smoke plan in CI or local tmt runs.
- Uses FMF discovery, so it integrates with any tests tagged/defined elsewhere without enumerating them here.

**Risks**
- `dnf -y update` introduces non-reproducibility over time (moving package set).
- Shell chain with `&&` is fail-fast, but tightly coupled and less modular than separate `prepare` steps.
- `--setopt='tsflags='` changes install behavior; intent should be documented elsewhere to avoid confusion.
- No explicit test list in file: coverage depends entirely on external FMF metadata quality.

**Study Notes**
- Inspect sibling FMF test definitions to understand actual test scope.
- Verify why `python3-hwdata` needs `tsflags` override.
- Consider pinning or snapshotting package versions for deterministic research/CI comparisons.

---

## `sources/base-system/hwdata/plans/rpmlint.fmf`

**Purpose**
- Static packaging-quality check plan: runs `rpmlint` against `hwdata.spec`.

**Important Symbols / Configuration**
- `summary: Execute rpmlint on the spec file`.
- `discover.how: shell` with inline test:
  - `name: rpmlint`
  - `test: rpmlint hwdata.spec`
- `prepare` step:
  - `name: packages`
  - `how: install`
  - `package: [rpmlint]`
- `execute.how: tmt`.

**Dependencies**
- Explicit tool dependency: `rpmlint`.
- Implicit file dependency: `hwdata.spec` must exist at expected path in test context.
- Requires `tmt` execution environment.

**Integration Role**
- Acts as packaging-lint gate, complementary to functional/basic tests.
- Likely intended for CI stage focused on RPM spec hygiene/policy conformance.

**Risks**
- `rpmlint` rule set can vary by distro/version, causing environment-sensitive results.
- Single-command test may miss broader packaging checks (SRPM/RPM artifact lint) if not handled elsewhere.
- Path assumption (`hwdata.spec` in cwd) can break if test working dir changes.

**Study Notes**
- Capture rpmlint version in results for comparability.
- Check whether suppressions/config are defined elsewhere; none are visible here.
- If failures are noisy, split policy violations vs actionable packaging defects for triage.

