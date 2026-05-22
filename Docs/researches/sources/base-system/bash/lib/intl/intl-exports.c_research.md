# Research: sources/base-system/bash/lib/intl/intl-exports.c
- Purpose: Forces export of selected libintl symbols on Cygwin, especially data symbol plumbing.
- Important symbols/config: `IMP(x)` naming variation by ABI width, `VARIABLE(x)` asm-based export directive, `VARIABLE(libintl_version)`.
- Dependencies: Toolchain support for inline assembler directives on target.
- Integration role: Platform-specific ABI export fix-up for shared library consumers.
- Risks: Highly platform/toolchain sensitive; assembler directive drift can break exports silently.
- Study notes: This file is Cygwin-specific export mechanics, not runtime localization logic.
