"""Minimal pure-Python AES (ECB, 128/192/256-bit keys) - for the 144-byte empty-PAK index only (no extra packages)."""
_S = [0] * 256; _IS = [0] * 256


def _init():
    p = q = 1
    _S[0] = 0x63
    while True:
        p = p ^ ((p << 1) & 0xff) ^ (0x1b if p & 0x80 else 0)
        q ^= q << 1; q ^= q << 2; q ^= q << 4; q &= 0xff
        if q & 0x80: q ^= 0x09
        x = q ^ ((q << 1) | (q >> 7)) & 0xff ^ ((q << 2) | (q >> 6)) & 0xff ^ ((q << 3) | (q >> 5)) & 0xff ^ ((q << 4) | (q >> 4)) & 0xff
        _S[p] = (x ^ 0x63) & 0xff
        if p == 1:
            break
    for i, v in enumerate(_S):
        _IS[v] = i


_init()


def _xt(a): return ((a << 1) ^ 0x1b) & 0xff if a & 0x80 else a << 1


def _mul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        a = _xt(a); b >>= 1
    return r


def _expand(key):
    nk = len(key) // 4; nr = nk + 6
    w = [list(key[4 * i:4 * i + 4]) for i in range(nk)]
    rc = 1
    for i in range(nk, 4 * (nr + 1)):
        t = list(w[i - 1])
        if i % nk == 0:
            t = t[1:] + t[:1]; t = [_S[b] for b in t]; t[0] ^= rc; rc = _xt(rc)
        elif nk > 6 and i % nk == 4:
            t = [_S[b] for b in t]
        w.append([a ^ b for a, b in zip(w[i - nk], t)])
    return [sum(w[4 * r:4 * r + 4], []) for r in range(nr + 1)], nr


def _enc(b, ks, nr):
    s = [x ^ k for x, k in zip(b, ks[0])]
    for r in range(1, nr + 1):
        s = [_S[x] for x in s]
        s = [s[(i + 4 * (i % 4)) % 16] for i in range(16)]                       # shift rows (column-major state)
        if r != nr:
            o = []
            for c in range(4):
                a = s[4 * c:4 * c + 4]
                o += [_mul(a[0], 2) ^ _mul(a[1], 3) ^ a[2] ^ a[3], a[0] ^ _mul(a[1], 2) ^ _mul(a[2], 3) ^ a[3],
                      a[0] ^ a[1] ^ _mul(a[2], 2) ^ _mul(a[3], 3), _mul(a[0], 3) ^ a[1] ^ a[2] ^ _mul(a[3], 2)]
            s = o
        s = [x ^ k for x, k in zip(s, ks[r])]
    return bytes(s)


def _dec(b, ks, nr):
    s = [x ^ k for x, k in zip(b, ks[nr])]
    for r in range(nr - 1, -1, -1):
        s = [s[(i - 4 * (i % 4)) % 16] for i in range(16)]
        s = [_IS[x] for x in s]
        s = [x ^ k for x, k in zip(s, ks[r])]
        if r != 0:
            o = []
            for c in range(4):
                a = s[4 * c:4 * c + 4]
                o += [_mul(a[0], 14) ^ _mul(a[1], 11) ^ _mul(a[2], 13) ^ _mul(a[3], 9),
                      _mul(a[0], 9) ^ _mul(a[1], 14) ^ _mul(a[2], 11) ^ _mul(a[3], 13),
                      _mul(a[0], 13) ^ _mul(a[1], 9) ^ _mul(a[2], 14) ^ _mul(a[3], 11),
                      _mul(a[0], 11) ^ _mul(a[1], 13) ^ _mul(a[2], 9) ^ _mul(a[3], 14)]
            s = o
    return bytes(s)


def ecb(key, data, encrypt):
    ks, nr = _expand(bytes(key))
    f = _enc if encrypt else _dec
    return b''.join(f(data[i:i + 16], ks, nr) for i in range(0, len(data), 16))
