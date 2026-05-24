# Research: sources/base-system/sudo/.github/workflows/codeql-analysis.yml

Source group: `group-008229-ae7b3e23722b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/sudo/.github/workflows/codeql-analysis.yml`

**Purpose**
- Runs GitHub CodeQL static analysis (`CodeQL Advanced`) on `main` for pushes, PRs, and weekly schedule (`25 15 * * 0`).

**Important Symbols / Configuration**
- `jobs.analyze.strategy.matrix.include`:
  - `language: c-cpp`, `build-mode: autobuild`
  - `language: python`, `build-mode: none`
- Permissions are minimal but sufficient for code scanning:
  - `security-events: write` (required to publish findings)
  - `packages: read`, `actions: read`, `contents: read`
- `github/codeql-action/init@v3` initializes analysis per matrix entry.
- Optional manual build guard:
  - Step runs only if `matrix.build-mode == 'manual'` and intentionally fails with instructions.
- `github/codeql-action/analyze@v3` publishes results with category `/language:${{matrix.language}}`.

**Dependencies**
- GitHub Actions runners (`ubuntu-latest`)
- `actions/checkout@v4`
- `github/codeql-action` v3 actions (`init`, `analyze`)
- CodeQL language support and autobuild behavior for repo layout

**Integration Role**
- Security/SAST gate for C/C++ and Python portions of the sudo source tree.
- Produces code-scanning alerts in GitHub Security tab and PR surfaces.

**Risks / Gaps**
- `autobuild` for C/C++ can miss nonstandard build flows; analysis quality drops if build detection fails.
- Python set to `build-mode: none` is fine for interpreted code, but coverage depends on file discovery and query scope.
- No custom query packs configured; relies on default suite only.
- Trigger scope is only `main` branch events; feature-branch push scanning is indirect (via PR).

**Study Notes**
- If C/C++ autobuild fails, switch that matrix entry to `manual` and add explicit build commands.
- Consider enabling `security-extended` / `security-and-quality` queries if broader checks are desired.
- Weekly cron is useful for drift detection beyond PR-time scanning.

---

### FILE: `sources/base-system/sudo/.github/workflows/main.yml`

**Purpose**
- Runs OSS-Fuzz CIFuzz on C changes to catch crash/security issues early, with SARIF upload to GitHub code scanning.

**Important Symbols / Configuration**
- Workflow name: `CIFuzz`.
- Triggers:
  - `push`/`pull_request` on `main`
  - Path filter limited to `**.c` and `**.h`
- Job `Fuzzing` on `ubuntu-latest` with `security-events: write`.
- Steps:
  - `build_fuzzers@master` (`oss-fuzz-project-name: sudoers`, `language: c`)
  - `run_fuzzers@master` with `fuzz-seconds: 600`, `output-sarif: true`
  - Upload crash artifacts only on failure if build succeeded
  - Upload SARIF always (if build succeeded) via `github/codeql-action/upload-sarif@v3`

**Dependencies**
- Google OSS-Fuzz CIFuzz actions from `google/oss-fuzz/...@master`
- GitHub SARIF upload action
- Existing OSS-Fuzz project config for `sudoers`

**Integration Role**
- Dynamic testing complement to CodeQL static analysis.
- Feeds fuzz findings into GitHub code scanning (SARIF), unifying security signal in repository UI.

**Risks / Gaps**
- Pinning actions to `@master` is supply-chain/stability risk; behavior may change unexpectedly.
- Path filter misses non-`.c/.h` fuzz-impacting changes (build scripts, config, dictionaries, corpora).
- `fuzz-seconds: 600` is short; useful for CI smoke fuzzing, not deep coverage.
- No matrix/platform diversity; single Linux environment only.

**Study Notes**
- Consider pinning to immutable commit SHAs for reproducibility/security.
- Expand path filters if fuzz harness behavior depends on build/config files.
- Keep this as fast CI fuzz check, with deeper fuzzing expected in upstream OSS-Fuzz continuous infra.

