# Research: sources/virtualization-containers/qemu/configs/targets/microblazeel-linux-user.mak

Source group: `group-036139-5049444edf07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/configs/targets/aarch64-bsd-user.mak`
- **Purpose:** BSD user-mode target profile for AArch64.
- **Important config:** `TARGET_ARCH=aarch64`, `TARGET_BASE_ARCH=arm`, AArch64 GDB XML feature set, `TARGET_LONG_BITS=64`.
- **Dependencies / integration:** Consumed by QEMU target build logic for `qemu-*-bsd-user`; XML files drive register exposure/debug interfaces.
- **Risks / study notes:** Keep XML list aligned with actual CPU feature support (PAUTH/MTE/SME2 drift risk).

## `sources/virtualization-containers/qemu/configs/targets/aarch64-linux-user.mak`
- **Purpose:** Linux user-mode AArch64 target definition.
- **Important config:** Adds `TARGET_HAS_BFLT`, semihosting flags, syscall ABI set `common,64,renameat,rlimit,memfd_secret`, `TARGET_SYSTBL=syscall_64.tbl`.
- **Dependencies / integration:** Syscall table generator/dispatcher and semihosting codepaths depend on these toggles.
- **Risks / study notes:** Syscall ABI tokens must match table content; semihosting enabled in user mode may surprise packagers.

## `sources/virtualization-containers/qemu/configs/targets/aarch64-softmmu.c`
- **Purpose:** Registers runtime `TargetInfo` for `qemu-system-aarch64`.
- **Important symbols:** `target_info_aarch64_system`, `SYS_EMU_TARGET_AARCH64`, `TYPE_ARM_CPU`, `TYPE_TARGET_AARCH64_MACHINE`, `ENDIAN_MODE_LITTLE`, `page_bits_vary=true`.
- **Dependencies / integration:** Depends on ARM machine/CPU QOM headers; `target_info_init(...)` hooks this into system-emulation binary metadata.
- **Risks / study notes:** Hardcoded little-endian and legacy page-bits init must stay consistent with ARM target runtime assumptions.

## `sources/virtualization-containers/qemu/configs/targets/aarch64-softmmu.mak`
- **Purpose:** System-mode AArch64 build profile.
- **Important config:** KVM guest debug enabled, broad ARM/AArch64 XML set, `TARGET_NEED_FDT=y`, `TARGET_NOT_USING_LEGACY_LDST_PHYS_API=y`.
- **Dependencies / integration:** Pulls in libfdt-dependent boot/board paths and modern phys-load/store API usage.
- **Risks / study notes:** XML superset implies debugger feature expectations; FDT requirement couples all boards to DT flow.

## `sources/virtualization-containers/qemu/configs/targets/aarch64_be-linux-user.mak`
- **Purpose:** Big-endian AArch64 Linux user target.
- **Important config:** Same as AArch64 Linux user plus `TARGET_BIG_ENDIAN=y`.
- **Dependencies / integration:** Reuses `syscall_64.tbl`; endianness affects ABI marshalling and guest memory interpretation.
- **Risks / study notes:** Endian regressions are easy when codepaths are little-endian-biased; needs dedicated test coverage.

## `sources/virtualization-containers/qemu/configs/targets/alpha-linux-user.mak`
- **Purpose:** Alpha Linux user target.
- **Important config:** `TARGET_SYSTBL_ABI=common`, `TARGET_SYSTBL=syscall.tbl`, `TARGET_XML_FILES=alpha-core.xml`, both legacy-API opt-out flags.
- **Dependencies / integration:** Uses generic syscall table and Alpha register XML.
- **Risks / study notes:** Legacy API opt-out implies stricter modern interfaces; check endian/native API users.

## `sources/virtualization-containers/qemu/configs/targets/alpha-softmmu.mak`
- **Purpose:** Alpha system emulation profile.
- **Important config:** 64-bit long, `alpha-core.xml`, opt-out of legacy native-endian and legacy ldst-phys APIs.
- **Dependencies / integration:** System binary build picks modern memory/native-endian interfaces.
- **Risks / study notes:** Any leftover legacy callsites break this target first.

