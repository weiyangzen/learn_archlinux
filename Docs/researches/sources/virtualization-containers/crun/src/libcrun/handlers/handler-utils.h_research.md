# Research: sources/virtualization-containers/crun/src/libcrun/handlers/handler-utils.h

Source group: `group-029465-6173e0a12aaa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/crun/src/libcrun/handlers/handler-utils.c`
- **Purpose:** Shared helper to decide whether a container should be handled by a WASM runtime handler.
- **Important symbols/config:** `wasm_can_handle_container()`, annotations `run.oci.handler` (`wasm`, `wasm-smart`) and `module.wasm.image/variant` (`compat`, `compat-smart`), suffix checks for `.wasm`/`.wat`.
- **Dependencies:** `libcrun_container_t` shape (`process->args[0]`), `find_annotation()`, `has_suffix()`.
- **Integration role:** Used by multiple WASM handlers (`wamr`, `wasmedge`, `wasmer`, `wasmtime`) as common dispatch logic.
- **Risks:** Handler selection is annotation- and entrypoint-string-based; malformed/misleading annotations can route to wrong runtime. Smart modes depend only on filename extension.
- **Study notes:** Precedence is `run.oci.handler` first, then `module.wasm.image/variant`; no fallback autodetection beyond these checks.

## `sources/virtualization-containers/crun/src/libcrun/handlers/handler-utils.h`
- **Purpose:** Header declaration for shared handler helper(s).
- **Important symbols/config:** `int wasm_can_handle_container(libcrun_container_t *, libcrun_error_t *);`.
- **Dependencies:** `../container.h`, libc headers.
- **Integration role:** Public contract for handler modules to reuse WASM eligibility logic.
- **Risks:** Minimal; API is tiny and centralized.
- **Study notes:** Any behavior changes in `wasm_can_handle_container` propagate to all WASM handlers.

## `sources/virtualization-containers/crun/src/libcrun/handlers/krun.c`
- **Purpose:** Full custom handler for running OCI workloads through `libkrun` microVMs, including SEV and AWS Nitro variants.
- **Important symbols/config:** `struct krun_config`; flavor constants (`sev`, `aws-nitro`); config files `/.krun_vm.json`, `.krun_config.json`, `/krun-sev.json`; resource annotations (`krun.cpus`, `krun.ram_mib`, `krun.gpu_flags`, `krun.nested_virt`, `krun.use_passt`, `krun.variant`); configure phases (`BEFORE_USERNS`, `AFTER_MOUNTS`); exported handler `handler_libkrun`.
- **Dependencies:** Heavy dynamic symbol loading via `dlopen`/`dlsym`; json-c usage for VM config; crun helpers for safe file operations, mounts/devices, FD closing; host device nodes (`/dev/kvm`, `/dev/sev`, `/dev/nitro_enclaves`); external `passt`.
- **Integration role:** Implements complete lifecycle: load runtime libs/context, mutate OCI resources for devices, stage config into rootfs, optionally start passt networking, configure VM/kernel/features, then `krun_start_enter`.
- **Risks:** Frequent `error(EXIT_FAILURE, ...)` hard exits reduce graceful error propagation; many runtime symbol expectations can break on lib version skew; optional flavor/device availability creates complex branches; passt process coordination is fragile if daemonization behavior changes.
- **Study notes:** Config precedence is explicit (`OCI annotations` over `krun_vm.json`); includes explicit rootfs-safe write path referencing CVE-2025-24965 mitigation; handle-pruning logic closes unused flavor libraries after selection.

## `sources/virtualization-containers/crun/src/libcrun/handlers/mono.c`
- **Purpose:** Custom handler to run `.NET` workloads via Mono runtime.
- **Important symbols/config:** `mono_exec()`, `mono_load()` (`dlopen("libmono-native.so")`), annotation gate `run.oci.handler=dotnet`, bind mounts `/etc/mono` and `/usr/lib/mono`; exported `handler_mono`.
- **Dependencies:** Mono embedding API (`mono_jit_init`, `mono_jit_exec`, etc.), crun mount helper.
- **Integration role:** Alternative runtime path selected by annotation; mounts Mono runtime assets into container and executes assembly entrypoint.
- **Risks:** Execution path uses process-level `exit` on failures; minimal argument shaping (`argv_mono` duplicates path) may be surprising; host-path bind mounts assume specific distro layout.
- **Study notes:** `mono_load` primarily validates runtime presence; actual execution uses linked Mono APIs directly.

