"""Tests for the shared extension → media type table."""

from __future__ import annotations

import mimetypes
from pathlib import Path

import pytest

from sunstone.handlers import BlobFormatHandler
from sunstone.media_types import MEDIA_TYPES, OCTET_STREAM, media_type_for


@pytest.mark.parametrize(
    "path, expected",
    [
        ("data/notes.md", "text/markdown"),
        (Path("REPORT.PDF"), "application/pdf"),
        ("photo.png", "image/png"),  # not in MEDIA_TYPES: standard library built-in table
        ("archive.unknownext", OCTET_STREAM),
        ("no-extension", OCTET_STREAM),
    ],
)
def test_media_type_for(path, expected):
    assert media_type_for(path) == expected


def test_system_mime_files_are_ignored(monkeypatch):
    monkeypatch.setattr(mimetypes, "guess_type", lambda *a, **k: ("application/x-from-system", None))
    assert media_type_for("photo.png") == "image/png"


def test_blob_handler_uses_shared_table():
    for ext, mimes in BlobFormatHandler._CONTENT_TYPES.items():
        assert mimes == (MEDIA_TYPES[ext],)
