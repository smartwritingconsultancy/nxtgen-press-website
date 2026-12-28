#!/usr/bin/env python3
"""Packs samples/paper-team into dist/downloads/research-paper-team.zip. The same files always give the same zip."""
import pathlib
import zipfile

HERE = pathlib.Path(__file__).resolve().parent
with zipfile.ZipFile(HERE.parent / "dist/downloads/research-paper-team.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted((HERE / "paper-team").iterdir()):
        if f.is_file():
            z.writestr(zipfile.ZipInfo(f"research-paper-team/{f.name}", (2027, 1, 1, 0, 0, 0)), f.read_bytes(), zipfile.ZIP_DEFLATED)
