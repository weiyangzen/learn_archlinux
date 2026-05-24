# Research: sources/graphics/mesa/docs/ci/structured-tagging.rst

Source group: `group-020586-70762d1ddf1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/docs/ci/LAVA.rst`
- **Purpose:** Operational guide for Mesa’s LAVA-based hardware CI: lab setup, runner wiring, job routing, and artifact/trace caching.
- **Important symbols/config:**
  - Runner tags like `mesa-ci-x86-64-lava-$DEVICE_TYPE` for device affinity.
  - `lavacli.yaml` (`token`, `uri`, `username`) mounted into runner container.
  - GitLab runner `config.toml` knobs: `network_mode="host"`, `volumes`, `environment` (`LAVA_HTTP_CACHE_URI=...`).
- **Dependencies:** LAVA instance, `gitlab-runner`, Docker executor, `lavacli`, nginx+lua module for cache proxy.
- **Integration role:** Connects Mesa GitLab CI jobs to physical boards managed by LAVA; defines how kernel/dtb/ramdisk-based test deployment is performed and optimized.
- **Risks:**
  - Mis-tagged runner can consume unrelated freedesktop jobs.
  - API token is intentionally non-secret; abuse surface is governed by LAVA permissions.
  - Host networking/volume misconfig can break lab access.
  - Cache misconfiguration can cause stale/incorrect artifact delivery.
- **Study notes:** Cross-read with `fdo-cache` and `uri-caching.conf` to understand the cache path and auth/query handling semantics.

---

### `sources/graphics/mesa/docs/ci/bare-metal.rst`
- **Purpose:** Deprecation notice for Mesa bare-metal CI path.
- **Important symbols/config:** No active config; points users to CI-tron and LAVA.
- **Dependencies:** External docs (`docs.ci-tron.dev`) and local `LAVA` doc.
- **Integration role:** Prevents new investment in deprecated CI infrastructure.
- **Risks:** Legacy users may still rely on removed workflows; migration friction if docs elsewhere are outdated.
- **Study notes:** Treat this as policy, not implementation detail.

---

### `sources/graphics/mesa/docs/ci/docker.rst`
- **Purpose:** Architecture and operational expectations for Docker-based Mesa CI (notably llvmpipe/softpipe and shared runners).
- **Important symbols/config:**
  - Container rebuild trigger tied to `FDO_DISTRIBUTION_TAG` changes.
  - Job sharding via GitLab `parallel` and `deqp-runner.sh`.
  - DUT requirements: stable kernel/GPU reset, Docker support, local storage, `/dev/dri` pass-through in `config.toml`.
- **Dependencies:** GitLab runner infra, Docker daemon, CTS assets, deqp/piglit orchestration scripts.
- **Integration role:** Core software-only and some hardware test execution model for Mesa CI.
- **Risks:**
  - Flaky GPU reset can create cross-MR contamination.
  - Docker image churn can exhaust disk without pruning.
  - Public runner exposure allows untrusted code execution on DUTs.
- **Study notes:** Align with `index.rst` CI reliability/turnaround requirements and farm management practices.

---

### `sources/graphics/mesa/docs/ci/fdo-cache`
- **Purpose:** nginx site config implementing HTTP caching/proxy behavior for LAVA/Mesa CI artifacts and traces.
- **Important symbols/config:**
  - `proxy_cache_path ... keys_zone=my_cache ... max_size=50g inactive=2w`.
  - Endpoints: `/cache`, `/force_cache` (override no-cache), `/fdo_cache` (query-stripped cache key), `/tmp` alias for LAVA artifacts.
  - Uses `snippets/uri-caching.conf` and lua-derived cache key logic.
- **Dependencies:** nginx, `libnginx-mod-http-lua`, local resolver (`8.8.8.8`), LAVA artifact directory.
- **Integration role:** Bandwidth/runtime optimization layer for repeated downloads in CI jobs.
- **Risks:**
  - Header/query normalization can unintentionally broaden cache sharing.
  - `proxy_ignore_headers` may cache content upstream marked non-cacheable.
  - Listener/address defaults may expose cache broadly if network segmentation is weak.
- **Study notes:** Review auth/query treatment jointly with `uri-caching.conf` to validate tenancy/security assumptions.

---

### `sources/graphics/mesa/docs/ci/index.rst`
- **Purpose:** Top-level Mesa CI governance and operations reference (GitLab CI behavior, farms, traces, runners, tooling, policies).
- **Important symbols/config:**
  - Core files: `.gitlab-ci.yml`, `.gitlab-ci/`.
  - Farm toggle mechanism: `git mv .ci-farms{,-disabled}/$farm_name`.
  - Runtime control variable: `DEQP_FRACTION`.
  - Token usage for tooling (`bin/ci/ci_run_n_monitor.py`, `bin/ci/marge_queue.sh`).
- **Dependencies:** GitLab project/fork settings, Marge bot workflow, CI dashboards, external test suites.
- **Integration role:** Canonical playbook for contributors/maintainers to keep CI stable, fair, and fast.
- **Risks:**
  - Operational mistakes (wrong farm disable/enable MR scope) can impact unrelated farms.
  - Restricted traces access rules can confuse fork users.
  - Manual-job heavy validation can increase queue pressure.
- **Study notes:** This is the anchor doc; subordinate docs (`LAVA`, `docker`, `kernel`, `structured-tagging`, etc.) are referenced from here.

---

