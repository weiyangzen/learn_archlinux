# Research: sources/virtualization-containers/qemu/include/standard-headers/linux/input-event-codes.h

Source group: `group-036458-7c7555c3e1ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/include/standard-headers/linux/const.h`
- **Purpose:** Cross-language constant/typing helpers used by both C and assembly UAPI headers.
- **Important symbols/config:** `_AC`, `_AT`, `_UL`, `_ULL`, `_BITUL`, `_BITULL`, `_BIT128`, `__ALIGN_KERNEL`, `__ALIGN_KERNEL_MASK`, `__KERNEL_DIV_ROUND_UP`.
- **Dependencies:** None beyond compiler builtins/types; behavior branches on `__ASSEMBLY__`.
- **Integration role:** Foundational macro layer reused by other exported Linux headers (for example `ethtool.h`, `kernel.h`).
- **Risks:** Bit-shift misuse (`x` >= width), subtle type changes between asm/C paths, and `_BIT128` intentionally unavailable in asm contexts.
- **Study notes:** Treat as ABI utility glue; verify callers’ shift bounds and integer type expectations.

## FILE: `sources/virtualization-containers/qemu/include/standard-headers/linux/ethtool.h`
- **Purpose:** Full ethtool userspace ABI: ioctl command IDs, data structs, capability flags, link modes, and helper inlines.
- **Important symbols/config:**  
  - Legacy vs modern link APIs: `struct ethtool_cmd` (deprecated) vs `struct ethtool_link_settings`.  
  - Core ioctl command namespace: `ETHTOOL_G*` / `ETHTOOL_S*`.  
  - Large capability enums/bitmaps: link modes (`ethtool_link_mode_bit_indices`), feature flags, RSS/flow steering, FEC, PHY tunables, string-set IDs.
- **Dependencies:** `net/eth.h`, `standard-headers/linux/const.h`, `standard-headers/linux/types.h`, `standard-headers/linux/if_ether.h`, `<limits.h>`.
- **Integration role:** QEMU’s kernel-UAPI mirror for network tooling/guest compatibility; preserves struct layouts and constants expected by Linux userspace/kernel.
- **Risks:** ABI strictness (reserved fields must be zeroed), flexible-array sizing mistakes, deprecated API misuse, legacy 32-bit mask limitation (bits >31 require `GLINKSETTINGS` path).
- **Study notes:** Map each ioctl to its exact struct payload; prioritize modern APIs and validate handshake semantics (`link_mode_masks_nwords`).

## FILE: `sources/virtualization-containers/qemu/include/standard-headers/linux/fuse.h`
- **Purpose:** FUSE/CUSE kernel protocol definition (versioned, here `7.45`) including opcodes, flags, request/response structs, and notifications.
- **Important symbols/config:** `FUSE_KERNEL_VERSION/MINOR_VERSION`, `enum fuse_opcode`, `enum fuse_notify_code`, `fuse_in_header`/`fuse_out_header`, `fuse_init_in/out`, many feature flags (`FUSE_*`), io-uring extensions (`FUSE_OVER_IO_URING`, `fuse_uring_*`).
- **Dependencies:** `<stdint.h>` plus external macros/types expected from includers (`_IO*`, `offsetof`, `PAGE_SIZE`).
- **Integration role:** ABI contract between kernel FUSE device and userspace daemon; QEMU mirrors it for compatibility with host/guest FUSE-facing components.
- **Risks:** Version-negotiation bugs, wrong handling of split flag fields (`flags` + `flags2`), variable-length payload parsing/alignment errors, resend semantics (`FUSE_UNIQUE_RESEND`) mishandling.
- **Study notes:** Follow init negotiation first, then opcode-specific structs; pay attention to compatibility-size macros and 64-bit alignment guarantees.

## FILE: `sources/virtualization-containers/qemu/include/standard-headers/linux/if_ether.h`
- **Purpose:** Minimal Ethernet ABI constant stub.
- **Important symbols/config:** `ETH_ALEN` = `6`.
- **Dependencies:** None.
- **Integration role:** Supports headers that need Ethernet address length without pulling full kernel `if_ether.h`.
- **Risks:** Very low; only risk is drift if local stub diverges from expected upstream constant.
- **Study notes:** Treat as shim/header-minimization artifact.