## `sources/virtualization-containers/qemu/configs/targets/arm-bsd-user.mak`
- **Purpose:** ARM BSD user-mode target.
- **Important config:** ARM XML feature set, `TARGET_LONG_BITS=32`.
- **Dependencies / integration:** Used by BSD user emulation and debugger register schema.
- **Risks / study notes:** XML set includes M-profile/MVE; validate feature exposure against actual ARM CPU model handling.

## `sources/virtualization-containers/qemu/configs/targets/arm-linux-user.mak`
- **Purpose:** ARM Linux user-mode target.
- **Important config:** `TARGET_SYSTBL_ABI=common,oabi`, `TARGET_SYSTBL=syscall.tbl`, BFLT + semihosting enabled, 32-bit long.
- **Dependencies / integration:** Supports both common and OABI syscall handling paths.
- **Risks / study notes:** Mixed ABI support increases syscall decode complexity; OABI behavior needs regression tests.

## `sources/virtualization-containers/qemu/configs/targets/arm-softmmu.c`
- **Purpose:** Registers `TargetInfo` for `qemu-system-arm`.
- **Important symbols:** `target_info_arm_system`, `SYS_EMU_TARGET_ARM`, `TYPE_ARM_CPU`, `TYPE_TARGET_ARM_MACHINE`, little-endian, variable page bits.
- **Dependencies / integration:** Initializes ARM system target metadata via `target_info_init`.
- **Risks / study notes:** Shared ARM CPU type across arm/aarch64 demands careful machine-type separation.

## `sources/virtualization-containers/qemu/configs/targets/arm-softmmu.mak`
- **Purpose:** ARM system-mode target profile.
- **Important config:** ARM XML list, `TARGET_NEED_FDT=y`, 32-bit long, no legacy ldst-phys API.
- **Dependencies / integration:** Boot path requires FDT support.
- **Risks / study notes:** Board/boot code assumptions on DT must remain consistent.

## `sources/virtualization-containers/qemu/configs/targets/armeb-linux-user.mak`
- **Purpose:** Big-endian ARM Linux user target.
- **Important config:** ARM Linux user settings + `TARGET_BIG_ENDIAN=y`.
- **Dependencies / integration:** Syscall and semihosting code must handle BE guest ABI.
- **Risks / study notes:** Endianness bugs likely in rarely tested paths.

## `sources/virtualization-containers/qemu/configs/targets/avr-softmmu.mak`
- **Purpose:** AVR system-mode target profile.
- **Important config:** `TARGET_XML_FILES=avr-cpu.xml`, 32-bit long, non-legacy ldst-phys API.
- **Dependencies / integration:** Debug register XML and system emulation build toggles.
- **Risks / study notes:** 32-bit `long` here is a QEMU target-width choice; verify assumptions in AVR helpers.

## `sources/virtualization-containers/qemu/configs/targets/hexagon-linux-user.mak`
- **Purpose:** Hexagon Linux user-mode target.
- **Important config:** Core/HVX XMLs, complex ABI token list (`common,32,hexagon,time32,stat64,rlimit,renameat`), non-legacy native-endian API.
- **Dependencies / integration:** Syscall emulation depends on ABI tags and `syscall.tbl`.
- **Risks / study notes:** Multi-token ABI stacks are maintenance hotspots when Linux syscall semantics evolve.

## `sources/virtualization-containers/qemu/configs/targets/hppa-linux-user.mak`
- **Purpose:** HPPA Linux user-mode target.
- **Important config:** `TARGET_ABI32=y`, big-endian, syscall ABI `common,32`, but `TARGET_LONG_BITS=64` (documented compromise).
- **Dependencies / integration:** Mixes 32-bit ABI behavior with 64-bit target-long model.
- **Risks / study notes:** Width mismatch is explicit technical debt; watch pointer/long assumptions in user emulation.

