# Research: sources/base-system/pciutils/lib/i386-io-openbsd.h

Source group: `group-004315-11c4b5b29b3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/pciutils/lib/.gitignore`
- **Purpose:** Excludes generated local build artifacts in `lib/`.
- **Key items:** `config.h`, `config.mk`, `libpci.pc`.
- **Integration role:** Keeps VCS clean when `configure` and Makefile generation run.
- **Risks / study notes:** Generated files are required for build but intentionally not tracked; reproduce via top-level build flow.

### FILE: `sources/base-system/pciutils/lib/Makefile`
- **Purpose:** Builds libpci objects/static/shared libraries and pkg-config metadata.
- **Key symbols/config:** `OBJS`, `INCL`, feature-gated `PCI_HAVE_PM_*`, `PCI_USE_PHYSMEM`, `SHARED`, `LIBEXT`, `PCILIB`, `PCILIBPC`.
- **Dependencies:** Top-level variables/toolchain (`CC`, `AR`, `DLLTOOL`, `WINDRES`, flags, platform defines), `libpci.ver`, `ver2def.pl`.
- **Integration role:** Central per-OS backend composition and library/link output policy.
- **Risks / study notes:** Many conditional branches; Windows DLL path and MinGW `/ddk` include hack are fragile areas for cross-toolchain reproducibility.

### FILE: `sources/base-system/pciutils/lib/access.c`
- **Purpose:** Core user-facing device access primitives (alloc/link/free/read/write/fill/property APIs).
- **Key symbols/config:** `pci_alloc_dev`, `pci_link_dev`, `pci_read_*`, `pci_write_*`, `pci_fill_info_v315`, symbol-version aliases, property list helpers.
- **Dependencies:** `struct pci_methods` callbacks, cache fields, capability/property memory helpers.
- **Integration role:** Main abstraction layer between callers and selected backend method table.
- **Risks / study notes:** ABI compatibility handling (`domain_16`, symbol versioning) is critical; unaligned access triggers hard `error()` paths.

### FILE: `sources/base-system/pciutils/lib/aix-device.c`
- **Purpose:** AIX backend using `/dev/pci*` and ODM/lsdev discovery.
- **Key symbols/config:** `AIX_LSDEV_CMD`, `AIX_ODMGET_CMD`, `pci_buses[]`, `aix_detect/init/scan/read/write`.
- **Dependencies:** AIX commands via `popen`, `sys/mdio.h`, ioctl `MIOPCFGET/MIOPCFPUT`.
- **Integration role:** Provides `pm_aix_device` method implementation.
- **Risks / study notes:** Static `PCI_BUS_MAX=16` cap; shell command parsing dependency; only 256-byte config space and domain 0 supported.

### FILE: `sources/base-system/pciutils/lib/aos-expansion.c`
- **Purpose:** AmigaOS 4.x backend via `expansion.library` PCI interface.
- **Key symbols/config:** `PCIAccess`, `aos_open_pci_interface`, `FindDeviceTags`, per-device `backend_data` as `PCIDevice*`.
- **Dependencies:** Amiga Exec/Expansion interfaces, PCI config byte/word accessors.
- **Integration role:** `pm_aos_expansion` backend with explicit device lifecycle hooks.
- **Risks / study notes:** Manual interface/resource ownership is sensitive; scan relies on system enumeration due platform bus bug note (X1000).

### FILE: `sources/base-system/pciutils/lib/caps.c`
- **Purpose:** Capability discovery/storage for standard and extended PCI capabilities.
- **Key symbols/config:** `pci_scan_trad_caps`, `pci_scan_ext_caps`, `pci_find_cap_nr`, `PCI_FILL_CAPS/EXT_CAPS`.
- **Dependencies:** Low-level reads and `want_fill()` state tracking.
- **Integration role:** Called by generic fill logic to populate `pci_dev` capability linked list.
- **Risks / study notes:** Loop-protection arrays prevent malformed pointer loops; extended scan gated on PCIe capability presence.

