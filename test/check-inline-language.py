#!/usr/bin/env python3
"""Verify that inline language changes preserve the line and hfill."""

import os
from pathlib import Path
import subprocess
import tempfile
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
env = os.environ.copy()
env['TEXINPUTS'] = str(root) + ':' + env.get('TEXINPUTS', '')
namespace = {'html': 'http://www.w3.org/1999/xhtml'}

with tempfile.TemporaryDirectory(prefix='unipersian-inline-', dir='/tmp') as tmp:
    for engine in ('xelatex', 'lualatex'):
        directory = Path(tmp) / engine
        directory.mkdir()
        subprocess.run([engine, '-interaction=nonstopmode', '-halt-on-error',
                        str(root / 'test/inline-language.tex')],
                       cwd=directory, env=env, check=True, stdout=subprocess.DEVNULL)
        xml = subprocess.check_output(['pdftotext', '-bbox-layout',
                                       str(directory / 'inline-language.pdf'), '-'])
        words = ET.fromstring(xml).findall('.//html:word', namespace)
        formulae = [word for word in words if word.text == 'Q']
        assert len(formulae) == 8, (engine, len(formulae))
        for number, formula in enumerate(formulae, 1):
            baseline = float(formula.attrib['yMax'])
            right = [word for word in words
                     if float(word.attrib['xMin']) > float(formula.attrib['xMax']) + 100
                     and abs(float(word.attrib['yMax']) - baseline) < 5]
            assert right, (engine, number, 'inline text did not stay on the line or hfill failed')
        marker = next(word for word in words if word.text == 'LEFTMARK')
        right = [word for word in words
                 if float(word.attrib['xMin']) > float(marker.attrib['xMax']) + 100
                 and abs(float(word.attrib['yMax']) - float(marker.attrib['yMax'])) < 5]
        assert right, (engine, 'RTL paragraph: language switch or hfill failed')
        print(f'{engine}: inline language and direction commands preserve hfill')