## `sources/virtualization-containers/qemu/configs/targets/hppa-softmmu.mak`
- **Purpose:** HPPA system-mode profile.
- **Important config:** Big-endian, 64-bit long, non-legacy native-endian API.
- **Dependencies / integration:** Enables modern endian API paths for HPPA system emu.
- **Risks / study notes:** Endian API migration issues will surface here.

## `sources/virtualization-containers/qemu/configs/targets/i386-bsd-user.mak`
- **Purpose:** i386 BSD user-mode profile.
- **Important config:** `i386-32bit.xml`, `TARGET_LONG_BITS=32`.
- **Dependencies / integration:** Debug/register schema for 32-bit x86 BSD user emulation.
- **Risks / study notes:** Minimal profile; drift mainly around XML vs CPU feature reporting.

## `sources/virtualization-containers/qemu/configs/targets/i386-linux-user.mak`
- **Purpose:** i386 Linux user-mode profile.
- **Important config:** `TARGET_SYSTBL_ABI=i386`, `syscall_32.tbl`, Linux-specific XML extension.
- **Dependencies / integration:** Syscall translation tied to 32-bit x86 Linux table.
- **Risks / study notes:** ABI specificity reduces ambiguity but requires sync with kernel syscall table updates.

## `sources/virtualization-containers/qemu/configs/targets/i386-softmmu.mak`
- **Purpose:** i386 system emulation profile.
- **Important config:** KVM guest debug + reset parked vCPU, 32-bit XML, non-legacy ldst-phys API.
- **Dependencies / integration:** KVM accel paths conditionally compile around these flags.
- **Risks / study notes:** KVM feature flags must match host/arch code capabilities.

## `sources/virtualization-containers/qemu/configs/targets/loongarch64-linux-user.mak`
- **Purpose:** LoongArch64 Linux user-mode default profile.
- **Important config:** `TARGET_BASE_ARCH=loongarch`, vector/FPU XMLs, syscall ABI `common,64`, non-legacy native-endian API.
- **Dependencies / integration:** User syscall and debugger exposure for LoongArch64.
- **Risks / study notes:** Newer architecture; feature XML evolution can outpace emulation completeness.

## `sources/virtualization-containers/qemu/configs/targets/loongarch64-softmmu.mak`
- **Purpose:** LoongArch64 system-mode profile.
- **Important config:** KVM guest debug, includes both base32/base64 XMLs, `TARGET_NEED_FDT=y`, non-legacy native-endian + ldst-phys APIs.
- **Dependencies / integration:** All boards require libfdt per comment.
- **Risks / study notes:** Mixed 32/64 XML exposure should be validated for debugger/tool compatibility.

## `sources/virtualization-containers/qemu/configs/targets/m68k-linux-user.mak`
- **Purpose:** M68K Linux user-mode profile.
- **Important config:** Big-endian, syscall ABI `common`, BFLT enabled, combined ColdFire/M68K XMLs.
- **Dependencies / integration:** Supports multiple CPU-family register schemas under one target.
- **Risks / study notes:** Shared target across cf/m68k can blur feature boundaries.

## `sources/virtualization-containers/qemu/configs/targets/m68k-softmmu.mak`
- **Purpose:** M68K system-mode profile.
- **Important config:** Big-endian, same mixed XML set, 32-bit long.
- **Dependencies / integration:** System emu and debugger interfaces for both cf and classic m68k cores.
- **Risks / study notes:** Ensure board/cpu selection constrains exposed register sets correctly.

## `sources/virtualization-containers/qemu/configs/targets/meson.build`
- **Purpose:** Meson wiring for target-info C sources.
- **Important symbols:** Iterates `['arm-softmmu','aarch64-softmmu']`, adds `target + '.c'` into `config_target_info`.
- **Dependencies / integration:** Only these two targets currently use explicit `.c` `TargetInfo` registration files.
- **Risks / study notes:** Adding new target-info C files requires updating this list; otherwise metadata won’t be linked.

