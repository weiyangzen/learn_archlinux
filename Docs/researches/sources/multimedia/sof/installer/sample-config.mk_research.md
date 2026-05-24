# Research: sources/multimedia/sof/installer/sample-config.mk

Source group: `group-025689-fa9cd53a705f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/installer/.gitignore`
**Purpose**
- Ignores generated staging artifacts matching `/staging/sof*` under `installer/` (for example versioned `sof`, `sof-vX`, likely related tree links).

**Important symbols/configuration**
- Pattern is anchored to this directory (`/staging/...`), not global repo-wide.
- Wildcard `sof*` intentionally covers base and version-suffixed outputs.

**Dependencies**
- Coupled to GNUmakefile targets that write `staging/sof`, `staging/sof-...`.

**Integration role**
- Keeps build/staging outputs out of VCS during firmware packaging and local deploy prep.

**Risks**
- Pattern does not ignore `staging/sof-tplg*` or `staging/tools*`; those could still appear as untracked unless ignored elsewhere.
- If someone stores manual files under `staging/sof*`, they are silently ignored.

**Study notes**
- Verify whether other ignore rules cover the rest of staging outputs for consistency with `clean`/`tarball` behavior.

---

## `sources/multimedia/sof/installer/GNUmakefile`
**Purpose**
- Orchestrates SOF installer staging: firmware (`sof*.ri`), logger dictionaries (`.ldc`), topologies (`sof-*.tplg`), and user tools, then optional `rsync` deployment or tarball packaging.
- Serves as a fast, parallelized wrapper over build scripts and incremental rebuild logic.

**Important symbols/configuration**
- Default goal: `stage`.
- Platform lists: `UNSIGNED_list` (defaults to `imx8m rn rmb vangogh mt8186 mt8195`), optional `SIGNED_list`, alias lists (`ALIAS_SAME_KEY_list`, `ALIAS_OTHER_KEY_list`).
- Toolchain selection: `TOOLCHAIN` auto-chooses `gcc` unless `XTENSA_TOOLS_ROOT` is set (`xcc`).
- Versioning: `SOF_VERSION ?= $(shell git describe --dirty)`; drives `VERSION_SUFFIX` and `staging/sof -> sof-<version>` symlink behavior.
- Paths: `BUILDS_ROOT`, `BUILD_TOOLS`, `STAGING_SOF`, `STAGING_SOF_TPLG`, `STAGING_TOOLS`.
- Deploy knobs: `FW_DESTDIR`, optional `USER_DESTDIR`.
- Reproducibility/testing knobs: `BUILD_ONLY_ONCE`, `COMPARE_REFS`, `IPC_VERSION`.

**Dependencies**
- External scripts: `../scripts/xtensa-build-all.sh`, `../scripts/build-tools.sh`.
- Build tools/utilities: `cmake`, `ninja`/Make backends, `install`, `ln`, `rsync`, `tar`, `tree`, `diff`, `file`, `grep`, `touch`.
- Expects build outputs at `${BUILDS_ROOT}/build_%_${TOOLCHAIN}/...`.

**Integration role**
- Bridges raw build artifacts into `/lib/firmware/intel/{sof,sof-tplg}`-compatible layout via staging.
- Supports partial target execution (e.g., only `topologies`) and safer non-root workflow (`stage` first, then `sudo make rsync`).
- Encodes compatibility/alias mapping across platform firmware names and signed/community directory structure.

**Risks**
- Concurrency hazard explicitly noted: `make -j ... stage rsync` may deploy before all builds complete.
- Incremental correctness risk when switching config/toolchain/IPC without `cleanall`.
- `SOF_VERSION` from `git describe --dirty` can introduce unstable directory names and symlink churn.
- Alias correctness depends on `target_of_<platform>` definitions in config; missing/incorrect mappings create broken links.
- `tree` command is used for reporting; environments lacking `tree` may fail user-facing checks/output steps.

**Study notes**
- Read this as a packaging/deploy orchestrator, not firmware compiler itself.
- Key flow: `stage -> (signed|unsigned|ldicts|aliases|topologies|tools) -> optional rsync/tarball/checktree/compare`.
- The comments document historical shift away from release packaging for older Intel signed firmware; current utility is primarily bulk local build/stage.

---

## `sources/multimedia/sof/installer/README.md`
**Purpose**
- Operator guide for using `installer/GNUmakefile` to prepare and deploy staged SOF firmware/topology trees.

**Important symbols/configuration**
- Main commands:
- `make -C installer/` (default `stage`)
- `sudo make -C installer/ rsync`
- `make -C installer/ stage rsync` (serial one-shot)
- Advises config override via `config.mk` copied from `sample-config.mk`.

**Dependencies**
- Assumes outputs from `./scripts/xtensa-build-all.sh` and `./scripts/build-tools.sh`.
- Assumes rsync-based deployment and Make target semantics.

**Integration role**
- Documents safe deployment pattern: stage locally first, inspect, then deploy (local or remote).
- Clarifies parallel build usage and why `stage` and `rsync` should not be combined in one parallel invocation.

**Risks**
- Command/path references mention `/lib/firmware/intel/sof` while some text and sample may vary across historical layouts; users should follow current Make defaults.
- Sample output appears historically mixed (includes legacy platforms), so not all entries are expected on current defaults.

**Study notes**
- Treat this as behavioral contract for target usage and operational sequencing, especially the `-j` caveat.

---

## `sources/multimedia/sof/installer/sample-config.mk`
**Purpose**
- Template of optional overrides for `config.mk` consumed by GNUmakefile (`-include config.mk`).

**Important symbols/configuration**
- Platform selection: `UNSIGNED_list`, `SIGNED_list`.
- Deploy destinations: `FW_DESTDIR`, `USER_DESTDIR` (supports remote rsync targets).
- Build flavor: `IPC_VERSION` passed to xtensa build script.
- Version naming override: `SOF_VERSION` (including blank to disable versioned top-level symlink behavior).
- Build output location: `BUILDS_ROOT`.
- Determinism/testing aid: `BUILD_ONLY_ONCE`.

**Dependencies**
- Semantics depend on Make variable override behavior and installer targets.
- Requires `cleanall` after changes to avoid stale/incremental mismatch (explicitly documented).

**Integration role**
- Central customization point for local environment, remote deployment, platform subset selection, and version directory strategy.

**Risks**
- Make distinction between undefined vs blank is critical; incorrect usage can unintentionally disable defaults.
- Changing `IPC_VERSION`, toolchain-affecting vars, or build roots without `cleanall` can produce inconsistent staged artifacts.
- Remote deploy variables can cause accidental push to wrong host/path if misconfigured.

**Study notes**
- This file is intentionally comment-heavy; operationally, the “copy to `config.mk` + cleanall after edits” rule is the key guardrail.

