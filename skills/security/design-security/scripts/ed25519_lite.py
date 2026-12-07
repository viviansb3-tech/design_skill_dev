#!/usr/bin/env python3
"""Minimal pure-Python RFC 8032 Ed25519 signing and verification (zero dependencies)."""

import hashlib

_B = 256
_Q = 2**255 - 19
_L = 2**252 + 27742317777372353535851937790883648493
_D = -121665 * pow(121666, _Q - 2, _Q) % _Q
_I = pow(2, (_Q - 1) // 4, _Q)


def _h(m: bytes) -> bytes:
    return hashlib.sha512(m).digest()


def _inv(x: int) -> int:
    return pow(x, _Q - 2, _Q)


def _xrecover(y: int) -> int:
    xx = (y * y - 1) * _inv(_D * y * y + 1)
    x = pow(xx, (_Q + 3) // 8, _Q)
    if (x * x - xx) % _Q != 0:
        x = (x * _I) % _Q
    if x % 2 != 0:
        x = _Q - x
    return x


_BY = 4 * _inv(5) % _Q
_BX = _xrecover(_BY)
_BASE = (_BX % _Q, _BY % _Q)


def _edwards(p: tuple[int, int], q: tuple[int, int]) -> tuple[int, int]:
    x1, y1 = p
    x2, y2 = q
    x3 = (x1 * y2 + x2 * y1) * _inv(1 + _D * x1 * x2 * y1 * y2)
    y3 = (y1 * y2 + x1 * x2) * _inv(1 - _D * x1 * x2 * y1 * y2)
    return (x3 % _Q, y3 % _Q)


def _scalarmult(p: tuple[int, int], e: int) -> tuple[int, int]:
    if e == 0:
        return (0, 1)
    q = _scalarmult(p, e // 2)
    q = _edwards(q, q)
    if e & 1:
        q = _edwards(q, p)
    return q


def _encodeint(y: int) -> bytes:
    return y.to_bytes(32, "little")


def _encodepoint(p: tuple[int, int]) -> bytes:
    x, y = p
    bits = [(y >> i) & 1 for i in range(_B - 1)] + [x & 1]
    return bytes(sum(bits[i * 8 + j] << j for j in range(8)) for i in range(_B // 8))


def _bit(h: bytes, i: int) -> int:
    return (h[i // 8] >> (i % 8)) & 1


def _hint(m: bytes) -> int:
    h = _h(m)
    return sum(2**i * _bit(h, i) for i in range(2 * _B))


def _decodeint(s: bytes) -> int:
    return int.from_bytes(s, "little")


def _decodepoint(s: bytes) -> tuple[int, int]:
    y = sum(2**i * _bit(s, i) for i in range(_B - 1))
    x = _xrecover(y)
    if x & 1 != _bit(s, _B - 1):
        x = _Q - x
    p = (x, y)
    x_on = (-(x * x) + y * y - 1 - _D * x * x * y * y) % _Q
    if x_on != 0:
        raise ValueError("Point is not on Ed25519 curve")
    return p


def public_key_from_seed(seed: bytes) -> bytes:
    h = _h(seed)
    a = 2**(_B - 2) + sum(2**i * _bit(h, i) for i in range(3, _B - 2))
    return _encodepoint(_scalarmult(_BASE, a))


def sign(message: bytes, seed: bytes) -> bytes:
    h = _h(seed)
    a = 2**(_B - 2) + sum(2**i * _bit(h, i) for i in range(3, _B - 2))
    pk = _encodepoint(_scalarmult(_BASE, a))
    r = _hint(h[_B // 8 : _B // 4] + message)
    rp = _scalarmult(_BASE, r)
    s = (r + _hint(_encodepoint(rp) + pk + message) * a) % _L
    return _encodepoint(rp) + _encodeint(s)


def verify(signature: bytes, message: bytes, public_key: bytes) -> bool:
    if len(signature) != _B // 4 or len(public_key) != _B // 8:
        return False
    try:
        r = _decodepoint(signature[: _B // 8])
        a = _decodepoint(public_key)
    except ValueError:
        return False
    s = _decodeint(signature[_B // 8 : _B // 4])
    h = _hint(_encodepoint(r) + public_key + message)
    return _scalarmult(_BASE, s) == _edwards(r, _scalarmult(a, h))