## `sources/virtualization-containers/qemu/configs/targets/microblaze-linux-user.mak`
- **Purpose:** MicroBlaze big-endian Linux user profile.
- **Important config:** `TARGET_BIG_ENDIAN=y`, BFLT enabled, syscall ABI `common`, MicroBlaze XMLs.
- **Dependencies / integration:** Uses generic syscall table + stack-protect XML extension.
- **Risks / study notes:** BE/LE split maintained via separate file; keep parity with `microblazeel`.

## `sources/virtualization-containers/qemu/configs/targets/microblaze-softmmu.mak`
- **Purpose:** MicroBlaze system-mode profile.
- **Important config:** Big-endian, `TARGET_NEED_FDT=y`, non-legacy ldst-phys API.
- **Dependencies / integration:** Boot path requires FDT.
- **Risks / study notes:** Confirm board DT assumptions and BE handling in memory helpers.

## `sources/virtualization-containers/qemu/configs/targets/microblazeel-linux-user.mak`
- **Purpose:** MicroBlaze little-endian Linux user profile.
- **Important config:** Mirrors MicroBlaze Linux user but without `TARGET_BIG_ENDIAN`.
- **Dependencies / integration:** Same syscall table and XMLs as BE variant.
- **Risks / study notes:** Keep BE/LE files aligned except endian-specific toggles.

## `sources/virtualization-containers/qemu/configs/targets/mips-linux-user.mak`
- **Purpose:** MIPS32 big-endian Linux user profile.
- **Important config:** `TARGET_ABI_MIPSO32=y`, syscall ABI `o32`, table `syscall_o32.tbl`, `TARGET_BIG_ENDIAN=y`.
- **Dependencies / integration:** ABI-specific syscall dispatcher for O32.
- **Risks / study notes:** Multiple MIPS ABI variants increase cross-file consistency burden.

## `sources/virtualization-containers/qemu/configs/targets/mips-softmmu.mak`
- **Purpose:** MIPS32 system-mode profile.
- **Important config:** Big-endian, 32-bit long, non-legacy ldst-phys API.
- **Dependencies / integration:** System emu build toggles for classic MIPS.
- **Risks / study notes:** Check memory/ldst helper compliance with legacy API removal.

## `sources/virtualization-containers/qemu/configs/targets/mips64-linux-user.mak`
- **Purpose:** MIPS64 big-endian Linux user profile (N64 ABI).
- **Important config:** `TARGET_ABI_MIPSN64=y`, `TARGET_BASE_ARCH=mips`, syscall `n64`.
- **Dependencies / integration:** MIPS64 user emu with base-arch sharing.
- **Risks / study notes:** Base-arch sharing can hide ABI-specific regressions.

## `sources/virtualization-containers/qemu/configs/targets/mips64-softmmu.mak`
- **Purpose:** MIPS64 big-endian system profile.
- **Important config:** Base arch mips, 64-bit long, non-legacy ldst-phys API.
- **Dependencies / integration:** System emu variant for BE MIPS64.
- **Risks / study notes:** Ensure BE defaults remain explicit across codegen paths.

## `sources/virtualization-containers/qemu/configs/targets/mips64el-linux-user.mak`
- **Purpose:** MIPS64 little-endian Linux user profile (N64 ABI).
- **Important config:** Same as mips64-linux-user without BE flag.
- **Dependencies / integration:** Uses same `syscall_n64.tbl`.
- **Risks / study notes:** BE/LE divergence should remain limited to endianness.

## `sources/virtualization-containers/qemu/configs/targets/mips64el-softmmu.mak`
- **Purpose:** MIPS64 little-endian system profile.
- **Important config:** Base arch mips, 64-bit long, non-legacy ldst-phys API.
- **Dependencies / integration:** LE system-emu configuration.
- **Risks / study notes:** Watch for implicit endianness assumptions in shared MIPS code.

