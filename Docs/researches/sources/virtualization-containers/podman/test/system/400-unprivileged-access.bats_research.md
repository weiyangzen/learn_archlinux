# Research: sources/virtualization-containers/podman/test/system/400-unprivileged-access.bats

Source group: `group-034877-f39688b43fcf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/test/system/300-cli-parsing.bats`
Purpose: regression coverage for CLI parsing edge cases (`--label`, bad flags) plus extensive env/label file parsing semantics.

Important symbols/configuration: `_check_env` is core validator for NUL-delimited `env -0`; tests exercise `--env`, `-e`, `--env-file` (multiple files, override order), glob passthrough (`FOO*`), and `--label-file`.

Dependencies: shared `helpers` (`run_podman`, `assert`, `is`, `die`, `random_string`, remote detection), shell associative arrays, mounted temp files for cross-process env transfer.

Integration role: validates argument parsing/normalization across run/create/exec paths and protects behavior around unusual variable names/values.

Risks: relies on bash quirks (`read -d ''`, newline trimming), `eval export` usage, and partially ambiguous failure output in combined `--env`/`--env-file` checks.

Study notes: good reference for precedence rules (later env-file overrides earlier), glob behavior constraints (asterisk only meaningful at suffix), and odd-but-valid env key handling.

---

### `sources/virtualization-containers/podman/test/system/320-system-df.bats`
Purpose: validates `podman system df` totals, formatting modes (`table`, Go template, JSON), reclaimable-size behavior, and regressions for rootfs/infra containers.

Important symbols/configuration: `setup_file()` force-cleans pods/containers/volumes/images and prefetches image; table-driven assertions parse JSON fields via `jq`.

Dependencies: `helpers`, `jq`, architecture-specific size heuristics, image/volume/container lifecycle operations.

Integration role: protects user-facing storage accounting and machine-readable output stability for scripts/CI.

Risks: intentionally fuzzy size matching due cross-host variability; comments acknowledge frequent maintenance when test image changes; includes duplicate `"Local Volumes"` assertion line in one test.

Study notes: reclaimable metrics are known imperfect in some scenarios; tests codify accepted behavior even when semantically debatable.

---

### `sources/virtualization-containers/podman/test/system/330-corrupt-images.bats`
Purpose: destructive robustness tests for corrupted image store entries (missing manifest/blob) and cleanup command resilience.

Important symbols/configuration: quarantined storage via `_PODMAN_TEST_OPTS` (`vfs`, custom root/runroot), canonical test image constants, `_corrupt_image_test()` helper loops over corruption types and recovery commands.

Dependencies: local-only execution (`skip_if_remote`), filesystem mutation (`rm`, `umount`), helpers warning matchers (`allow_warnings`, `require_warning`).

Integration role: ensures `rmi`, `image prune`, and `system reset` can recover from broken metadata while surfacing warnings.

Risks: heavy filesystem side effects and mount-state flakiness (explicit umount retries); relies on specific error text patterns.

Study notes: good map of image-store paths (`*-images/$id/{manifest|blob-key}`) and expected degraded-mode warning classes.

---

### `sources/virtualization-containers/podman/test/system/331-system-check.bats`
Purpose: fault-injection suite for `podman system check` detect/remediate flows (`-r`, `-f`, `-m`).

Important symbols/configuration: deep use of `run_podman_testing` primitives to create/modify/remove layers, images, metadata, and container data; `make_layer_blob` and `testing_make_image_metadata_for_layer_blobs` synthesize OCI-like blobs/manifest/config.

Dependencies: testing helper binary APIs, tar/sha256sum/wc/dd, temp archives.

Integration role: exercises storage consistency checker against unmanaged layers, checksum mismatches, missing references/data items, and repair boundaries.

Risks: broad mutable state and many sequential assumptions; failures can cascade if intermediate corruption setup diverges.

Study notes: separates “detect only” vs “repair with force” behavior clearly; useful to understand storage graph invariants and metadata coupling.

---

### `sources/virtualization-containers/podman/test/system/400-unprivileged-access.bats`
Purpose: verifies storage hardening against unprivileged access and masking of sensitive host mount points in non-privileged containers.

