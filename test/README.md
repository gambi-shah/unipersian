# Examples and tests

The `.tex` files are standalone documents. Use the UniPersian and BabelBidi
versions being tested rather than older installed copies. They require a TeX
Live installation with the relevant packages and fonts. Unless noted below,
compile Unicode-engine documents with LuaLaTeX or XeLaTeX. Run the engine
from a writable output directory; generated PDF files already present in this
directory are previews and may not reflect the current sources.

## Examples

| File | Purpose |
| --- | --- |
| `lua.tex` | Persian and English text, lists, dates and footnotes. |
| `book-parts.tex` | Book parts, chapters and references. |
| `persian-items.tex` | Persian paragraphs and nested Persian list items; also tests pdfLaTeX. |
| `kashida.tex` | Switch Persian kashida on and off. |
| `listings.tex` | Persian text in a listing using `unipersian-listings`. |
| `minted.tex` | Persian text in a highlighted Python listing; requires `minted` and its external tools, plus Vazir Code. |
| `quickindex.tex` | Automatic Persian index; requires `xindy` and unrestricted `-shell-escape`. |
| `uperflag-example.tex` | Draw the independent `uperflag` package's flag; LuaLaTeX. |
| `pdftex-langs.tex`, `four-languages-processed.tex` | Multilingual pdfLaTeX documents; the latter also needs `serto`. |
| `xepersian-XB.tex` | Compare XePersian and UniPersian kashida with XB Kayhan font variants; XeLaTeX and the listed fonts are required. Define `\UseXePersian` before input to select XePersian. |
| `xepersian-logo.tex` | The XePersian logo in text and a PDF bookmark; all three engines. |

## Developer checks

| File | Purpose |
| --- | --- |
| `persian-api.tex` | Font families, date counters, math digits and Persian environments; supports `\UseUnicodeMath` and `\UseLateUnicodeMath`. |
| `persian-date-pdftex.tex` | Solar Hijri and Shahanshahi dates in pdfLaTeX; define `\UseShah` to test the `shahanshahi` option. |
| `localize.tex` | Persian aliases and load-order-sensitive localization; see the switches in the source. |
| `starred-blocks.tex` | Indentation and scope of starred direction and language environments; all three engines. |
| `shell-escape.tex` | Shell-escape detection; test disabled, restricted and unrestricted modes. |
| `fontfallback.tex`, `fontfallback.lua` | LuaLaTeX font fallback, actual glyph fonts and sizes; add `test/` to `TEXINPUTS`. |
| `xy-digits.tex` | Math and Persian digits with XY-pic; define `\XYAfter` to change package order. |
| `inline-language.tex`, `check-inline-language.py` | Inline language and direction changes, including physical positions and `\hfill`. |
| `check-manual-ref-direction.py` | Physical order and destinations of external links in the manual. |

Run the Python checks from the repository root:

```sh
python3 test/check-inline-language.py
python3 test/check-manual-ref-direction.py
```

Both need `pdftotext` and the relevant TeX engines; the manual check also
needs Python's `pypdf`, the manual's fonts and its documentation dependencies.
The checks create their build files in temporary directories.