## `sources/virtualization-containers/qemu/configs/targets/mipsel-linux-user.mak`
- **Purpose:** MIPS32 little-endian Linux user profile.
- **Important config:** O32 ABI with `syscall_o32.tbl`, 32-bit long.
- **Dependencies / integration:** LE counterpart of `mips-linux-user`.
- **Risks / study notes:** ABI/versioned syscall maintenance must match BE counterpart.

## `sources/virtualization-containers/qemu/configs/targets/mipsel-softmmu.mak`
- **Purpose:** MIPS32 little-endian system profile.
- **Important config:** 32-bit long, non-legacy ldst-phys API.
- **Dependencies / integration:** System-emu LE build variant.
- **Risks / study notes:** Minimal settings increase reliance on shared defaults; validate defaults stay stable.

## `sources/virtualization-containers/qemu/configs/targets/mipsn32-linux-user.mak`
- **Purpose:** MIPS64 target running N32 ABI (big-endian).
- **Important config:** `TARGET_ABI_MIPSN32=y`, `TARGET_ABI32=y`, syscall `n32`, `TARGET_LONG_BITS=64`.
- **Dependencies / integration:** Hybrid ABI model on 64-bit arch.
- **Risks / study notes:** 32-bit ABI with 64-bit long model is subtle; pointer/struct layout correctness is critical.

## `sources/virtualization-containers/qemu/configs/targets/mipsn32el-linux-user.mak`
- **Purpose:** MIPS64 little-endian N32 Linux user profile.
- **Important config:** Same N32 hybrid as above, LE variant.
- **Dependencies / integration:** Uses same `syscall_n32.tbl`.
- **Risks / study notes:** Same ABI-width complexity; keep BE/LE parity.

## `sources/virtualization-containers/qemu/configs/targets/or1k-linux-user.mak`
- **Purpose:** OpenRISC Linux user profile.
- **Important config:** Big-endian, multi-token ABI list (`common,32,or1k,time32,stat64,rlimit,renameat`), `or1k-core.xml`, non-legacy native-endian API.
- **Dependencies / integration:** Syscall behavior assembled from ABI token set.
- **Risks / study notes:** Tokenized ABI composition can hide ordering/duplication errors.

## `sources/virtualization-containers/qemu/configs/targets/or1k-softmmu.mak`
- **Purpose:** OpenRISC system profile.
- **Important config:** Big-endian, FDT required for all boards, non-legacy ldst/native-endian APIs.
- **Dependencies / integration:** Board boot flow strongly DT-dependent.
- **Risks / study notes:** DT requirement makes board bring-up fail fast if FDT plumbing regresses.

## `sources/virtualization-containers/qemu/configs/targets/ppc-linux-user.mak`
- **Purpose:** PowerPC32 Linux user profile.
- **Important config:** Big-endian, ABI tokens `common,nospu,32`, power XML set.
- **Dependencies / integration:** Syscall/emulation behavior toggled by `nospu` and width tokens.
- **Risks / study notes:** Optional-SPU handling (`nospu`) needs clear coverage in syscall and signal paths.

## `sources/virtualization-containers/qemu/configs/targets/ppc-softmmu.mak`
- **Purpose:** PowerPC32 system profile.
- **Important config:** Big-endian, KVM guest debug, power XML set, 32-bit long.
- **Dependencies / integration:** KVM-specific build codepaths enabled.
- **Risks / study notes:** KVM debug feature parity across PPC boards can vary.

## `sources/virtualization-containers/qemu/configs/targets/ppc64-linux-user.mak`
- **Purpose:** PowerPC64 big-endian Linux user profile.
- **Important config:** `TARGET_BASE_ARCH=ppc`, `TARGET_ABI_DIR=ppc`, ABI tokens `common,nospu,64`, VSX XML added.
- **Dependencies / integration:** Shares ABI directory with PPC; includes 64-bit power register model.
- **Risks / study notes:** ABI-dir sharing can mask ppc vs ppc64 syscall/schema differences.