### FILE: `sources/base-system/pciutils/lib/configure`
- **Purpose:** Platform detection and generation of `config.h`/`config.mk`.
- **Key symbols/config:** `HOST/cpu/sys` normalization, per-OS `PCI_HAVE_PM_*` defines, `ZLIB/DNS/LIBKMOD/HWDB/SHARED` toggles.
- **Dependencies:** shell tools (`uname`, `pkg-config`, platform commands), environment variables.
- **Integration role:** Decides compiled backends, paths, libs, shared/static behavior.
- **Risks / study notes:** Heuristic probing and legacy OS branches are broad; typo-prone generated settings directly affect backend inclusion.

### FILE: `sources/base-system/pciutils/lib/darwin.c`
- **Purpose:** Darwin backend using `AppleACPIPlatformExpert` ACPI address-space methods.
- **Key symbols/config:** `AddressSpaceParam`, `darwin_detect`, `IOConnectCallStructMethod` read/write methods.
- **Dependencies:** IOKit/CoreFoundation/Mach APIs.
- **Integration role:** `pm_darwin` backend with generic scan/fill and custom config-space access.
- **Risks / study notes:** Requires privileged/debug boot conditions; only 1/2/4-byte direct ops (block ops delegated).

### FILE: `sources/base-system/pciutils/lib/dump.c`
- **Purpose:** Backend for reading offline PCI dump text files.
- **Key symbols/config:** parameter `dump.name`, `dump_parse`, `dump_data` buffer growth 256→4096.
- **Dependencies:** parser expects specific line formats; uses generic fill methods.
- **Integration role:** `pm_dump` for reproducible, hardware-free analysis/testing.
- **Risks / study notes:** Strict parsing; malformed lines abort init; write path intentionally unsupported.

### FILE: `sources/base-system/pciutils/lib/ecam.c`
- **Purpose:** PCIe ECAM backend via physical memory + ACPI MCFG (or explicit address map).
- **Key symbols/config:** ACPI structs (`RSDP/RSDT/XSDT/MCFG`), `ecam.addrs`, `ecam.acpimcfg`, mapping cache, checksum/path parsing.
- **Dependencies:** `physmem` layer, OS-specific RSDP discovery (EFI, BSD sysctl/kenv, x86 BIOS, Windows firmware API).
- **Integration role:** `pm_ecam` backend enabling domain-aware 4KB config-space access.
- **Risks / study notes:** Complex discovery/mapping flow; privilege and memory-map failures are common; validate `ecam.addrs` grammar carefully.

### FILE: `sources/base-system/pciutils/lib/emulated.c`
- **Purpose:** Emulates config-space register values from `pci_dev` populated metadata.
- **Key symbols/config:** BAR/bridge conversion helpers, `pci_emulated_read`.
- **Dependencies:** `pci_dev` fields (`base_addr`, `size`, class/header type, bridge windows).
- **Integration role:** Used by Windows backends where full config reads are not directly available.
- **Risks / study notes:** Emulation only covers first 64 bytes and computed fields; correctness depends on upstream field population quality.

### FILE: `sources/base-system/pciutils/lib/fbsd-device.c`
- **Purpose:** FreeBSD/DragonFly backend via `/dev/pci` ioctls.
- **Key symbols/config:** `fbsd.path` param, `PCIOCGETCONF/GETBAR/READ/WRITE`, RW→RO fallback.
- **Dependencies:** kernel PCI ioctl ABI versions, OS release macros.
- **Integration role:** `pm_fbsd_device` provides scan/fill/read/write with permission-aware behavior.
- **Risks / study notes:** RO fallback cannot do generic config reads; domain support depends on kernel version.

### FILE: `sources/base-system/pciutils/lib/filter.c`
- **Purpose:** Parse/match slot/ID filter expressions and maintain ABI-compatible wrappers.
- **Key symbols/config:** `pci_filter_parse_slot_v38`, `pci_filter_parse_id_v38`, wildcard hex-mask parsing with `x`, versioned `v30/v33/v38`.
- **Dependencies:** `pci_fill_info_v315` for lazy matching data fetch.
- **Integration role:** Shared filtering utility for tools like `lspci` and library users.
- **Risks / study notes:** Backward compatibility behavior (including old `0x` acceptance) is deliberate; keep ABI symbol versions aligned.

