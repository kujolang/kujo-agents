"""Strict shared media contracts and contained artifact I/O. No provider secrets."""
from __future__ import annotations
import hashlib
import json
import os
import stat
import tempfile
from contextlib import contextmanager
from functools import lru_cache
from pathlib import Path
from datetime import datetime, timezone
from jsonschema import Draft202012Validator, FormatChecker

CONTRACTS = Path(__file__).resolve().parents[1] / 'contracts'
if not CONTRACTS.is_dir(): CONTRACTS = Path(__file__).resolve().parent / 'schemas'
MAX_JSON_BYTES = 8_000_000
MAX_ARTIFACT_BYTES = 128_000_000


class MediaError(ValueError):
    """Only stable, non-sensitive codes cross the media CLI boundary."""
    def __init__(self, code):
        self.code = code
        super().__init__(code)

def now(): return datetime.now(timezone.utc).isoformat()
def digest(data): return hashlib.sha256(data).hexdigest()
def canonical(value): return json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False)


@lru_cache(maxsize=4)
def contract_validator(kind):
    schema = json.loads((CONTRACTS / f'{kind}.schema.json').read_text(encoding='utf-8'))
    return Draft202012Validator(schema, format_checker=FormatChecker())


def validate(kind, value):
    try:
        if not contract_validator(kind).is_valid(value):
            raise MediaError('INVALID_CONTRACT')
        canonical(value)
    except (TypeError, ValueError, RecursionError):
        raise MediaError('INVALID_CONTRACT') from None
    return value

def contained(workspace, relative, *, must_exist=False):
    root = Path(workspace).resolve(strict=True)
    p = Path(relative)
    if p.is_absolute() or '..' in p.parts or '\\' in str(p) or not p.parts:
        raise MediaError('PATH_OUTSIDE_WORKSPACE')
    current = root
    for part in p.parts:
        current /= part
        if current.is_symlink(): raise MediaError('SYMLINK_REJECTED')
    try: current.resolve(strict=must_exist).relative_to(root)
    except (ValueError, FileNotFoundError): raise MediaError('PATH_OUTSIDE_WORKSPACE') from None
    return current

@contextmanager
def open_regular(path, maximum_bytes=None):
    try:
        fd = os.open(path, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW)
    except OSError:
        raise MediaError('INVALID_ARTIFACT') from None
    with os.fdopen(fd, 'rb') as stream:
        details = os.fstat(stream.fileno())
        if not stat.S_ISREG(details.st_mode):
            raise MediaError('INVALID_ARTIFACT')
        if maximum_bytes is not None and details.st_size > maximum_bytes:
            raise MediaError('ARTIFACT_TOO_LARGE')
        yield stream


def read_bounded(path, maximum_bytes):
    with open_regular(path, maximum_bytes) as stream:
        content = stream.read(maximum_bytes + 1)
    if len(content) > maximum_bytes:
        raise MediaError('ARTIFACT_TOO_LARGE')
    return content


def read_json(path):
    try:
        return json.loads(read_bounded(path, MAX_JSON_BYTES).decode('utf-8'))
    except MediaError:
        raise
    except (OSError, ValueError, RecursionError):
        raise MediaError('INVALID_JSON_ARTIFACT') from None


def write_json(workspace, relative, value):
    path = contained(workspace, relative)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(dir=path.parent, prefix=f'.{path.name}-')
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as stream:
            json.dump(value, stream, indent=2, sort_keys=True, allow_nan=False)
            stream.write('\n')
        os.replace(name, path)
    finally:
        Path(name).unlink(missing_ok=True)


def artifact(workspace, relative):
    path = contained(workspace, relative, must_exist=True)
    checksum = hashlib.sha256()
    with open_regular(path, MAX_ARTIFACT_BYTES) as stream:
        remaining = MAX_ARTIFACT_BYTES
        for chunk in iter(lambda: stream.read(min(1024 * 1024, remaining + 1)), b''):
            remaining -= len(chunk)
            if remaining < 0:
                raise MediaError('ARTIFACT_TOO_LARGE')
            checksum.update(chunk)
    return {'path': relative, 'sha256': checksum.hexdigest()}


def verify_ref(workspace, ref):
    if artifact(workspace, ref['path']) != ref: raise MediaError('ARTIFACT_HASH_MISMATCH')
    return contained(workspace, ref['path'], must_exist=True)


def read_verified(workspace, ref):
    path = contained(workspace, ref['path'], must_exist=True)
    content = read_bounded(path, MAX_ARTIFACT_BYTES)
    if digest(content) != ref['sha256']:
        raise MediaError('ARTIFACT_HASH_MISMATCH')
    return content