## `sources/virtualization-containers/qemu/configs/targets/ppc64-softmmu.mak`
- **Purpose:** PowerPC64 BE system profile.
- **Important config:** KVM guest debug, VSX XML, `TARGET_NEED_FDT=y`.
- **Dependencies / integration:** All boards tied to libfdt per comment.
- **Risks / study notes:** DT dependency and KVM capability matrix are key integration checks.

## `sources/virtualization-containers/qemu/configs/targets/ppc64le-linux-user.mak`
- **Purpose:** PowerPC64 little-endian Linux user profile.
- **Important config:** Same ABI/syscall settings as ppc64 user target but no BE flag.
- **Dependencies / integration:** LE variant shares `TARGET_ABI_DIR=ppc`.
- **Risks / study notes:** Ensure endian-sensitive syscall argument translation stays correct.

## `sources/virtualization-containers/qemu/configs/targets/riscv32-linux-user.mak`
- **Purpose:** RISC-V 32-bit Linux user profile.
- **Important config:** RISC-V XMLs, semihosting enabled, two `TARGET_SYSTBL_ABI` assignments (first `32`, then `common,32,riscv,memfd_secret`), non-legacy native-endian API.
- **Dependencies / integration:** Last assignment likely effective in make semantics; syscall table `syscall.tbl`.
- **Risks / study notes:** Duplicate variable assignment is a maintainability hazard and may confuse readers/tools.

## `sources/virtualization-containers/qemu/configs/targets/riscv32-softmmu.mak`
- **Purpose:** RISC-V 32-bit system profile.
- **Important config:** FDT required, non-legacy ldst/native-endian APIs.
- **Dependencies / integration:** Board boot path expects DT.
- **Risks / study notes:** Keep XML list coherent with debug feature exposure.

## `sources/virtualization-containers/qemu/configs/targets/riscv64-bsd-user.mak`
- **Purpose:** RISC-V 64-bit BSD user profile.
- **Important config:** Base arch `riscv`, ABI dir `riscv`, 64-bit XML set, non-legacy native-endian API.
- **Dependencies / integration:** BSD user emulation with RISC-V register schemas.
- **Risks / study notes:** BSD variant omits syscall-table settings shown in Linux counterparts; platform-specific behavior likely elsewhere.

## `sources/virtualization-containers/qemu/configs/targets/riscv64-linux-user.mak`
- **Purpose:** RISC-V 64-bit Linux user profile.
- **Important config:** Semihosting enabled, duplicate `TARGET_SYSTBL_ABI` assignment (`64` then `common,64,riscv,rlimit,memfd_secret`), non-legacy native-endian API.
- **Dependencies / integration:** Syscall handling from `syscall.tbl` plus ABI tokens.
- **Risks / study notes:** Same duplicate-assignment clarity risk as riscv32.

## `sources/virtualization-containers/qemu/configs/targets/riscv64-softmmu.mak`
- **Purpose:** RISC-V 64-bit system profile.
- **Important config:** KVM guest debug, includes both 64-bit and 32-bit CPU/virtual XMLs, FDT required, modern API flags.
- **Dependencies / integration:** Supports mixed-width debug visibility and DT-based boot.
- **Risks / study notes:** Mixed XML set can confuse tooling if CPU-mode selection is unclear.

## `sources/virtualization-containers/qemu/configs/targets/rx-softmmu.mak`
- **Purpose:** Renesas RX system profile.
- **Important config:** `rx-core.xml`, FDT required for all boards, non-legacy APIs.
- **Dependencies / integration:** libfdt and modern memory/endian APIs.
- **Risks / study notes:** “all boards require libfdt” should be revalidated if non-DT boards are introduced.

