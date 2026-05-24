## `ibm02v01.xml` — XML 1.0 legal character-range validity case

**Purpose**
- Validity test input for Qt’s `QXmlStream`/corelib serialization suite.
- Specifically exercises XML production 2 (“Char”) legal codepoint set, including boundary/discrete examples across BMP and supplementary planes.

**Important symbols / configuration in file**
- XML declaration: `version="1.0"`, `encoding="UTF-8"`.
- Internal DTD subset:
  - `<!ELEMENT book ANY>` defines minimal root element shape.
  - Comment states intent: legal character ranges + discrete legal characters for production 02.
  - A PI declaration-like construct (`<? ... ?>`) whose target/text embeds markers for key allowed `Char` ranges:
    - `#x9`, `#xA`, `#xD`
    - `#x20-#xD7FF`
    - `#xE000-#xFFFD`
    - `#x10000-#x10FFFD` (and related high-plane samples shown inline)
- Document body: `<book/>`.

**Dependencies**
- Requires XML parser support for:
  - UTF-8 decoding.
  - DTD internal subset parsing.
  - Processing instruction tokenization.
  - Unicode handling beyond BMP (surrogate-pair-capable implementation path).

**Integration role in suite**
- Acts as a **positive/valid** regression vector: parser should accept this document without character-validity failures.
- Helps guard XML character-range compliance in stream reader behavior.

**Risks / fragility**
- High risk of accidental corruption when edited in non-Unicode-safe tools (especially supplementary-plane chars).
- PI target/content edge cases may expose parser differences (name-char handling vs general char validity checks).
- Line ending/tab preservation matters for `#x9/#xA/#xD` intent.

**Study notes**
- Compare against sibling `P02` invalid cases to understand exact boundary failures.
- When debugging failures, isolate:
  1. decode stage (UTF-8),
  2. DTD/PI lexical stage,
  3. XML `Char` production validation stage.