Important symbols/configuration: generated `fail-if-writable` script executed via `chroot --userspec`; mask-point list for `/proc` and `/sys` checks via `stat`.

Dependencies: rootful/local requirements, storage driver branch (`vfs` exception), host tools (`find`, `chmod`, `chroot`, `stat`).

Integration role: security regression coverage for host filesystem isolation and mount masking.

Risks: checks can be host-shape dependent (some mount points absent); directory-link-count heuristic is explicitly weak.

Study notes: documents known caveat for rootless/cgroups-v1-era behavior and why some “No such file” outcomes are accepted.

---

### `sources/virtualization-containers/podman/test/system/410-selinux.bats`
Purpose: comprehensive SELinux labeling/relabeling behavior tests across run modes, namespace sharing, pods, runtime differences, and config overrides.

Important symbols/configuration: `check_label()` centralizes context/type/range assertions; extensive use of `--security-opt`, `:z/:Z`, pod modes, and `label_users=true`.

Dependencies: SELinux-enabled hosts, `secon`, runtime-specific behavior (`crun`/`runc`), local-only tests for runtime path/unshare.

Integration role: protects container/process label correctness and volume relabel semantics under many operational modes.

Risks: high environment sensitivity (runtime versions, distro policy differences, rootless constraints), regex-heavy matching of evolving runtime diagnostics.

Study notes: valuable matrix of when role should remain current user/role vs switch to `system_r`, and how pod infra influences shared MCS context.

---

### `sources/virtualization-containers/podman/test/system/420-cgroups.bats`
Purpose: targeted cgroup-manager and `--cgroups=disabled` regressions.

Important symbols/configuration: verifies persisted `.HostConfig.CgroupManager`; requires `crun` for disabled-cgroups behavior; checks stats exclusion for disabled-cgroup containers.

Dependencies: local cgroup capabilities, runtime detection, `podman info/inspect/stats`.

Integration role: ensures container restart/reuse paths honor initial cgroup config and do not break stats surfaces.

Risks: rootless+cgroupfs corner cases; runtime-dependent skip paths reduce coverage on some environments.

