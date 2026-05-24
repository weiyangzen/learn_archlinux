# Research: sources/virtualization-containers/libvirt/ci/gitlab/container-templates.yml

Source group: `group-029532-ecc109f7ab39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/ci/gitlab/build-templates.yml`
- **Purpose:** Defines reusable GitLab CI build templates for native, cross, and Cirrus builds, including routing logic between prebuilt CI images and local build environments.
- **Important symbols/configuration:**  
  - Hidden jobs: `.gitlab_native_build_job`, `.gitlab_cross_build_job`, `.cirrus_build_job`.  
  - `IMAGE` defaults to `$CI_REGISTRY/$CONTAINER_UPSTREAM_NAMESPACE/libvirt/ci-$NAME...:latest`.  
  - Fallback/local mode triggers when `IMAGE == TARGET_BASE_IMAGE`, sourcing `ci/buildenv/*.sh` and running `install_buildenv`.  
  - Rule switches rely heavily on `CI_PIPELINE_SOURCE`, branch target/default checks, `RUN_PIPELINE`, `RUN_PIPELINE_UPSTREAM_ENV`, and `JOB_OPTIONAL`.  
  - MR `changes:` clauses force local base-image builds when CI/container definitions are touched.
- **Dependencies:** `ci/buildenv/$NAME.sh`, `ci/buildenv/$NAME-cross-$CROSS.sh`, `ci/cirrus/$NAME.vars`, `ci/cirrus/build.yml`, `cirrus-vars`, `cirrus-run`, registry images, and GitLab predefined env vars.
- **Integration role:** Core policy engine for build execution mode; downstream matrix jobs (in `builds.yml`) inherit behavior by `extends`.
- **Risks:** Rule complexity is high; easy to introduce overlap/gaps despite stated “logical inverse” intent. Reliance on mutable `latest` images can hide reproducibility regressions. Fork/upstream toggle logic is brittle if env vars are mis-set.
- **Study notes:** Compare this file with generated matrix files whenever build-trigger behavior looks wrong; most “why did this run/skip?” questions resolve here.

### FILE: `sources/virtualization-containers/libvirt/ci/gitlab/builds.yml`
- **Purpose:** Enumerates concrete build jobs (native, cross, Cirrus) and binds each to distro/arch/toolchain-specific variables.
- **Important symbols/configuration:**  
  - Native jobs (`x86_64-*`) and cross jobs (`*-debian-*`, `mingw*`) use `needs` on corresponding `*-container` jobs (optional).  
  - Key vars: `NAME`, `CROSS`, `TARGET_BASE_IMAGE`, optional `CC=clang`, `RPM=skip`, `MESON_ARGS`, `UBSAN_OPTIONS`, distro-specific flags.  
  - `allow_failure` distinguishes stable lanes vs rolling/experimental lanes (`rawhide`, `sid`, `edge`, `tumbleweed`).  
  - Some jobs publish `libvirt-rpms` artifacts (CentOS Stream/Fedora lanes).  
  - Cirrus jobs define VM image selector/type and package-manager commands for FreeBSD/macOS.
- **Dependencies:** Template jobs (`.native_build_job`, `.cross_build_job`, `.cirrus_build_job`), container jobs from `containers.yml`, Cirrus runtime/config.
- **Integration role:** This is the build matrix layer; it instantiates the templates into actual CI lanes used for compatibility coverage.
- **Risks:** Matrix drift (job names, `needs`, Dockerfile names) can silently break coverage. Optional `needs` plus `allow_failure` may mask image/build regressions.
- **Study notes:** Track which lanes are required vs informational; failures in `allow_failure: true` jobs can still signal upcoming breakage in future distro/toolchain releases.

### FILE: `sources/virtualization-containers/libvirt/ci/gitlab/container-templates.yml`
- **Purpose:** Defines reusable container build/publish job used to create CI images consumed by build jobs.
- **Important symbols/configuration:**  
  - Hidden template `.container_job` uses `docker:latest` + `docker:dind`.  
  - Builds `ci/containers/$NAME.Dockerfile`, pushes tag `$CI_REGISTRY_IMAGE/ci-$NAME:latest`.  
  - Publishing rules: only upstream default-branch pushes with CI/container file changes, or explicit web/api/schedule republish (`RUN_CONTAINER_BUILDS=="1"`).  
  - Explicitly blocks MR-based publishing.
- **Dependencies:** Docker-in-Docker capable runner, registry credentials (`CI_REGISTRY_*`), Dockerfiles under `ci/containers/`.
- **Integration role:** Supplies prebuilt images that allow faster/non-local build paths in `build-templates.yml`.
- **Risks:** `latest` tag mutability reduces traceability; dind instability or auth issues block image refresh; forks cannot publish, so stale upstream images can affect fork test realism.
- **Study notes:** If build jobs unexpectedly fall back to local env or fail package expectations, verify recent container publish events and affected Dockerfile changes.

### FILE: `sources/virtualization-containers/libvirt/ci/gitlab/containers.yml`
- **Purpose:** Concrete container-job matrix for native and cross environments.
- **Important symbols/configuration:**  
  - Each job extends `.container_job` and sets `NAME` to a Dockerfile identity (`almalinux-9`, `debian-12-cross-aarch64`, `fedora-44-cross-mingw64`, etc.).  
  - `allow_failure` is stricter on stable lanes, looser on rolling/experimental lanes.  
  - `JOB_OPTIONAL` appears on selected jobs, matching optional-trigger behavior elsewhere.
- **Dependencies:** `container-templates.yml` template and matching Dockerfiles (`ci/containers/$NAME.Dockerfile`).
- **Integration role:** Produces the image inventory that `builds.yml` jobs reference via `needs` and template default `IMAGE` naming.
- **Risks:** Name mismatches between job IDs, `NAME`, and Dockerfile filenames can break generation/pull flow. Optional/failable container jobs can leave stale images in use.
- **Study notes:** Validate three-way consistency: job name in this file, `needs` target in `builds.yml`, and `NAME`-derived Dockerfile/tag path.

### FILE: `sources/virtualization-containers/libvirt/ci/gitlab/sanity-checks.yml`
- **Purpose:** Runs DCO compliance checks as a lightweight sanity stage.
- **Important symbols/configuration:**  
  - Job `check-dco` uses `registry.gitlab.com/libvirt/libvirt-ci/check-dco:latest`.  
  - Script: `/check-dco "$RUN_UPSTREAM_NAMESPACE"`.  
  - Runs on MR pipelines automatically; fork push pipelines depend on `RUN_PIPELINE` / `RUN_PIPELINE_UPSTREAM_ENV` toggles (manual vs on_success).  
  - `GIT_DEPTH: 1000` increases history availability.
- **Dependencies:** `check-dco` image/tooling and sufficient git history.
- **Integration role:** Early contribution-policy gate before heavier CI stages.
- **Risks:** Depth limit may still be insufficient for unusual histories; no explicit upstream push rule here means DCO enforcement is primarily MR/fork-push scoped.
- **Study notes:** For unexpected DCO pass/fail behavior, inspect pipeline source type first; this file is highly source-condition dependent.

