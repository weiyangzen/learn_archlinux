# Research: sources/base-system/glibc/iconvdata/testdata/ISO-2022-JP-2

Source group: `group-002327-2c1992b33869`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/iconvdata/testdata/ISO-2022-JP-2`
- **Purpose:** Raw test corpus encoded in `ISO-2022-JP-2`, designed to stress stateful `iconv` decoding across many character sets and shifts.
- **Important symbols/configuration:** Heavy use of ISO-2022 escape-state machinery (`ESC` sequences), including G0 designations (e.g. ASCII/JIS/GB/KSC/JIS X 0212 families), G2 designations (`ESC . A`, `ESC . F`), and SS2 invocation (`ESC N`) for 96-set chars.
- **Coverage shape:** Starts with ASCII, then Latin/Greek via G2 single-shifts, kana and large JIS planes, then GB/KSC examples; includes explicit multilingual sample lines at the end.
- **Dependencies:** Relies on glibc `iconv` modules for `ISO-2022-JP-2` and referenced sub-charsets (JIS X 0208/0212, GB2312, KSC5601, ISO-8859-1/7 behavior).
- **Integration role:** Input side of a golden test pair; expected decode is the sibling `ISO-2022-JP-2..UTF8`.
- **Risks:** Very fragile to text-editor damage (stripped `ESC`, re-encoding, whitespace normalization, newline conversion). Stateful decoding bugs often appear at line boundaries and after designation/single-shift transitions.
- **Study notes:** The tail sample (“Just for a test of JISX0212...”, JP/CN/KR greetings) is a quick sanity anchor for cross-charset switching correctness.

## FILE: `sources/base-system/glibc/iconvdata/testdata/ISO-2022-JP-2..UTF8`
- **Purpose:** Golden UTF-8 expected output corresponding to decoding `ISO-2022-JP-2`.
- **Important symbols/configuration:** Plain Unicode text covering the same sequence: ASCII, Latin-1, Greek, half-width katakana, full-width symbols, large kanji ranges, and extended ideographs.
- **Key sentinel content:** Includes explicit multilingual checks and the note `騏驎` where the second character validates JIS X 0212 mapping.
- **Dependencies:** Consumed by regression tests as an oracle file; must stay byte-stable UTF-8.
- **Integration role:** Output comparator for `iconv` decode tests; detects mapping/state regressions by direct diff against converter output.
- **Risks:** Accidental normalization (`NFC/NFKC` changes), character substitution, or editor/font confusion can silently invalidate expected bytes.
- **Study notes:** Best verification path is deterministic conversion + byte diff against this file, then spot-check sentinel lines (JP/CN/KR + JISX0212 pair).

Reference used for escape-sequence interpretation: RFC 1554 (`ISO-2022-JP-2`)  
https://datatracker.ietf.org/doc/rfc1554/

