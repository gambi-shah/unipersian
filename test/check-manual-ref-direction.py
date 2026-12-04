from pathlib import Path
from tempfile import TemporaryDirectory
import os
import subprocess
import xml.etree.ElementTree as ET

from pypdf import PdfReader


root = Path(__file__).resolve().parents[1]
env = os.environ.copy()
env["TEXINPUTS"] = f".:{root / 'doc'}:{root}:" + env.get("TEXINPUTS", "")
expected = {
    "babel.pdf#nameddest=subsection.2.3": "۳.۲",
    "xepersian-doc.pdf#nameddest=subsubsection.2.4.7": "۷.۴.۲",
}

with TemporaryDirectory(prefix="unipersian-manual-ref-") as directory:
    work = Path(directory)
    for _ in range(2):
        result = subprocess.run(
            ["lualatex", "-halt-on-error", "-interaction=nonstopmode", str(root / "doc/unipersian.tex")],
            cwd=work, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
        )
        if result.returncode:
            raise RuntimeError(result.stdout)
    subprocess.run(["pdftotext", "-bbox-layout", "unipersian.pdf", "unipersian.xml"],
                   cwd=work, check=True)
    pages = ET.parse(work / "unipersian.xml").getroot().findall(".//{*}page")
    pdf = PdfReader(work / "unipersian.pdf")
    checked = set()
    for index, page in enumerate(pdf.pages):
        annotations = page.get("/Annots")
        if not annotations:
            continue
        for reference in annotations.get_object():
            annotation = reference.get_object()
            action = annotation.get("/A", {}).get_object()
            url = str(action.get("/URI", ""))
            for suffix, physical_order in expected.items():
                if not url.endswith(suffix):
                    continue
                left, bottom, right, top = map(float, annotation["/Rect"])
                height = float(page.mediabox.height)
                words = []
                for word in pages[index].findall(".//{*}word"):
                    xmin, xmax = float(word.attrib["xMin"]), float(word.attrib["xMax"])
                    ymin, ymax = float(word.attrib["yMin"]), float(word.attrib["yMax"])
                    if left - 0.2 <= xmin and xmax <= right + 0.2 and height - top <= ymin and ymax <= height - bottom + 0.2:
                        words.append((xmin, word.text or ""))
                actual = "".join(text for _, text in sorted(words))
                assert actual == physical_order, (suffix, physical_order, actual, words)
                checked.add(suffix)
    assert checked == set(expected), (checked, set(expected))
    print("Manual references: RTL physical order and link destinations verified")
