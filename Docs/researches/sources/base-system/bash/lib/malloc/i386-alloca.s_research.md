# Research: sources/base-system/bash/lib/malloc/i386-alloca.s

## Purpose
AT&T-syntax x86 assembly `alloca` implementation for i386 toolchains.

## Important Symbols / Config
- Global symbol: `alloca`.
- Aligns requested size to 4 bytes, subtracts from `%esp`, returns new stack pointer.
- Preserves return flow by juggling return address in `%edx`.

## Dependencies
Assembler and ABI support for 32-bit i386 calling convention.

## Integration Role
Alternative alloca object selected by build configuration instead of C fallback.

## Risks
- ABI/compiler assumptions are strict; unsuitable for modern 64-bit ABI without adaptation.
- Minimal safety checks (size wrapping not validated).

## Study Notes
Useful historical artifact; pairs with `x386-alloca.s` for platform-specific assembly variants.
