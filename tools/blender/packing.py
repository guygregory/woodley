"""Lossless container compression for the static terrain in Blender.

Canvas.toDataURL('image/png') favours speed. Keep its exact scanline bytes
and metadata. Repack just the DEFLATE stream for embedding and verify it.
"""
import struct
import zlib


def compact(raw):
    if not raw.startswith(b'\x89PNG\r\n\x1a\n'):
        raise ValueError('Expected a PNG terrain tile')
    parts = []
    start = stop = None
    i = 8
    while i < len(raw):
        n, kind = struct.unpack_from('>I4s', raw, i)
        end = i + 12 + n
        if end > len(raw) or zlib.crc32(raw[i+4:end-4]) != struct.unpack_from('>I', raw, end-4)[0]:
            raise ValueError('Damaged PNG chunk')
        if kind == b'IDAT':
            if start is None:
                start = i
            if stop is not None and i != stop:
                raise ValueError('Nonconsecutive PNG stream')
            stop = end
            parts.append(raw[i+8:end-4])
        i = end
    if not parts or kind != b'IEND':
        raise ValueError('Incomplete PNG')
    filtered = zlib.decompress(b''.join(parts))
    packed = zlib.compress(filtered, 6)
    if len(packed) + 12 >= stop - start:
        return raw
    if zlib.decompress(packed) != filtered:
        raise ValueError('Terrain compression mismatch')
    body = b'IDAT' + packed
    return (raw[:start] + struct.pack('>I', len(packed)) + body
            + struct.pack('>I', zlib.crc32(body)) + raw[stop:])