## FILE: `sources/virtualization-containers/qemu/include/standard-headers/linux/input-event-codes.h`
- **Purpose:** Canonical numeric namespace for Linux input subsystem events/codes; designed to be includable from C and devicetree.
- **Important symbols/config:** `INPUT_PROP_*`, `EV_*`, `SYN_*`, massive `KEY_*`/`BTN_*` ranges, `REL_*`, `ABS_*`, `SW_*`, `MSC_*`, `LED_*`, `REP_*`, `SND_*`, and corresponding `*_MAX`/`*_CNT`.
- **Dependencies:** Intentionally define-only file (no structs/includes).
- **Integration role:** Shared event-code contract across kernel, userspace, and emulators (including QEMU input devices).
- **Risks:** Renumbering/alias changes break ABI; file must remain comments+defines only (per header warning) for DTS compatibility.
- **Study notes:** Use families (`EV_*` + code spaces) rather than individual constants when reasoning about behavior.

## FILE: `sources/virtualization-containers/qemu/include/standard-headers/linux/input.h`
- **Purpose:** Userspace evdev ABI: event struct, ioctl definitions, bus IDs, multitouch metadata, and force-feedback effect structures.
- **Important symbols/config:** `struct input_event` (time layout depends on `HOST_LONG_BITS`/`__USE_TIME_BITS64`), `EVIOC*` ioctl macros, `struct input_absinfo`, `struct input_keymap_entry`, `struct input_mask`, `struct ff_effect` and FF type enums.
- **Dependencies:** `<sys/time.h>`, `<sys/types.h>`, `standard-headers/linux/types.h`, `standard-headers/linux/input-event-codes.h`.
- **Integration role:** Primary interface for `/dev/input/event*`; QEMU input emulation/userspace tooling depend on exact struct/ioctl ABI.
- **Risks:** Time field ABI mismatch on 32-bit vs time64, ioctl buffer sizing mistakes, userspace pointer handling in FF periodic custom data.
- **Study notes:** Validate ioctl argument layout per macro; keep close track of event code namespaces from `input-event-codes.h`.

## FILE: `sources/virtualization-containers/qemu/include/standard-headers/linux/kernel.h`
- **Purpose:** Tiny umbrella header for selected Linux UAPI pieces.
- **Important symbols/config:** No direct symbols; re-exports via includes.
- **Dependencies:** `standard-headers/linux/sysinfo.h`, `standard-headers/linux/const.h`.
- **Integration role:** Compatibility include point for code expecting `<linux/kernel.h>`-style access to these UAPI fragments.
- **Risks:** Minimal; mostly include-order/availability concerns.
- **Study notes:** Check transitive include expectations in consumers rather than this file itself.

## FILE: `sources/virtualization-containers/qemu/include/standard-headers/linux/kvm_para.h`
- **Purpose:** KVM paravirtual hypercall interface constants and standardized return-code mappings.
- **Important symbols/config:** `KVM_HC_*` hypercall numbers (`FEATURES`, `KICK_CPU`, `CLOCK_PAIRING`, `SEND_IPI`, etc.), return code aliases (`KVM_ENOSYS`, `KVM_EFAULT`, `KVM_EINVAL`, ...).
- **Dependencies:** Implicit dependency on errno constants (`EFAULT`, `EINVAL`, etc.) provided by includer context.
- **Integration role:** Shared contract for guest-side paravirt calls into KVM host across architectures.
- **Risks:** Architecture-specific call ABI is out-of-scope here; missing errno includes can surprise standalone consumers.
- **Study notes:** Treat numeric hypercall IDs as stable ABI; actual invocation wrappers are arch headers/code, not this file.

## FILE: `sources/virtualization-containers/qemu/include/standard-headers/linux/nitro_enclaves.h`
- **Purpose:** Userspace ioctl ABI for AWS Nitro Enclaves kernel driver lifecycle (create VM slot, add vCPU, add memory, start enclave).
- **Important symbols/config:** `NE_CREATE_VM`, `NE_ADD_VCPU`, `NE_GET_IMAGE_LOAD_INFO`, `NE_SET_USER_MEMORY_REGION`, `NE_START_ENCLAVE`; extensive `NE_ERR_*` domain-specific error codes; structs `ne_image_load_info`, `ne_user_memory_region`, `ne_enclave_start_info`; mode/flag bounds.
- **Dependencies:** `standard-headers/linux/types.h` and ioctl macros from system headers.
- **Integration role:** Defines strict host userspace-driver control plane for enclave resource setup and boot.
- **Risks:** Strong state-machine constraints (`init`-only operations), NUMA/hugepage requirements, CPU-pool correctness, strict flag validation, and many driver-specific errno paths.
- **Study notes:** Model workflow as ordered phases (create -> configure CPU/memory/image -> start), and map each phase to expected errors for robust tooling.

