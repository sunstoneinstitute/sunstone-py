"""File extension to media type mapping shared by format handlers and push.

`MEDIA_TYPES` is the source of truth for every extension sunstone reads,
writes or uploads. Other extensions fall back to the standard library's
built-in table, without the system files (`/etc/mime.types`, the Windows
registry) that would make the answer differ between machines.
"""

import mimetypes
from pathlib import PurePath

OCTET_STREAM = "application/octet-stream"

MEDIA_TYPES: dict[str, str] = {
    # Tabular
    ".parquet": "application/vnd.apache.parquet",
    ".csv": "text/csv",
    ".tsv": "text/tab-separated-values",
    ".json": "application/json",
    ".xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    # RDF and geo
    ".ttl": "text/turtle",
    ".nt": "application/n-triples",
    ".jsonld": "application/ld+json",
    ".geojson": "application/geo+json",
    ".topojson": "application/json",
    # Documents
    ".pdf": "application/pdf",
    ".rtf": "application/rtf",
    ".txt": "text/plain",
    ".doc": "application/msword",
    ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    ".ppt": "application/vnd.ms-powerpoint",
    ".pptx": "application/vnd.openxmlformats-officedocument.presentationml.presentation",
    ".xls": "application/vnd.ms-excel",
    ".md": "text/markdown",
    ".html": "text/html",
    ".tex": "application/x-tex",
    ".bib": "application/x-bibtex",
}

_BUILTIN = mimetypes.MimeTypes()  # built-in table only; mimetypes.guess_type() also reads system files


def media_type_for(path: str | PurePath) -> str:
    """Media type for a file, from its extension."""
    name = PurePath(path).name
    return MEDIA_TYPES.get(PurePath(name).suffix.lower()) or _BUILTIN.guess_type(name)[0] or OCTET_STREAM