## `sources/virtualization-containers/qemu/configs/targets/s390x-linux-user.mak`
- **Purpose:** s390x Linux user profile.
- **Important config:** Big-endian, ABI `common,64`, rich s390 XML set including virt/kvm and gs registers, non-legacy native-endian API.
- **Dependencies / integration:** Syscall and debugger interfaces for s390x Linux user emulation.
- **Risks / study notes:** Large XML surface raises compatibility burden with debug clients.

## `sources/virtualization-containers/qemu/configs/targets/s390x-softmmu.mak`
- **Purpose:** s390x system profile.
- **Important config:** Big-endian, KVM guest debug, same rich XML set, non-legacy native-endian + ldst-phys APIs.
- **Dependencies / integration:** KVM-accelerated s390x system emulation path.
- **Risks / study notes:** KVM-specific XML/features must match runtime CPU feature gating.

## `sources/virtualization-containers/qemu/configs/targets/sh4-linux-user.mak`
- **Purpose:** SH4 Linux user profile.
- **Important config:** Syscall ABI `common`, `TARGET_HAS_BFLT=y`, 32-bit long.
- **Dependencies / integration:** Generic syscall table + BFLT loader support.
- **Risks / study notes:** Limited explicit config means defaults matter; BFLT behavior should be tested.

## `sources/virtualization-containers/qemu/configs/targets/sh4-softmmu.mak`
- **Purpose:** SH4 system profile.
- **Important config:** 32-bit long, non-legacy ldst-phys API.
- **Dependencies / integration:** System emulation with modern memory access API.
- **Risks / study notes:** No explicit XML list here; debugger schema may come from defaults elsewhere.

## `sources/virtualization-containers/qemu/configs/targets/sh4eb-linux-user.mak`
- **Purpose:** Big-endian SH4 Linux user profile.
- **Important config:** Adds `TARGET_BIG_ENDIAN=y` to SH4 Linux-user settings.
- **Dependencies / integration:** Same syscall table, BE guest behavior.
- **Risks / study notes:** Endian split needs parity testing with `sh4-linux-user`.

## `sources/virtualization-containers/qemu/configs/targets/sh4eb-softmmu.mak`
- **Purpose:** Big-endian SH4 system profile.
- **Important config:** `TARGET_BIG_ENDIAN=y`, non-legacy ldst-phys API.
- **Dependencies / integration:** BE system-emu variant.
- **Risks / study notes:** Validate BE memory helpers and device register accesses.

## `sources/virtualization-containers/qemu/configs/targets/sparc-linux-user.mak`
- **Purpose:** SPARC32 Linux user profile.
- **Important config:** Big-endian, ABI `common,32`, sparc32 XMLs, non-legacy native-endian API.
- **Dependencies / integration:** Syscall + debug schema for 32-bit SPARC.
- **Risks / study notes:** SPARC cp0/fpu XML compatibility with tooling should be tracked.

## `sources/virtualization-containers/qemu/configs/targets/sparc-softmmu.mak`
- **Purpose:** SPARC32 system profile.
- **Important config:** Big-endian, sparc32 XMLs, non-legacy ldst/native-endian APIs.
- **Dependencies / integration:** System emu with modern memory/endian interfaces.
- **Risks / study notes:** API transition flags indicate legacy path removal risk areas.

## `sources/virtualization-containers/qemu/configs/targets/sparc32plus-linux-user.mak`
- **Purpose:** SPARC64 arch using 32-bit ABI user profile.
- **Important config:** `TARGET_ABI32=y`, `TARGET_BASE_ARCH=sparc`, `TARGET_ABI_DIR=sparc`, BE, 64-bit long.
- **Dependencies / integration:** Hybrid ABI arrangement with sparc64 XML set.
- **Risks / study notes:** ABI32 + 64-bit long is subtle; struct/layout behavior needs careful validation.

## `sources/virtualization-containers/qemu/configs/targets/sparc64-linux-user.mak`
- **Purpose:** SPARC64 Linux user profile.
- **Important config:** Base arch/ABI dir sparc, ABI `common,64`, BE, sparc64 XMLs, non-legacy native-endian API.
- **Dependencies / integration:** 64-bit syscall table and register schema.
- **Risks / study notes:** ABI-dir sharing with sparc32plus can hide target-specific issues.