### `sources/graphics/mesa/docs/ci/kernel.rst`
- **Purpose:** Procedure for upreving Linux kernel used by Mesa GitLab CI, with validation workflow across architectures.
- **Important symbols/config:**
  - Kernel repo: `https://gitlab.freedesktop.org/gfx-ci/linux`.
  - Tag convention: `vX.YZ-for-mesa-ci-<shortSHA>`.
  - Mesa tag pointer: `.gitlab-ci/image-tags.yml` `KERNEL_TAG`.
  - Kconfig merge via `merge_config.sh`; platform config file mapping provided.
  - Mentions `KERNEL_URL` update in `debian/x86_test-gl`.
- **Dependencies:** gfx-ci/linux branch/tag workflow, local cross-compilation toolchains, full CI pipeline signal.
- **Integration role:** Controls kernel baseline for many DUTs/jobs; critical for enabling new UAPI/driver fixes.
- **Risks:**
  - Broad side effects across heterogeneous hardware.
  - Infra noise (LAVA timeouts, network) can mask true regressions.
  - Partial config drift from defconfig+Mesa overlay merge.
- **Study notes:** Strong emphasis on A/B pipeline comparison against same base ref before/after uprev.

---

### `sources/graphics/mesa/docs/ci/local-traces.rst`
- **Purpose:** How to replay and validate traces locally, including CI-like piglit replay simulation.
- **Important symbols/config:**
  - Tools: `apitrace`, `renderdoc` (optional), `piglit`.
  - Env vars: `PIGLIT_REPLAY_DEVICE_NAME`, `PIGLIT_REPLAY_DESCRIPTION_FILE`, optional `MESA_GLSL_VERSION_OVERRIDE`, `MESA_GL_VERSION_OVERRIDE`.
  - Commands for direct replay and checksum compare.
- **Dependencies:** Local trace files from `traces-db`, piglit replayer scripts, working Mesa runtime.
- **Integration role:** Developer-side repro/debug path before consuming shared CI resources.
- **Risks:**
  - Local env mismatch vs CI can produce false confidence.
  - YAML URL/path rewrites for `file://` can be error-prone.
- **Study notes:** Useful bridge between trace failures in CI and deterministic local diagnosis.

---

### `sources/graphics/mesa/docs/ci/skqp.rst`
- **Purpose:** Explains SkQP’s role in Mesa CI and how failures/threshold behavior are interpreted.
- **Important symbols/config:**
  - SkQP includes rendering and unit tests across GL/GLES/Vulkan backends.
  - Results collected by `deqp-runner` under job artifacts.
  - Expected failures tracked in `*-fails.txt`.
- **Dependencies:** Skia/SkQP test assets, deqp-runner artifact handling, CI fail-list management.
- **Integration role:** Conformance-like quality signal focused on Skia/GPU behavior.
- **Risks:**
  - Pixel threshold tolerance can hide or over-report borderline rendering behavior.
  - Doc has a likely formatting typo near `````*-fails.txt`` file.``, which may confuse readers.
- **Study notes:** Mesa policy here is strict: no threshold tuning in Mesa CI; deviations tracked as expected fails.

---

### `sources/graphics/mesa/docs/ci/structured-tagging.rst`
- **Purpose:** Specification for deterministic component tagging and build/test-time verification in CI.
- **Important symbols/config:**
  - Tag source: MD5 of build script + relevant inputs.
  - Declaration source: `.gitlab-ci/conditional-build-image-tags.yml`.
  - Verification functions: `ci_tag_build_time_check`, `ci_tag_test_time_check`.
  - Stored tag artifact path: `/mesa-ci-build-tag/<COMPONENT>_TAG`.
  - Management script: `bin/ci/update_tag.py` (`--list`, `--all`, `--include`, `--check`).
- **Dependencies:** Build scripts matching `build-*.sh`, `setup_test_env.sh` helpers, YAML include chain (`image-tags.yml` and container tag files), Python deps from `bin/ci/requirements.txt`.
- **Integration role:** Consistency/safety mechanism preventing stale image/tag drift and ensuring tests match build provenance.
- **Risks:**
  - Local tag computation may differ from CI due to missing YAML env context.
  - Manual update requirements can leave declaration drift.
  - Minor naming inconsistency in doc text (`ci_build_time_tag_check` vs `ci_tag_build_time_check`) could mislead implementers.
- **Study notes:** Early pre-build checks plus test-time validation provide defense-in-depth; test-time failure is the final guardrail.

---

### `sources/graphics/mesa/docs/ci/uri-caching.conf`
- **Purpose:** Shared nginx snippet for URI-based proxying/caching with Lua-based URL/auth extraction and redirect rewriting.
- **Important symbols/config:**
  - `set_by_lua` parses `arg_uri` into scheme/auth/host/path.
  - Authorization propagation via header pass-through or Basic auth from URI auth segment.
  - `header_filter_by_lua_block` rewrites upstream `Location` to `/cache?uri=<encoded>`.
  - Exposes cache status header `X-GG-Cache-Status`.
- **Dependencies:** nginx Lua module (`ngx.*` APIs), inclusion from site config (`fdo-cache`).
- **Integration role:** Core request-normalization logic used by Mesa CI cache proxy endpoints.
- **Risks:**
  - Parsing/regex edge cases can misroute or downgrade security expectations.
  - Handling auth in URI/header path requires careful trust boundaries and logging hygiene.
  - 404 fallback hack may mask malformed URI diagnostics.
- **Study notes:** This file is the behavioral core; `fdo-cache` mainly supplies policy knobs (TTL, cache keys, endpoint routing).