### FILE: `sources/base-system/pciutils/lib/generic.c`
- **Purpose:** Generic bus scan, info fill, and block read/write decomposition.
- **Key symbols/config:** `pci_generic_scan_bus/domain`, `pci_generic_fill_info`, `pci_generic_block_op`.
- **Dependencies:** backend `read/write`, header constants, capability scanner.
- **Integration role:** Default logic reused by many platform backends.
- **Risks / study notes:** Recursive bridge scanning can expose firmware quirks (duplicate bus warnings); header-type branching controls many field reads.

### FILE: `sources/base-system/pciutils/lib/header.h`
- **Purpose:** Canonical PCI register offsets, bitfields, class IDs, capability IDs/macros.
- **Key symbols/config:** Massive macro set for config headers, standard/ext capabilities, PCIe/CXL/HT, class codes, BAR flags.
- **Dependencies:** Used pervasively across library backends and parsers.
- **Integration role:** Shared protocol vocabulary ensuring cross-file constant consistency.
- **Risks / study notes:** High change surface; incorrect macro values would silently corrupt decoding/printing across the project.

### FILE: `sources/base-system/pciutils/lib/hurd.c`
- **Purpose:** GNU Hurd backend via filesystem translators and RPC (`hurd/pci.h`).
- **Key symbols/config:** tree traversal `enum_devices`, `device_port_lookup`, `pci_conf_read/write`, region/ROM RPC helpers.
- **Dependencies:** Hurd FS layout `/servers/bus/pci/...`, Mach ports/VM deallocation.
- **Integration role:** `pm_hurd` backend with per-device port caching and optional region/ROM enrichment.
- **Risks / study notes:** Permission-driven sparse visibility is expected; careful handling of out-of-line RPC buffers prevents memory misuse.

### FILE: `sources/base-system/pciutils/lib/i386-io-access.h`
- **Purpose:** Compiler abstraction for x86 in/out instructions.
- **Key symbols/config:** `intel_in{b,w,l}`, `intel_out{b,w,l}` for GCC/MSVC.
- **Dependencies:** Inline asm or MSVC intrinsics.
- **Integration role:** Low-level primitive included by OS-specific i386 I/O shims.
- **Risks / study notes:** Unsupported compiler hard-fails via `#error`; correctness is architecture/compiler sensitive.

### FILE: `sources/base-system/pciutils/lib/i386-io-beos.h`
- **Purpose:** BeOS port I/O implementation through private ISA syscalls.
- **Key symbols/config:** `read_isa_io`, `write_isa_io`, no-op lock/unlock.
- **Dependencies:** BeOS private kernel interfaces.
- **Integration role:** Selected by `i386-ports.c` on BeOS.
- **Risks / study notes:** Depends on undocumented/private syscalls; portability and long-term compatibility are weak.

### FILE: `sources/base-system/pciutils/lib/i386-io-cygwin.h`
- **Purpose:** Cygwin i386 I/O permissions and access wrappers.
- **Key symbols/config:** `intel_setup_io` with `iopl(3)`, cleanup `iopl(0)`.
- **Dependencies:** `<sys/io.h>` + shared access wrappers.
- **Integration role:** Enables conf1/conf2 backend on Cygwin.
- **Risks / study notes:** Permission elevation requirement is strict; lock/unlock are no-ops.

### FILE: `sources/base-system/pciutils/lib/i386-io-djgpp.h`
- **Purpose:** DJGPP I/O access with IRQ-aware critical sections.
- **Key symbols/config:** `disable()/enable()`, `irq_enabled`, no setup gating.
- **Dependencies:** `<dos.h>`, compiler asm memory barriers.
- **Integration role:** DOS backend support for i386 port access path.
- **Risks / study notes:** Interrupt toggling semantics are environment-specific; no permission probing.

