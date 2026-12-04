LaTeX Package: UniPersian v1.0.0 2026-12-04
--------------------------------------------

Persian typesetting for LaTeX with LuaLaTeX (recommended), XeLaTeX, and pdfTeX (basic support), using BabelBidi.

## Description

UniPersian provides Persian typesetting for LaTeX with LuaLaTeX (recommended), XeLaTeX, and pdfTeX (basic support), using BabelBidi, which extends Babel with bidirectional typesetting support. It supports Persian as the main or a secondary language in multilingual documents and adds Persian-specific font configuration, translated captions, optional Persian aliases for commands and environments, numeral formats and text and math digit handling, Solar Hijri and Shahanshahi dates, kashida justification, and automatic Persian index generation. LuaLaTeX additionally provides character-based language and font selection. UniPersian implements the full set of public XePersian interfaces; however, differences in the underlying implementation may affect typesetting results, including line and page breaks.

## Features

- Persian font configuration, including separate text, sans-serif, monospaced, and decorative font families.
- Persian text and math digits, and numeral formats (cardinal, ordinal, alphabetic, and Abjad).
- Persian translations for standard LaTeX captions and selected package and class labels, with optional Persian aliases for commands, environments, and supported keys.
- Solar Hijri and Shahanshahi calendar support.
- Kashida justification and automatic Persian index generation with `xindy`.
- Persian support for `listings` through the bundled `unipersian-listings` subpackage.

## Installation

### From CTAN

https://ctan.org/pkg/unipersian

With TeX Live:

~~~bash
tlmgr install unipersian babelbidi
~~~

In MiKTeX, install both packages from the **Packages** tab in MiKTeX Console. For distribution-managed TeX Live, use the system package manager.

### From GitHub

~~~bash
git clone https://github.com/gambi-shah/unipersian.git
~~~

Put the package files in a TeX-searchable directory or next to your document. Use a compatible version of BabelBidi.

## Usage

~~~latex
\documentclass{article}
\usepackage{unipersian}

\begin{document}
سلام دنیا!
\end{document}
~~~

For Persian as a secondary language in an English document, use `\usepackage[main=english]{unipersian}` and write Persian text with `\rl{...}` or the `persian` environment.

Compile with LuaLaTeX (recommended), XeLaTeX, or pdfTeX (basic support). For pdfTeX, install [Arabi](https://ctan.org/pkg/arabi). With XeLaTeX, load UniPersian after other packages, especially `hyperref`.

## Documentation

See the [main manual](doc/unipersian.pdf) for configuration and examples.

For right-to-left presentations, the separately installed `beamer-rl` class is recommended with LuaLaTeX; standard Beamer is also supported. The distribution includes `uperflag`, a standalone LuaLaTeX package for drawing the Lion and Sun flag.

See [examples and tests](test/README.md) for sample documents and their requirements.

## License and maintainer

- License: [LPPL 1.3c or later](LICENSE).
- Maintainer: Amer Amikhteh.
- Report bugs at the [issue tracker](https://github.com/gambi-shah/unipersian/issues).
