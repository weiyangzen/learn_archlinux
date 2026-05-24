### `sources/virtualization-containers/libvirt/src/qemu/qemu_command.c` (chunk `d2c59879d11a-00002-of-00002`)

**Purpose (in this chunk)**
- Implements major mid/late-stage QEMU CLI assembly for a VM: NUMA/HMAT, memory devices, audio, graphics, networking, character devices, TPM, launch security, shmem/vsock/crypto/pstore, seccomp/compat flags, and final orchestration in `qemuBuildCommandLine()`.
- Also includes reusable “props builder” helpers that convert libvirt domain structs into QEMU JSON/object/netdev/device arguments.

**Important symbols and configuration paths**
- NUMA/HMAT:
  - `qemuBuildNumaCommandLine`, `qemuBuildNumaHMATCommandLine`, `qemuBuildNumaCPUs`
  - Enforces HMAT initiator rules and distance matrix emission.
- Audio:
  - `qemuBuildAudioCommandLineArg` + backend-specific helpers (`ALSA`, `JACK`, `PulseAudio`, `PipeWire`, etc.)
  - PipeWire env handling in `qemuBuildAudioPipewireAudioEnv`.
- Graphics:
  - `qemuBuildGraphics*CommandLine` for `SDL`, `VNC`, `SPICE`, `EGL_HEADLESS`, `DBUS`.
  - Per-type auth/TLS/SASL/options wiring.
- Networking:
  - `qemuBuildInterfaceConnect`, `qemuBuildInterfaceCommandLine`, `qemuBuildNetCommandLine`
  - Handles tap/vhost/vDPA FD setup, bandwidth/MTU/QoS, `-netdev` + NIC device/legacy forms.
- Devices/security:
  - Smartcard/shmem/serial/parallel/channel/console/redirdev/TPM/SEV/SEV-SNP/PV/TDX/vsock/crypto/pstore/panic/vmcoreinfo.
- Top-level flow:
  - `qemuBuildCommandLineValidate` pre-checks.
  - `qemuBuildCommandLine` orders all subsystem builders into one command.

**Dependencies and coupling**
- Heavy dependency on libvirt core types and helpers: `virDomainDef`, `virCommand`, `virJSONValue`, `virBuffer`, `virQEMUCaps`, storage/network/security subsystems.
- Capability-gated behavior via `virQEMUCapsGet(...)` and machine/arch checks (`ARCH_IS_X86`, ARM/RISCV/LoongArch checks).
- Integrates with host services/env: Open vSwitch, PipeWire/SDL env vars, SASL paths, TPM device nodes, fd passing.

**Integration role**
- This file segment is the central translation layer from normalized domain config to concrete QEMU argv/env/fd passing.
- It enforces ordering constraints and compatibility fallbacks before launch (or rejects unsupported combinations early).
- It bridges static config (domain XML-derived structs) and runtime host resources (fds, sockets, kernel devices).

**Notable risks and sharp edges**
- Ordering-sensitive arguments:
  - HMAT cache must follow HMAT latency/bandwidth.
  - `-display none`/`-nographic` ordering relative to serial/monitor is critical.
- Feature gating complexity:
  - Many code paths depend on precise `qemuCaps`; drift can cause false rejects or bad CLI.
- Resource lifecycle:
  - FD transfer/cleanup and nwfilter teardown paths must stay correct on partial failures.
- Security surface:
  - Env passthrough (`PIPEWIRE_*`, `SASL_CONF_PATH`, etc.) and secret-object wiring require careful review to avoid leaks/misconfiguration.
- Backend-specific validation gaps can propagate runtime QEMU errors if not caught in pre-validation.

**Study notes**
- Read this chunk as repeated pattern: `build props -> capability/validation checks -> add object/device/netdev args -> cleanup on error`.
- For debugging launch failures, start at `qemuBuildCommandLine()` call order, then inspect subsystem builder output one stage at a time.
- Good test targets: HMAT initiator edge cases, graphics TLS/SASL combos, net FD cleanup on failure, TPM passthrough open errors, and deprecation behavior mapping (`-compat`).