## `sources/virtualization-containers/qemu/configs/targets/sparc64-softmmu.mak`
- **Purpose:** SPARC64 system profile.
- **Important config:** BE, sparc64 XMLs, 64-bit long, non-legacy ldst/native-endian APIs.
- **Dependencies / integration:** System emu build variant for 64-bit SPARC.
- **Risks / study notes:** Ensure big-endian and non-legacy API assumptions are consistent across devices.

## `sources/virtualization-containers/qemu/configs/targets/tricore-softmmu.mak`
- **Purpose:** TriCore system profile.
- **Important config:** 32-bit long, both non-legacy API opt-out flags.
- **Dependencies / integration:** Forces modern memory/endian APIs in TriCore system emu.
- **Risks / study notes:** Sparse config means integration depends heavily on global/default target machinery.

## `sources/virtualization-containers/qemu/configs/targets/x86_64-bsd-user.mak`
- **Purpose:** x86_64 BSD user profile.
- **Important config:** `TARGET_BASE_ARCH=i386`, `i386-64bit.xml`, 64-bit long.
- **Dependencies / integration:** Reuses i386-family base architecture mapping for x86_64.
- **Risks / study notes:** Base-arch reuse is practical but can blur truly x86_64-specific behavior boundaries.

## `sources/virtualization-containers/qemu/configs/targets/x86_64-linux-user.mak`
- **Purpose:** x86_64 Linux user profile.
- **Important config:** Base arch i386, ABI `common,64`, `syscall_64.tbl`, Linux-specific 64-bit XML.
- **Dependencies / integration:** Syscall and debug integration for 64-bit Linux user emulation.
- **Risks / study notes:** Must stay synchronized with Linux syscall table updates.

## `sources/virtualization-containers/qemu/configs/targets/x86_64-softmmu.mak`
- **Purpose:** x86_64 system profile.
- **Important config:** KVM guest debug + reset parked vCPU, 64-bit/APX XMLs, non-legacy ldst-phys API.
- **Dependencies / integration:** Enables x86 KVM control paths and extended register descriptions.
- **Risks / study notes:** APX XML inclusion implies debugger/tooling expectations that may exceed runtime CPU support.

## `sources/virtualization-containers/qemu/configs/targets/xtensa-linux-user.mak`
- **Purpose:** Xtensa Linux user profile.
- **Important config:** Syscall ABI `common`, `TARGET_HAS_BFLT=y`, 32-bit long.
- **Dependencies / integration:** Generic syscall table with BFLT support.
- **Risks / study notes:** Minimal explicit feature set; verify defaults for register XML/debug behavior.

## `sources/virtualization-containers/qemu/configs/targets/xtensa-softmmu.mak`
- **Purpose:** Xtensa system profile.
- **Important config:** 32-bit long, non-legacy ldst-phys API.
- **Dependencies / integration:** System emu memory access path uses modern API.
- **Risks / study notes:** No explicit XML here; investigate where Xtensa register schema is sourced.

## `sources/virtualization-containers/qemu/configs/targets/xtensaeb-linux-user.mak`
- **Purpose:** Big-endian Xtensa Linux user profile.
- **Important config:** Xtensa Linux-user settings + `TARGET_BIG_ENDIAN=y`.
- **Dependencies / integration:** BE user emulation variant.
- **Risks / study notes:** Keep parity with little-endian xtensa target except endian flag.

## `sources/virtualization-containers/qemu/configs/targets/xtensaeb-softmmu.mak`
- **Purpose:** Big-endian Xtensa system profile.
- **Important config:** `TARGET_BIG_ENDIAN=y`, 32-bit long, non-legacy ldst-phys API.
- **Dependencies / integration:** BE system emulation configuration.
- **Risks / study notes:** Endian-sensitive device/memory behavior should be part of regression set.

