# Research: sources/virtualization-containers/qemu/.gitlab-ci.d/custom-runners/ubuntu-24.04-aarch64.yml

Source group: `group-036055-28f37501327e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/.gitlab-ci.d/custom-runners/debian-13-ppc64le.yml`

- **Purpose:** Defines a ppc64le custom-runner build/test lane for Debian 13, centered on a reusable `.debian_ppc64le_template` plus one concrete job (`debian-13-ppc64le-default`).
- **Important symbols/config:** `extends: .custom_runner_template`, `tags: [debian_13, ppc64le]`, stage `build`, and rules gated by `QEMU_CI`, namespace, branch (`/^staging/`), pipeline source, and `PPC64LE_RUNNER_AVAILABLE`.
- **Build/test behavior:** Computes `JOBS=$(expr $(nproc) - 2)`, runs out-of-tree build (`mkdir build && cd build`), `../configure $CONFIGURE_ARGS`, `make -j"$JOBS"`, optional tests via `MAKE_CHECK_ARGS`.
- **Concrete job profile:** `MAKE_CHECK_ARGS: check-unit check-tcg check-softfloat`; comment documents excluded `qtest` due to issue `#3207`.
- **Dependencies:** Requires GitLab shared logic `scripts/ci/gitlab-ci-section`, base image/env prepared by `scripts/ci/setup/build-environment.yml`, GNU make/toolchain, and inherited `.custom_runner_template`.
- **Integration role:** Acts as architecture-specific CI signal for ppc64le in custom-runner matrix, mainly protecting non-x86 build/test health.
- **Risks:** Runner availability/env vars can silently suppress execution; manual rule for `QEMU_CI=="1"` may reduce automatic coverage; hardcoded test subset can miss regressions outside selected checks.

## FILE: `sources/virtualization-containers/qemu/.gitlab-ci.d/custom-runners/ubuntu-24.04-aarch64.yml`

- **Purpose:** Provides a richer aarch64 Ubuntu 24.04 CI matrix with multiple configure variants (static, debug, clang/ubsan, tci, no-tcg, etc.).
- **Important symbols/config:** Template `.ubuntu_aarch64_template` with tags `[ubuntu_24.04, aarch64]`, `JOBS=$(expr $(nproc) - 4)`, same configure/build/test flow; rules depend on namespace/branch, `QEMU_CI`, `AARCH64_RUNNER_AVAILABLE`, and non-scheduled pipelines.
- **Notable rule detail:** First rule hardcodes `CI_PROJECT_NAMESPACE == "qemu-project"` (not `$QEMU_CI_UPSTREAM`), unlike sibling files; possible intentional but worth consistency check.
- **Job variants:**  
  `all-linux-static` (`--static --disable-system`, `check-tcg`),  
  `all` (`check`, manual + allow_failure),  
  `without-defaults` (`--without-default-devices/features`, manual + allow_failure),  
  `alldbg` (`--enable-debug`, `check-tcg`),  
  `clang` (`--cc=clang --enable-ubsan`, manual + allow_failure),  
  `tci` (`--enable-tcg-interpreter`, manual + allow_failure),  
  `notcg` (`--disable-tcg --with-devices-aarch64=minimal`, manual + allow_failure).
- **Dependencies:** Same shared section helper + Ubuntu setup task `scripts/ci/setup/ubuntu/build-environment.yml`; compiler availability (gcc/clang), sanitizer runtime support, and QEMU test harness.
- **Integration role:** This is the widest architecture-specific stress lane among the three files, covering feature combinations and toolchain diversity on aarch64.
- **Risks:** Heavy use of `when: manual` + `allow_failure: true` weakens blocking guarantees; `nproc - 4` can underutilize or misbehave on small-core runners; variant drift risk if matrix isn’t periodically pruned/validated.

## FILE: `sources/virtualization-containers/qemu/.gitlab-ci.d/custom-runners/ubuntu-24.04-s390x.yml`

- **Purpose:** Defines s390x Ubuntu 24.04 custom-runner matrix with baseline, system-only, debug, clang, interpreter, and no-tcg modes.
- **Important symbols/config:** Template `.ubuntu_s390x_template`, tags `[ubuntu_24.04, s390x]`, `JOBS=$(expr $(nproc) - 1)`, rules keyed by upstream namespace, staging branch, `QEMU_CI`, `S390X_RUNNER_AVAILABLE`, and non-schedule source.
- **Job variants:**  
  `all-linux` (`--enable-debug --disable-system --disable-tools --disable-docs`, `check-tcg check`),  
  `all-system` (`--disable-user`, `check`, allow_failure),  
  `alldbg` (`--enable-debug`, `check`, manual + allow_failure),  
  `clang` (`--enable-ubsan`, `check`, manual + allow_failure),  
  `tci` (`--enable-tcg-interpreter`, manual + allow_failure, no explicit checks),  
  `notcg` (`--disable-tcg`, `check`, manual + allow_failure).
- **Dependencies:** Same helper script and Ubuntu build-environment provisioning; relies on s390x runner capacity and matching toolchain/test dependencies.
- **Integration role:** Supplies s390x-specific regression coverage and build-configuration diversity, complementing aarch64/ppc64le lanes in multi-arch CI.
- **Risks:** `tci` job lacks `MAKE_CHECK_ARGS` so tests may be skipped unless inherited externally; many non-blocking/manual jobs reduce strictness; runner-gated rules can hide architecture regressions when capacity is low.

**Study notes across all three files**

- Common pattern is a template-driven out-of-tree configure/build/test job with optional checks; architecture differences are mostly in tags, `JOBS` offset, and variant matrix.
- Gating strategy intentionally limits external-fork execution (`when: never` rule) and scheduled runs; this optimizes cost but reduces opportunistic coverage.
- Good follow-up reading targets: `.custom_runner_template` definition and CI variable sources (`QEMU_CI`, `*_RUNNER_AVAILABLE`, `QEMU_CI_UPSTREAM`) to fully understand when jobs appear vs. remain hidden/manual.