Study notes: concise file, mostly guarding known regressions (#7970 and stats behavior).

---

### `sources/virtualization-containers/podman/test/system/450-interactive.bats`
Purpose: PTY/interactive behavior validation (`-it`, TTY sizing, stdin/stdout terminal safety checks, passthrough-tty logging).

Important symbols/configuration: per-test PTY pair via `socat`; tests for `load`/`volume export` refusing terminal streams; CR (`\r`) handling.

Dependencies: `socat`, `stty`, `timeout`, conmon version gate, direct `PODMAN_CMD` invocation for terminal-redirection cases.

Integration role: protects UX and safety constraints for interactive commands and terminal I/O handling.

Risks: known flakes (TTY size test comments), PTY process cleanup sensitivity.

Study notes: good practical reference for when Podman should warn vs fail vs succeed with TTY/non-TTY stdin/stdout combinations.

---

### `sources/virtualization-containers/podman/test/system/500-networking.bats`
Purpose: large integration suite for core networking behavior: network CRUD, ports, pods `/etc/hosts`, reload/connect/disconnect/restart semantics, DNS/resolv.conf behavior, host mappings, inspect surfaces.

Important symbols/configuration: reusable helpers `_test_network_reload`, `_test_network_connect_disconnect`, `_test_network_after_restart`; frequent `CONTAINERS_CONF_OVERRIDE`; many random subnet/port allocators.

Dependencies: `helpers.network`, curl/wget/nslookup/nft/socat/ip netns, rootless/rootful mode branching, netavark vs non-netavark differences.

Integration role: central regression shield for container networking data plane + control plane behavior under dynamic lifecycle operations.

Risks: some tests explicitly non-parallelizable; random subnet helper not parallel-safe; host firewall mutation (`nft`) and environment variability can cause flakes.

Study notes: this file defines many expected invariants for persistent identity (IP/MAC preservation on reload vs change on reconnect/restart) and host alias behavior.

---

### `sources/virtualization-containers/podman/test/system/505-networking-pasta.bats`
Purpose: exhaustive pasta backend validation (addressing, routes, DNS, port forwarding matrix, transfer integrity, lifecycle, config options).

Important symbols/configuration: `pasta_test_do()` parses test names into execution parameters; `_set_opt` enforces non-conflicting inferred options; duplicate-combination guard via `tests_run`.

Dependencies: rootless only, `helpers.network`, `socat`, `ss`, optional `bytecheck` helper, host IPv4/IPv6 reachability.

Integration role: provides high-coverage combinatorial confidence for pasta networking semantics and forwarding correctness.

Risks: complexity concentrated in name parser and implicit defaults; timing sensitivity (port bind waits, IPv6 DAD sleep); large matrix can be expensive/flaky.

Study notes: strong example of declarative test expansion by test-name grammar; includes nuanced host.containers.internal expectations with special mapping behavior.

---

### `sources/virtualization-containers/podman/test/system/520-checkpoint.bats`
Purpose: checkpoint/restore behavior across basic lifecycle, export/import, file locks, network identity handling, latest/all selectors, and publish/default-host-IP interactions.

Important symbols/configuration: rootless skip with explicit “should fail rootless” intent, runtime capability gate (`$PODMAN_RUNTIME checkpoint --help`), many network/IP/MAC invariants.

Dependencies: CRIU-capable runtime, non-remote for some root/runroot tests, curl/network helpers, checkpoint archive files.

Integration role: regression net for stateful container migration and resumed runtime/network correctness.

Risks: long, stateful, and timing-sensitive; some assertions look typo-prone (e.g., `CHECKED_ROOTLESS` guard logic appears inconsistent with comment intent).

Study notes: especially useful for understanding expected IP/MAC persistence rules across restore modes and `--ignore-static-*` behavior.

---

### `sources/virtualization-containers/podman/test/system/550-pause-process.bats`
Purpose: validates rootless pause-process / namespace-handle lifecycle and recovery from stale state.

Important symbols/configuration: `_check_pause_process()` inspects `pause.pid` and `ns_handles`; tests use `system migrate`, manual kill/removal, and signal-proxy harness.

Dependencies: rootless/local constraints, helper modules (`registry`, `sig-proxy`), userns operations (`unshare`), process inspection.

Integration role: guards Podman rootless reexec/userns stability and resilience after abnormal process death.

Risks: process timing and PID reuse sensitivity; direct kill/removal can interact with concurrent runtime activity.

Study notes: demonstrates expected single-pause-process model and stale `pause.pid` self-healing diagnostics.

---

### `sources/virtualization-containers/podman/test/system/600-completion.bats`
Purpose: recursive shell-completion correctness checks using hidden cobra command `__completeNoDesc`.

Important symbols/configuration: `check_shell_completion()` introspects usage/help and argument tokens to validate dynamic suggestions (containers/images/pods/networks/volumes/secrets/registries/paths) and directives.

Dependencies: helper-generated fixture objects across states, completion directive parsing, remote-mode branches.

Integration role: protects CLI ergonomics and scripting/tooling that depend on completion semantics.

Risks: heavy coupling to help text/usage token formats and Cobra directive behavior; broad surface means updates can cause many brittle mismatches.

Study notes: includes inspect-format completion checks by object type and nuanced handling for commands with debug-only extra output.

---

### `sources/virtualization-containers/podman/test/system/610-format.bats`
Purpose: universal regression for Go-template `--format` parsing (`{{"\n"}}`) across commands supporting templates.

Important symbols/configuration: recursive `check_subcommand()` + command-specific `extra_args_table`; skips finicky command families (`machine`, `stats`) unless runtime checks pass.

Dependencies: command discovery helpers, `__completeNoDesc` probe for template-capable commands, optional machine support.

Integration role: catches format-argument parsing regressions and ensures commands with formatting hooks accept escaped-template strings.

Risks: depends on help output structure and manually maintained `extra_args_table`; misses new commands if discovery/arg mapping drifts.

Study notes: useful meta-test pattern combining command-tree recursion with capability probing.

---

### `sources/virtualization-containers/podman/test/system/620-option-conflicts.bats`
Purpose: verifies explicit incompatible-option diagnostics across create/run/cleanup/pull paths.

Important symbols/configuration: table-driven conflict matrix plus special-case checks for `--platform` with `--arch/--os` and `--uidmap` with pod join.

Dependencies: local mode (remote skipped), `parse_table`, pod setup for userns conflict case.

Integration role: enforces deterministic, user-friendly validation errors before runtime execution.

Risks: exact-string matching may break on minor wording changes; limited matrix scope to listed pairs.

Study notes: concise conflict-spec source; easy to extend with additional incompatible option pairs.

---

### `sources/virtualization-containers/podman/test/system/700-play.bats`
Purpose: broad `podman kube play`/`podman play kube` coverage: stdin/URL input, service containers, networks, read-only behavior, build contexts, annotations, init containers, hostports, configmaps, wait/interrupt cleanup, image volumes, pull policies, userns restore, and config-driven defaults.

Important symbols/configuration: `_write_test_yaml()` reusable YAML generator; heavy `CONTAINERS_CONF_OVERRIDE` usage; many scenario-specific inline YAMLs.

Dependencies: helpers (`network`, `registry`), buildah for external-storage conflict case, SELinux checks, HTTP server container for URL tests.

Integration role: major integration harness for Kubernetes YAML ingestion/execution semantics and Podman-specific extensions.

Risks: extremely broad and stateful; some tests non-parallel due build issues/userns constraints; behavior depends on host SELinux/logging/network/runtime traits.

Study notes: primary reference for Podman-specific kube-play extensions (service container naming, image-volume annotations, down/replace semantics).

---

### `sources/virtualization-containers/podman/test/system/702-artifact.bats`
Purpose: artifact-focused tests for created timestamp correctness, add/append/replace flows, option conflicts, and artifact mount validation timing.

Important symbols/configuration: `create_test_file()` random content helper; RFC3339 annotation check via `date -d`; teardown clears artifact store.

Dependencies: artifact command support, host `date` nanosecond parsing, mount type `artifact`.

Integration role: guards emerging artifact lifecycle semantics and user-visible metadata correctness.

Risks: marked non-parallel due known concurrent store issues; time-based assertions may be sensitive on unusual clocks.

Study notes: clearly codifies expectation that missing artifact should fail at `create` time, not delayed to container start.

---

### `sources/virtualization-containers/podman/test/system/710-kube.bats`
Purpose: tests `podman kube generate` output structure for containers/pods and config-driven generation type (Pod/Deployment/Job), plus specific options (unmask, volume name/path normalization).

Important symbols/configuration: `yaml2json()` abstraction (`yq` preferred, python fallback), jq-table assertions on selected fields, capabilities expectation JSON.

Dependencies: `helpers.network`, `jq`, `yq` or python+pyyaml, container/pod setup.

Integration role: ensures generated Kubernetes manifests preserve key runtime semantics and remain machine-verifiable.

Risks: partial-field assertions can miss newly added/changed fields; ordering/non-determinism handled but still may mask subtle regressions.

Study notes: good pattern for validating YAML via normalized JSON and focused key checks.

---

### `sources/virtualization-containers/podman/test/system/750-trust.bats`
Purpose: validates `podman image trust set/show` behavior for policy types, repo-specific overrides, JSON/raw outputs, and invalid type handling.

Important symbols/configuration: temp `policy.json`, transitions across `accept`/`reject` for `default` and `docker.io`.

Dependencies: local-only trust support, `jq`, `fmt`.

Integration role: protects policy editing/readback correctness for signature trust workflows.

Risks: mostly string-format assertions; changes to display formatting/order could require updates.

Study notes: compact sanity suite for trust policy lifecycle and output modes.

---

### `sources/virtualization-containers/podman/test/system/760-system-renumber.bats`
Purpose: smoke test for `podman system renumber` with volume lifecycle intact.

Important symbols/configuration: simple create→renumber→remove flow; setup skips remote.

Dependencies: basic helpers and local Podman storage operations.

Integration role: minimal regression guard ensuring renumber does not break volume management.

Risks: narrow coverage (single object type, no stress/failure paths).

Study notes: lightweight sentinel test rather than deep behavioral spec.

