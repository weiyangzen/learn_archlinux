# Research: sources/base-system/bash/examples/functions/inetaddr
- Purpose: Converts IPv4 addresses between dotted-decimal and 32-bit hex forms.
- Important symbols/config: `inet2hex A.B.C.D`; `hex2inet [-r] [0x]XXXXXXXX` with optional byte-order reversal.
- Dependencies: Bash arithmetic, `getopts`, `printf`, substring slicing.
- Integration role: Utility functions for low-level networking scripts/tests.
- Risks: Limited validation (range checks absent in `inet2hex` beyond field count); only IPv4 supported.
- Study notes: Clear demonstration of byte extraction and reassembly using shell arithmetic.
