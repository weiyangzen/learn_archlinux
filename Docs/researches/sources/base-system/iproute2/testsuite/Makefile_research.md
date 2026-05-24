# Research: sources/base-system/iproute2/testsuite/Makefile

Source group: `group-003360-f4f9a2716150`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iproute2/testsuite/Makefile`

### Purpose
Top-level test harness Makefile for `iproute2` testsuite. It discovers `tests/*.t` scripts, builds prerequisites, runs each test across available `iproute2/*` build variants, and writes per-test artifacts into `results/`.

### Important symbols / configuration
- `DEV := lo`: default network device passed into tests.
- `PREFIX := sudo -E unshare -n`: runs each test in a fresh network namespace with preserved env.
- `RESULTS_DIR := results`: output root for `.out`, `.err`, `.dmesg`.
- `TESTS`: recursively discovered test scripts under `tests/`, with `tests/` prefix stripped.
- `IPVERS`: candidate build trees under `iproute2/*` (excluding `iproute2/Makefile`).
- Kernel config sourcing:
  - prefers `/proc/config.gz`, else `/lib/modules/$(uname -r)/config` or `/boot/config-$(uname -r)`.
  - exports `CONFIG_*` entries by rewriting to `export CONFIG_*` in temp file `KENVFN`.

### Targets and flow
- `configure` → `make -C iproute2 configure`
- `compile` → `configure` + `generate_nlmsg` + `make -C iproute2`
- `generate_nlmsg` → `make -C tools` and later `./tools/generate_nlmsg`
- `alltests` → runs all discovered tests
- Per-test target `$(TESTS)`:
  1. validates `IPVERS` and `unshare` availability
  2. regenerates netlink message fixture
  3. clears/creates results dirs
  4. loads kernel `CONFIG_*` env
  5. loops each `IPVERS` build and executes `tests/$@` with env (`TC`, `IP`, `SS`, `BRIDGE`, `DEV`, `IPVER`, etc.)
  6. marks `SKIPPED` on exit 127, `FAILED` if `.err` exists, else `PASS`
  7. stores `dmesg` snapshot per run

### Dependencies
- Runtime tools: `make`, `sed`, `mktemp`, `gunzip/cat`, `uname`, `sudo`, `unshare`, `dmesg`.
- Build/test assets: `iproute2` subdir, `tools` subdir, `tests/*.t`.
- Privileges: `sudo` required (namespace + `dmesg` capture).
- util-linux `unshare` is explicitly required.

### Integration role
Bridges `iproute2` build outputs with testscripts by injecting binary paths (`TC/IP/SS/BRIDGE`) and kernel feature flags (`CONFIG_*`), enabling matrix-style validation across multiple built variants.

### Risks / caveats
- Uses fixed `/tmp` temp files and `sudo`; failures in cleanup or privilege prompts can disrupt automation.
- `testclean` runs before each test target, so previous results are erased unless orchestrated carefully.
- PASS/FAIL heuristic depends on existence of `.err` file, not explicit exit code (except 127 skip).
- Environment leak potential from `sudo -E`.
- Namespace creation and kernel config availability vary by host/container.

### Study notes
- Understand expected contract for `tests/*.t`: they consume env vars and write `ERRF` on failure.
- `IPVERS` naming directly affects output filenames (`$@.<variant>.{out,err,dmesg}`).
- Kernel config export suggests tests conditionally gate behavior on `CONFIG_*` flags.