## `sources/virtualization-containers/crun/src/libcrun/handlers/spin.c`
- **Purpose:** Handler for Spin-based WASM app execution.
- **Important symbols/config:** `spin_exec()` always runs `/bin/spin up --listen 0.0.0.0:80`; `spin_load()` checks `/usr/local/bin/spin`; `spin_can_handle_container()` matches entrypoint exactly `"/"`; exported `handler_spin`.
- **Dependencies:** Host static Spin CLI at fixed path; mount helper to bind `/usr/local/bin/spin` into container as `/bin/spin`.
- **Integration role:** Specialized handler that bypasses container entrypoint and launches Spin runtime directly.
- **Risks:** Very strict/opaque container match condition (`args[0] == "/"`); hardcoded listen address/port and HOME; relies on creating `/tmp`; behavior may conflict with user intent or network policy.
- **Study notes:** Mount configuration intentionally swallows `err` before return; indicates “best-effort” mount behavior expectations.

## `sources/virtualization-containers/crun/src/libcrun/handlers/wamr.c`
- **Purpose:** WASM handler implementation backed by WAMR (`libiwasm.so`).
- **Important symbols/config:** `libwamr_exec()` dynamically resolves extensive WAMR API set, loads module, configures WASI args/env, enables socket/ns lookup pools, runs `_start`; handler alias `"wasm"`; selection via shared `wasm_can_handle_container`.
- **Dependencies:** `dlopen("libiwasm.so")`, WAMR C API symbols, crun file-read and annotation utilities.
- **Integration role:** One of interchangeable WASM engines behind common handler-selection logic.
- **Risks:** Many required symbols => high ABI fragility; uses `error(EXIT_FAILURE, ...)` broadly; exception handling assumes non-NULL exception string and specific `"wasi proc exit"` behavior.
- **Study notes:** Explicitly passes container env/argv into WASI and pre-opens root-like dirs, so runtime sandbox surface is mostly delegated to handler/container setup.

## `sources/virtualization-containers/crun/src/libcrun/handlers/wasmedge.c`
- **Purpose:** WASM handler backed by WasmEdge runtime.
- **Important symbols/config:** `libwasmedge_exec()` sets proposals (BulkMemory, ReferenceTypes, SIMD), enables WASI host registration, optional plugin init via env (`WASMEDGE_PLUGIN_PATH`, `WASMEDGE_WASINN_PRELOAD`), runs `_start`; `libwasmedge_configure_container()` may bind mount `/usr/lib/wasmedge`; alias `"wasm"`.
- **Dependencies:** `dlopen("libwasmedge.so.0")`, WasmEdge C API symbols, container env/mount manipulation.
- **Integration role:** WASM engine option with plugin-awareness and WASI module initialization.
- **Risks:** Mount source string appears to contain trailing space (`"/usr/lib/wasmedge "`), likely causing ENOENT and silent plugin mount failure path; strong symbol coupling to specific lib version.
- **Study notes:** Runtime plugin loading behavior depends on environment variables already present in OCI process env.

## `sources/virtualization-containers/crun/src/libcrun/handlers/wasmer.c`
- **Purpose:** WASM handler using Wasmer C API.
- **Important symbols/config:** `libwasmer_exec()` supports `.wat` conversion (`wat2wasm`), builds WASI env, initializes imports/start function, executes module; alias `"wasm"` and shared can-handle helper.
- **Dependencies:** `dlopen("libwasmer.so")`, large set of Wasmer/WASI symbols, file I/O helpers and `has_suffix`.
- **Integration role:** Another drop-in WASM backend selected by shared annotation/variant logic.
- **Risks:** Extensive runtime symbol lookup surface; mixed handling of argv (joins extra args into one string for `wasi_config_arg`) can alter argument semantics; process exits on most errors.
- **Study notes:** Explicit stdout inheritance for WASI makes output integrate with container stdio.

## `sources/virtualization-containers/crun/src/libcrun/handlers/wasmtime.c`
- **Purpose:** WASM handler using Wasmtime C API with WASI.
- **Important symbols/config:** `libwasmtime_exec()` dynamically resolves Wasmtime/WASI API, optionally compiles WAT, configures WASI stdio/env/argv and preopen dir, links module, invokes default export; alias `"wasm"`.
- **Dependencies:** `dlopen("libwasmtime.so")`, many Wasmtime symbols, file I/O and suffix helpers.
- **Integration role:** Wasmtime-based execution path under the same custom handler framework and shared WASM dispatch helper.
- **Risks:** WAT conversion call appears suspicious (`wasmtime_wat2wasm((char *)&wasm_bytes, ...)`), which may indicate pointer misuse; many fatal exits; no trap object cleanup path shown.
- **Study notes:** Uses linker-based WASI wiring (`wasmtime_linker_define_wasi`) rather than manual import assembly, contrasting with Wasmer/WAMR patterns.

