# Research: sources/multimedia/sof/.agent/workflows/build_and_validate.md

Source group: `group-025669-809fcfca5893`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/.agent/workflows/build_and_validate.md`

**Purpose**
- Defines the required build/validation path for new C features in SOF.
- Enforces a QEMU-based Zephyr build + ztest validation loop.

**Important Symbols / Configuration**
- Virtualenv activation: `source ../.venv/bin/activate`
- Build command: `./scripts/xtensa-build-zephyr.py qemu_xtensa`
- Test command: `./scripts/sof-qemu-run.sh build-qemu_xtensa`
- Quality gates:
  - Build must be error-free and warning-free.
  - ztests must all pass.
  - New APIs/features need Doxygen comments; Doxygen build must be clean (no errors/warnings).

**Dependencies**
- Python virtual environment at `../.venv`.
- SOF scripts:
  - `scripts/xtensa-build-zephyr.py`
  - `scripts/sof-qemu-run.sh`
- QEMU Xtensa target and test artifacts (`build-qemu_xtensa`).
- Doxygen toolchain/config (not detailed in file).

**Integration Role**
- Acts as a CI-like local workflow contract for feature acceptance before merge/review.
- Connects implementation work to regression validation and documentation completeness.

**Risks**
- Tight coupling to specific build target (`qemu_xtensa`) may miss target-specific regressions elsewhere.
- Hidden environment drift risk if `../.venv` is stale/missing.
- “No warnings” policy can block progress if warning baselines differ across tool versions.

**Study Notes**
- Treat this as the minimum compliance path for C feature changes.
- Confirm where Doxygen build is invoked in repo automation (not specified here).
- Map these steps to any existing CI jobs to avoid duplicate/misaligned validation.

---

## `sources/multimedia/sof/.agent/workflows/module_development.md`

**Purpose**
- Describes expected flow for creating and validating a new audio processing module in SOF.

**Important Symbols / Configuration**
- Optional scaffold generation:
  - `./scripts/sdk-create-module.py --name <module_name> --version <version>`
- Functional validation path:
  - `./scripts/host-testbench.sh -l <path_to_module_library>`
- Documentation requirements:
  - Doxygen comments.
  - Doxygen build must be clean.
  - Add module `README.md`.

**Dependencies**
- Module scaffolding script: `scripts/sdk-create-module.py`.
- Host testbench runner: `scripts/host-testbench.sh`.
- Built module shared library path passed to `-l`.
- Doxygen tooling (details not provided).

**Integration Role**
- Provides a module-focused dev lifecycle: scaffold (optional) → implement → host-level validation → docs.
- Complements system-level QEMU workflow by validating module behavior in host testbench context.

**Risks**
- Optional scaffold step can lead to inconsistent structure if developers hand-roll modules.
- Host testbench validation may not fully capture full-system runtime interactions.
- Documentation compliance can be missed without explicit automated checks.

**Study Notes**
- Compare host testbench coverage against ztest/system simulation coverage for module changes.
- Identify canonical module layout conventions if scaffold step is skipped.
- Check whether README/Doxygen requirements are linted in CI or only expected by policy.

