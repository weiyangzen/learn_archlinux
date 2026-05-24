# Research: sources/virtualization-containers/qemu/gdbstub/gdb-xml/microblaze-stack-protect.xml

Source group: `group-036194-6e487c03a06c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `aarch64-core.xml`
- **Purpose:** Base AArch64 core register schema for GDB remote target descriptions.
- **Important symbols/config:** `x0..x30`, `sp`, `pc`, `cpsr`; rich `cpsr_flags` bitfields (`EL`, interrupt masks, `PAN`, `DIT`, `N/Z/C/V`, etc.).
- **Dependencies:** `gdb-target.dtd`; internal type link `cpsr` → `cpsr_flags`.
- **Integration role:** Fundamental feature block for AArch64 gdbstub register packing/order.
- **Risks/study notes:** Bitfield correctness is critical; newer architectural bits (BTI/SSBS/TCO) must match runtime CPU feature exposure.

### `aarch64-fpu.xml`
- **Purpose:** AArch64 SIMD/FP register description.
- **Important symbols/config:** vector/union type lattice (`vnd/vns/vnh/vnb/vnq/aarch64v`), `v0..v31`, `fpsr`, `fpcr`; `v0` starts at `regnum="34"`.
- **Dependencies:** `gdb-target.dtd`; type IDs are heavily interdependent.
- **Integration role:** Adds NEON/FP register bank on top of core feature.
- **Risks/study notes:** `regnum` alignment must stay consistent with core file ordering expectations.

### `aarch64-mte.xml`
- **Purpose:** Exposes Memory Tagging Extension control state.
- **Important symbols/config:** `tag_ctl` (64-bit, `group="system"`, `save-restore="no"`).
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Optional feature advertised only when MTE is supported.
- **Risks/study notes:** `save-restore="no"` implies debugger should not try restoring across context operations.

### `aarch64-pauth.xml`
- **Purpose:** Pointer Authentication masks for AArch64.
- **Important symbols/config:** `pauth_dmask`, `pauth_cmask`, `pauth_dmask_high`, `pauth_cmask_high`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Optional security-extension register exposure.
- **Risks/study notes:** Versioned feature name `pauth_v2` must match client expectations.

### `aarch64-sme2.xml`
- **Purpose:** SME2 `ZT0` register description.
- **Important symbols/config:** static 64-byte vector type `sme2_bv`; register `zt0` (512-bit).
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Optional SME2 supplement; comment notes static XML chosen vs dynamic generation.
- **Risks/study notes:** Must only be advertised when SME2 context is valid.

### `alpha-core.xml`
- **Purpose:** Full Alpha core+FP register description, including FPCR semantics.
- **Important symbols/config:** `dyn_rm_enum`, `fpcr_flags`, integer ABI-named regs, FP `f0..f30`, `fpcr`, `pc`, `unique`; includes empty-name reserved register slot.
- **Dependencies:** `gdb-target.dtd`; enum/flags type cross-links.
- **Integration role:** Primary Alpha architectural register map.
- **Risks/study notes:** Empty-name register is intentional compatibility padding; removing breaks index stability.

### `arm-core.xml`
- **Purpose:** ARM A/R profile core register map.
- **Important symbols/config:** `r0..r12`, `sp`, `lr`, `pc`, `cpsr` with forced `regnum="25"`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Base ARM feature for classic 32-bit targets.
- **Risks/study notes:** Non-contiguous CPSR numbering is legacy-compatible and must be preserved.

### `arm-m-profile-mve.xml`
- **Purpose:** ARM M-profile MVE predicate register description.
- **Important symbols/config:** `vpr_reg` flags (`P0`, `MASK01`, `MASK23`), register `vpr`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Optional MVE extension layer for Cortex-M class targets.
- **Risks/study notes:** Field names imply privilege constraints; debugger write behavior may need guarding.

### `arm-m-profile.xml`
- **Purpose:** ARM M-profile core register map.
- **Important symbols/config:** `r0..r12`, `sp`, `lr`, `pc`, `xpsr` at `regnum="25"`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Base feature for ARM microcontroller profile.
- **Risks/study notes:** `xpsr` numbering compatibility mirrors ARM legacy packet layout concerns.

### `arm-neon.xml`
- **Purpose:** ARM NEON/VFP vector register description.
- **Important symbols/config:** unions for `d`/`q` views; `d0..d31`, `q0..q15`, `fpscr`.
- **Dependencies:** `gdb-target.dtd`; internal vector/union type graph.
- **Integration role:** Extends ARM core with SIMD/FP state.
- **Risks/study notes:** Dual representation (`d*` and `q*`) implies aliasing expectations must match target implementation.

### `arm-vfp-sysregs.xml`
- **Purpose:** Legacy-compatible exposure of ARM VFP system registers.
- **Important symbols/config:** `fpsid`, `fpexc`; feature name `org.qemu.gdb.arm.vfp-sysregs`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Backward compatibility shim separated from main VFP XML.
- **Risks/study notes:** QEMU-specific feature namespace may not be recognized by generic tools.

### `arm-vfp.xml`
- **Purpose:** ARM VFPv2-style FP register block.
- **Important symbols/config:** `d0..d15`, `fpscr`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Basic FP extension for ARM targets with 16 double regs.
- **Risks/study notes:** Must not be mixed incorrectly with VFP3/NEON layouts.

### `arm-vfp3.xml`
- **Purpose:** ARM VFPv3-style FP register block.
- **Important symbols/config:** `d0..d31`, `fpscr`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** FP extension variant with 32 double regs.
- **Risks/study notes:** Same feature name as `arm-vfp.xml`; runtime selection must ensure only one variant advertised.

### `avr-cpu.xml`
- **Purpose:** AVR CPU register mapping with stable legacy numbering.
- **Important symbols/config:** `r0..r31`, `sreg`, `sp`, `pc`; explicit `regnum="0"` start.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Core AVR feature for register packet schema.
- **Risks/study notes:** `sp`/`pc` defined as 8-bit here; likely ABI/tooling compatibility simplification and worth cross-checking against target width handling.

### `cf-core.xml`
- **Purpose:** ColdFire core register description.
- **Important symbols/config:** `d0..d7`, `a0..a5`, `fp`, `sp`, `ps`, `pc`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Base register map for ColdFire targets.
- **Risks/study notes:** Straightforward; relies on fixed ordering for debugger decode.

### `cf-fp.xml`
- **Purpose:** ColdFire floating-point register feature.
- **Important symbols/config:** `fp0..fp7`, `fpcontrol`, `fpstatus`, `fpiaddr`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Optional FP supplement.
- **Risks/study notes:** There is a stray comma after `<reg name="fpstatus".../>`, making XML likely invalid.

### `hexagon-core.xml`
- **Purpose:** Hexagon core register schema (LLDB-oriented superset).
- **Important symbols/config:** extensive reg list with `offset`, `encoding`, `format`, `group`, `dwarf_regnum`, `generic`, `altname`.
- **Dependencies:** `gdb-target.dtd`; consumers must tolerate non-GDB-standard attributes.
- **Integration role:** Precise packed-layout definition for Hexagon thread registers.
- **Risks/study notes:** Compatibility risk with strict GDB parsers due to LLDB-focused extra fields.

### `hexagon-hvx.xml`
- **Purpose:** Hexagon HVX vector/predicate register feature.
- **Important symbols/config:** `hex_vec`, `hex_vec_pred`, `v0..v31` (1024-bit), `q0..q3` predicate vectors with explicit offsets/dwarf numbers.
- **Dependencies:** `gdb-target.dtd`; shared offset continuity with core block.
- **Integration role:** Optional high-throughput vector extension state.
- **Risks/study notes:** Offset correctness is high risk; mismatch corrupts remote register framing.

### `i386-32bit-linux.xml`
- **Purpose:** Linux-specific i386 syscall scratch register exposure.
- **Important symbols/config:** `orig_eax`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** OS supplement on top of i386 core feature.
- **Risks/study notes:** Linux-only semantic; should not be advertised for non-Linux targets.

### `i386-32bit.xml`
- **Purpose:** Broad i386 core/control/x87/SSE register description.
- **Important symbols/config:** GPRs, segments, control regs (`cr*`, `efer`), x87 stack, `xmm0..xmm7`, detailed flag types.
- **Dependencies:** `gdb-target.dtd`, many internal type IDs (`i386_eflags`, `vec128`, `i387_ext`, etc.).
- **Integration role:** Primary 32-bit x86 register schema for gdbstub.
- **Risks/study notes:** Uses `<!DOCTYPE target ...>` with `<feature>` root and legacy commented split-feature block; parser tolerance is assumed.

### `i386-64bit-apx.xml`
- **Purpose:** x86-64 APX extension registers.
- **Important symbols/config:** `r16..r31` (64-bit).
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Optional add-on for APX-capable targets.
- **Risks/study notes:** Must be gated by CPU feature detection and debugger APX awareness.

### `i386-64bit-linux.xml`
- **Purpose:** Linux-specific x86-64 syscall scratch register.
- **Important symbols/config:** `orig_rax`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** OS supplement to x86-64 core.
- **Risks/study notes:** Linux-specific; cross-OS advertisement would mislead tooling.

### `i386-64bit.xml`
- **Purpose:** Full x86-64 core/control/x87/SSE register description.
- **Important symbols/config:** `rax..r15`, `rip`, segments, `cr*`, `efer`, x87, `xmm0..xmm15`, `mxcsr`, typed flags.
- **Dependencies:** `gdb-target.dtd`; internal types/flags unions.
- **Integration role:** Main 64-bit x86 register schema.
- **Risks/study notes:** Strict index/ordering stability is required for remote protocol compatibility.

### `loongarch-base32.xml`
- **Purpose:** LoongArch LA32 base register feature.
- **Important symbols/config:** `r0..r31`, `orig_a0`, `pc`, `badv`; grouped as `general`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Base CPU register map for 32-bit LoongArch targets.
- **Risks/study notes:** Pointer-typed regs (`r1/r2/r3/r22`) encode ABI meaning; mismatches affect debugger UX.

### `loongarch-base64.xml`
- **Purpose:** LoongArch LA64 base register feature.
- **Important symbols/config:** 64-bit counterpart of base32 (`r0..r31`, `orig_a0`, `pc`, `badv`).
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Base CPU register map for 64-bit LoongArch.
- **Risks/study notes:** Must pair with matching LA64 target to avoid width mismatches.

### `loongarch-fpu.xml`
- **Purpose:** LoongArch floating-point feature.
- **Important symbols/config:** union `fputype` (`float`/`double` views), `f0..f31`, `fcc0..fcc7`, `fcsr`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Optional FP extension atop base register set.
- **Risks/study notes:** Union interpretation requires debugger-side type handling; raw bits are shared.

### `loongarch-lasx.xml`
- **Purpose:** LoongArch LASX 256-bit vector extension.
- **Important symbols/config:** type union `lasxv`; `xr0..xr31`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Optional wide-vector register bank.
- **Risks/study notes:** Large register payload impacts remote packet size/perf.

### `loongarch-lsx.xml`
- **Purpose:** LoongArch LSX 128-bit vector extension.
- **Important symbols/config:** type union `lsxv`; `vr*` register list.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Optional vector feature for LSX-capable targets.
- **Risks/study notes:** Register list appears inconsistent (`vr26` duplicated, ordering anomaly around `vr24/vr25/vr26`), likely typo risk.

### `m68k-core.xml`
- **Purpose:** m68k core register map.
- **Important symbols/config:** `d0..d7`, `a0..a5`, `fp`, `sp`, `ps`, `pc`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Base m68k feature.
- **Risks/study notes:** Similar layout to ColdFire core; variant confusion should be avoided.

### `m68k-fp.xml`
- **Purpose:** m68k floating-point feature.
- **Important symbols/config:** `fp0..fp7` (96-bit), `fpcontrol`, `fpstatus`, `fpiaddr`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Optional FP extension.
- **Risks/study notes:** Same stray comma issue as `cf-fp.xml`, likely malformed XML.

### `microblaze-core.xml`
- **Purpose:** MicroBlaze core + many special/system register descriptions.
- **Important symbols/config:** `r0..r31`, `rpc`, status/exception regs (`rmsr`, `rear`, ...), PVRs, TLB-related regs.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Complete MicroBlaze debug-visible register space.
- **Risks/study notes:** Very broad register exposure; target implementations may not support all regs uniformly.

### `microblaze-stack-protect.xml`
- **Purpose:** MicroBlaze stack protection extension.
- **Important symbols/config:** `rslr`, `rshr`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Optional add-on feature block.
- **Risks/study notes:** Should only be advertised on CPUs implementing stack-protect registers.

### `or1k-core.xml`
- **Purpose:** OpenRISC (or1k) core/group0 register description.
- **Important symbols/config:** `r0..r31`, `ppc`, `npc`, `sr` with detailed `sr_flags`.
- **Dependencies:** `gdb-target.dtd`; flags linkage (`sr`→`sr_flags`).
- **Integration role:** Main or1k architectural register feature.
- **Risks/study notes:** `CID` multi-bit field and privilege bits are sensitive for debugger state display.

### `power-altivec.xml`
- **Purpose:** PowerPC AltiVec/VMX vector registers.
- **Important symbols/config:** `vec128` union; `vr0..vr31`; `vscr`, `vrsave`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Optional vector extension added to Power core/fpu.
- **Risks/study notes:** Register overlap semantics with VSX must be handled by higher-level composition.

### `power-core.xml`
- **Purpose:** 32-bit PowerPC core register feature.
- **Important symbols/config:** `r0..r31`, `pc`, `msr`, `cr`, `lr`, `ctr`, `xer`; `pc regnum=64`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Base PPC32 register map.
- **Risks/study notes:** Fixed numbering anchors other PPC feature regnums.

### `power-fpu.xml`
- **Purpose:** PowerPC floating-point register feature.
- **Important symbols/config:** `f0..f31` (`ieee_double`), `fpscr`; starts `regnum=71`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Optional FP bank layered on PPC core.
- **Risks/study notes:** Regnum anchoring must stay aligned with core/altivec layouts.

### `power-spe.xml`
- **Purpose:** PowerPC SPE extension registers.
- **Important symbols/config:** `ev0h..ev31h`, `acc`, `spefscr`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Optional embedded-SPE feature.
- **Risks/study notes:** Starts at same regnum region as FPU (`71`) in different feature contexts; composition must avoid conflicting combinations.

### `power-vsx.xml`
- **Purpose:** Power VSX high-half registers not overlapping classic FP/VMX.
- **Important symbols/config:** `vs0h..vs31h`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Complements FPU+AltiVec to represent full VSX state.
- **Risks/study notes:** Comments indicate overlap model; misuse can duplicate or misrepresent state.

### `power64-core.xml`
- **Purpose:** 64-bit PowerPC core register feature.
- **Important symbols/config:** 64-bit `r0..r31`, `pc/msr/lr/ctr` 64-bit, `cr/xer` 32-bit.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Base PPC64 register map.
- **Risks/study notes:** Mixed-width control regs (`cr/xer`) must be handled carefully by debugger clients.

### `riscv-32bit-cpu.xml`
- **Purpose:** RISC-V RV32 integer register set.
- **Important symbols/config:** ABI names (`zero, ra, sp, ... t6`) + `pc`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Core RV32 CPU feature.
- **Risks/study notes:** `fp` alias used for `s0`; naming should stay ABI-consistent.

### `riscv-32bit-fpu.xml`
- **Purpose:** RISC-V RV32 single-precision FP register set.
- **Important symbols/config:** `ft0..ft11`, `fs0..fs11`, `fa0..fa7` (32-bit `ieee_single`).
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Optional F-extension feature for RV32.
- **Risks/study notes:** No explicit `fcsr` here; likely defined elsewhere in composition.

### `riscv-32bit-virtual.xml`
- **Purpose:** RISC-V virtualization-related debug register (RV32).
- **Important symbols/config:** `priv` (32-bit).
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Optional virtual-mode state exposure.
- **Risks/study notes:** Semantic meaning is compact; debugger needs architecture knowledge to interpret privilege level encoding.

### `riscv-64bit-cpu.xml`
- **Purpose:** RISC-V RV64 integer register set.
- **Important symbols/config:** Same ABI register names as RV32, all 64-bit, plus `pc`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Core RV64 CPU feature.
- **Risks/study notes:** Must pair with RV64 extensions to keep consistent widths.

### `riscv-64bit-fpu.xml`
- **Purpose:** RISC-V RV64 FP register set with float/double reinterpretation.
- **Important symbols/config:** union `riscv_double` (`ieee_single`/`ieee_double`); `ft0..ft11`, `fs*`, `fa*`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Optional FP/D extension for RV64.
- **Risks/study notes:** Union model enables both views; clients should treat as raw 64-bit storage.

### `riscv-64bit-virtual.xml`
- **Purpose:** RISC-V virtualization state (RV64).
- **Important symbols/config:** `priv` (64-bit).
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Optional virtual privilege register exposure.
- **Risks/study notes:** Width differs from RV32 version; tooling must select by XLEN.

### `rx-core.xml`
- **Purpose:** Renesas RX core + status/fpu-status register map.
- **Important symbols/config:** `r0..r15`, stack pointers, `psw/fpsw` detailed flags, control regs (`intb`, `bpc`, etc.), 64-bit `acc`.
- **Dependencies:** `gdb-target.dtd`; flag type references.
- **Integration role:** Main RX architectural feature.
- **Risks/study notes:** Rich flag decoding means bit-position drift would cause misleading debugger views.

### `s390-acr.xml`
- **Purpose:** s390 access-register bank.
- **Important symbols/config:** `acr0..acr15` group `access`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Optional feature augmenting s390 core.
- **Risks/study notes:** Access regs are architecture-specific; exposure should follow target capability.

### `s390-cr.xml`
- **Purpose:** s390 control-register bank.
- **Important symbols/config:** `cr0..cr15` (64-bit) group `control`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Optional privileged control-state feature.
- **Risks/study notes:** Sensitive system state; debugger writes may need policy gating.

### `s390-fpr.xml`
- **Purpose:** s390 floating-point registers.
- **Important symbols/config:** `fpc`, `f0..f15`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** FP extension for s390 targets.
- **Risks/study notes:** Straightforward; ensure consistent endianness handling for doubles.

### `s390-gs.xml`
- **Purpose:** s390 guarded-storage related system registers.
- **Important symbols/config:** `gs_reserved`, `gsd`, `gssm`, `gsepla`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Optional system feature for guarded storage.
- **Risks/study notes:** System-group regs often unavailable outside specific CPU modes.

### `s390-virt-kvm.xml`
- **Purpose:** s390 KVM-specific virtualization registers.
- **Important symbols/config:** `pp`, `pfault_token`, `pfault_select`, `pfault_compare`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Hypervisor-specific add-on feature.
- **Risks/study notes:** Backend-dependent semantics; should be exposed only in matching KVM environments.

### `s390-virt.xml`
- **Purpose:** s390 virtualization/system timing state.
- **Important symbols/config:** `ckc`, `cputm`, `last_break`, `prefix`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Optional virt/system feature block.
- **Risks/study notes:** `last_break`/`prefix` pointer semantics are platform-specific.

### `s390-vx.xml`
- **Purpose:** s390 vector extension register description.
- **Important symbols/config:** `vec128` type; low halves `v0l..v15l` plus full `v16..v31`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Vector extension state augmentation.
- **Risks/study notes:** Split low/full representation is nonuniform and easy to mishandle in consumers.

### `s390x-core64.xml`
- **Purpose:** s390x core 64-bit registers.
- **Important symbols/config:** `pswm`, `pswa`, `r0..r15` with groups (`psw`, `general`).
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Base 64-bit s390 core feature.
- **Risks/study notes:** Minimal core block relies on additional features (`fpr`, `acr`, etc.) for full state.

### `sparc32-cp0.xml`
- **Purpose:** SPARC32 control/privileged registers.
- **Important symbols/config:** `y`, `psr`, `wim`, `tbr`, `pc`, `npc`, `fsr`, `csr` with fixed regnums.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Companion to SPARC CPU/FPU base features.
- **Risks/study notes:** Regnum continuity is essential for legacy tool compatibility.

### `sparc32-cpu.xml`
- **Purpose:** SPARC32 integer register windows (current window view).
- **Important symbols/config:** `g*`, `o*`, `l*`, `i*` regs `0..31`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Base SPARC32 GPR map.
- **Risks/study notes:** Windowed register semantics mean debugger frame handling is architecture-sensitive.

### `sparc32-fpu.xml`
- **Purpose:** SPARC32 single-precision FPU register map.
- **Important symbols/config:** `f0..f31` with regnums `32..63`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** FPU extension to SPARC32 CPU/cp0 features.
- **Risks/study notes:** Fixed regnum block placement ties directly to combined register ordering.

### `sparc64-cp0.xml`
- **Purpose:** SPARC64 control register block.
- **Important symbols/config:** `pc`, `npc`, `state`, `fsr`, `fprs`, `y` at regnums `80..85`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Control-state extension for SPARC64.
- **Risks/study notes:** High regnums imply dependence on prior CPU/FPU register count.

### `sparc64-cpu.xml`
- **Purpose:** SPARC64 integer register window map.
- **Important symbols/config:** 64-bit `g/o/l/i` regs with regnums `0..31`.
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** Base SPARC64 core GPR feature.
- **Risks/study notes:** Same windowing caveats as SPARC32, now 64-bit width.

### `sparc64-fpu.xml`
- **Purpose:** SPARC64 floating-point register feature (single and double views).
- **Important symbols/config:** `f0..f31` (32-bit singles) plus `f32..f62` (64-bit doubles at even indices).
- **Dependencies:** `gdb-target.dtd`.
- **Integration role:** FPU extension for SPARC64 targets.
- **Risks/study notes:** Mixed-width, overlapping-style numbering requires careful client interpretation.

---

## Cross-file study notes (group-level)
- These files are static target-description fragments consumed by QEMU gdbstub to advertise architecture/extension-specific register layouts via the GDB remote protocol.
- Shared dependency is `gdb-target.dtd`; many files also depend on internal type IDs (`flags`, `vector`, `union`) being internally consistent.
- Main integration risk across the set is **register numbering/order stability**: many comments and explicit `regnum` values preserve legacy packet compatibility.
- Notable quality risks in this batch: likely XML syntax defects in `cf-fp.xml` and `m68k-fp.xml`, and suspicious register list inconsistency in `loongarch-lsx.xml`.