### FILE: `sources/base-system/pciutils/lib/i386-io-haiku.h`
- **Purpose:** Haiku I/O access via `/dev/misc/poke` ioctls.
- **Key symbols/config:** `POKE_*` ioctl codes, `port_io_args`, `intel_in/out*` via driver calls.
- **Dependencies:** Haiku driver headers and poke device availability.
- **Integration role:** Haiku-specific low-level implementation for `i386-ports`.
- **Risks / study notes:** Driver API coupling is brittle; IOCTL failures return zero for reads (may mask errors).

### FILE: `sources/base-system/pciutils/lib/i386-io-hurd.h`
- **Purpose:** Hurd i386 I/O permissions with `ioperm`.
- **Key symbols/config:** `intel_setup_io` requests ports `0..65535`.
- **Dependencies:** `<sys/io.h>`, shared in/out wrappers.
- **Integration role:** Hurd path for i386 direct port backend.
- **Risks / study notes:** Requires privilege; broad permission range increases security sensitivity.

### FILE: `sources/base-system/pciutils/lib/i386-io-linux.h`
- **Purpose:** Linux permission setup for x86 port I/O with kernel-version-aware logic.
- **Key symbols/config:** `ioperm_enabled`, `iopl_enabled`, prefer limited `ioperm` ports and fallback to `iopl`.
- **Dependencies:** `<sys/io.h>`, `errno`.
- **Integration role:** Primary Linux support layer for conf1/conf2 access.
- **Risks / study notes:** Kernel behavior differences (pre-2.6.8, post-5.5) explicitly handled; cleanup must symmetrically revoke permissions.

### FILE: `sources/base-system/pciutils/lib/i386-io-openbsd.h`
- **Purpose:** OpenBSD i386/amd64 I/O privilege control.
- **Key symbols/config:** `obsd_iopl` alias (`amd64_iopl`/`i386_iopl`), state flag.
- **Dependencies:** `sysarch`/PIO headers.
- **Integration role:** OpenBSD low-level hook for i386 port backend.
- **Risks / study notes:** Global process IOPL change; minimal error detail on failure.

### FILE: `sources/base-system/pciutils/lib/i386-io-sunos.h`
- **Purpose:** Solaris I/O privilege switching via `sysi86`.
- **Key symbols/config:** `sysi86(SI86V86, V86SC_IOPL, ...)`.
- **Dependencies:** Solaris system headers/APIs.
- **Integration role:** Solaris i386 low-level implementation for `i386-ports`.
- **Risks / study notes:** Legacy interface; assumes successful privilege drop on cleanup.

### FILE: `sources/base-system/pciutils/lib/i386-io-windows.h`
- **Purpose:** Windows x86 port-I/O privilege setup, including NT `ProcessUserModeIOPL` path.
- **Key symbols/config:** `read_iopl`, `SetProcessUserModeIOPL`, dynamic `NtSetInformationProcess`, TCB privilege helper.
- **Dependencies:** Win32 APIs, `ntdll`, helper `win32_call_func_with_tcb_privilege`, compiler-specific `__readeflags`.
- **Integration role:** Enables raw conf1/conf2 on Windows/Cygwin toolchains when possible.
- **Risks / study notes:** Complex privilege/runtime branching; behavior differs across NT/non-NT and 32/64-bit systems.

### FILE: `sources/base-system/pciutils/lib/i386-ports.c`
- **Purpose:** Direct PCI config-space backend via Intel conf1/conf2 I/O ports.
- **Key symbols/config:** `conf1_detect/read/write`, `conf2_detect/read/write`, `intel_sanity_check`, global `conf12_io_enabled`.
- **Dependencies:** OS-specific `i386-io-*.h`, generic block helpers, header constants.
- **Integration role:** Exposes `pm_intel_conf1` and `pm_intel_conf2` method tables; selected when platform allows raw port access.
- **Risks / study notes:** Conf2 is obsolete/limited (16 devices); sanity check heuristic avoids false backend selection but can still be hardware-sensitive.

