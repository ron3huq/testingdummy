"""Pure numpy ETC1 / ETC2 encoder (no compiler needed: Termux, Windows, Linux).

encode(rgba_bytes, w, h, alpha) -> ETC2_RGB (8 bytes / 4x4 block) or ETC2_RGBA8 (EAC alpha + colour, 16 bytes / block),
the same layout as the game's encoder (v32_diy_face_codec.encode) that the kit studio code calls.
Colour blocks use ETC1 individual mode (valid ETC2), both sub-block orientations tried, every table and base colour
candidate scored, best kept.  Alpha uses EAC with every table x multiplier scored."""
import numpy as np

ETC_TAB = np.array([[2, 8, -2, -8], [5, 17, -5, -17], [9, 29, -9, -29], [13, 42, -13, -42],
                    [18, 60, -18, -60], [24, 80, -24, -80], [33, 106, -33, -106], [47, 183, -47, -183]], np.int32)
EAC_TAB = np.array([[-3, -6, -9, -15, 2, 5, 8, 14], [-3, -7, -10, -13, 2, 6, 9, 12], [-2, -5, -8, -13, 1, 4, 7, 12],
                    [-2, -4, -6, -13, 1, 3, 5, 12], [-3, -6, -8, -12, 2, 5, 7, 11], [-3, -7, -9, -11, 2, 6, 8, 10],
                    [-4, -7, -8, -11, 3, 6, 7, 10], [-3, -5, -8, -11, 2, 4, 7, 10], [-2, -6, -8, -10, 1, 5, 7, 9],
                    [-2, -5, -8, -10, 1, 4, 7, 9], [-2, -4, -8, -10, 1, 3, 7, 9], [-2, -5, -7, -10, 1, 4, 6, 9],
                    [-3, -4, -7, -10, 2, 3, 6, 9], [-1, -2, -3, -10, 0, 1, 2, 9], [-4, -6, -8, -9, 3, 5, 7, 8],
                    [-3, -5, -7, -9, 2, 4, 6, 8]], np.int32)


def _blocks(a, w, h):
    """(N,16,C) pixels of every 4x4 block, pixel k = x*4+y (column-major, as ETC indexes them)."""
    c = a.shape[2]
    b = a.reshape(h // 4, 4, w // 4, 4, c).transpose(0, 2, 3, 1, 4)        # by, bx, x, y, c
    return b.reshape(-1, 16, c)


def _sub(px, mask):
    """best (cost, base4, table, idx) for the pixels selected by mask (8 per sub-block) of every block"""
    sel = px[:, mask, :].astype(np.int32)                                   # N,8,3
    mean = sel.mean(1)
    best = None
    for d in (-1, 0, 1):                                                    # base colour candidates around the mean
        b4 = np.clip(np.round(mean / 17.0) + d, 0, 15).astype(np.int32)      # N,3
        base = b4 * 17
        for t in range(8):
            vals = np.clip(base[:, None, None, :] + ETC_TAB[t][None, :, None, None], 0, 255)   # N,4,1,3
            err = ((vals - sel[:, None, :, :]) ** 2).sum(-1)                 # N,4,8
            idx = err.argmin(1); cost = err.min(1).sum(1)                     # N,8 ; N
            if best is None:
                best = [cost, b4, np.full(len(px), t), idx]
            else:
                m = cost < best[0]
                best[0] = np.where(m, cost, best[0]); best[1] = np.where(m[:, None], b4, best[1])
                best[2] = np.where(m, t, best[2]); best[3] = np.where(m[:, None], idx, best[3])
    return best


def _colour(px):
    n = len(px); k = np.arange(16); x, y = k // 4, k % 4
    out = None
    for flip in (0, 1):
        m1 = (y < 2) if flip else (x < 2); m2 = ~m1
        c1, b1, t1, i1 = _sub(px, m1); c2, b2, t2, i2 = _sub(px, m2)
        cost = c1 + c2
        idx = np.zeros((n, 16), np.int32); idx[:, np.nonzero(m1)[0]] = i1; idx[:, np.nonzero(m2)[0]] = i2
        cand = (cost, flip, b1, b2, t1, t2, idx)
        if out is None:
            out = list(cand)
        else:
            m = cost < out[0]
            for j, v in enumerate(cand):
                if j == 1:
                    out[1] = np.where(m, v, out[1]) if isinstance(out[1], np.ndarray) else np.where(m, v, np.full(n, out[1]))
                elif np.ndim(v) == 1:
                    out[j] = np.where(m, v, out[j])
                else:
                    out[j] = np.where(m[:, None], v, out[j])
    cost, flip, b1, b2, t1, t2, idx = out
    flip = np.broadcast_to(flip, (n,)).astype(np.uint64)
    hi = ((b1[:, 0].astype(np.uint64) << 28) | (b2[:, 0].astype(np.uint64) << 24) | (b1[:, 1].astype(np.uint64) << 20)
          | (b2[:, 1].astype(np.uint64) << 16) | (b1[:, 2].astype(np.uint64) << 12) | (b2[:, 2].astype(np.uint64) << 8)
          | (t1.astype(np.uint64) << 5) | (t2.astype(np.uint64) << 2) | flip)            # diff bit (1) = 0
    msb = np.zeros(n, np.uint64); lsb = np.zeros(n, np.uint64)
    for k in range(16):
        v = idx[:, k].astype(np.uint64)
        msb |= ((v >> np.uint64(1)) & np.uint64(1)) << np.uint64(k)
        lsb |= (v & np.uint64(1)) << np.uint64(k)
    word = (hi << np.uint64(32)) | (msb << np.uint64(16)) | lsb
    return word.astype('>u8').tobytes()


def _alpha(al):
    """EAC blocks for (N,16) alpha"""
    n = len(al); al = al.astype(np.int32)
    lo, hi = al.min(1), al.max(1)
    base = (lo + hi + 1) // 2
    best = None
    for t in range(16):
        for mul in range(1, 16):
            vals = np.clip(base[:, None] + EAC_TAB[t][None, :] * mul, 0, 255)            # N,8
            err = (vals[:, :, None] - al[:, None, :]) ** 2                               # N,8,16
            idx = err.argmin(1); cost = err.min(1).sum(1)
            if best is None:
                best = [cost, np.full(n, t), np.full(n, mul), idx]
            else:
                m = cost < best[0]
                best[0] = np.where(m, cost, best[0]); best[1] = np.where(m, t, best[1])
                best[2] = np.where(m, mul, best[2]); best[3] = np.where(m[:, None], idx, best[3])
    cost, t, mul, idx = best
    word = (base.astype(np.uint64) << np.uint64(56)) | (mul.astype(np.uint64) << np.uint64(52)) | (t.astype(np.uint64) << np.uint64(48))
    for k in range(16):
        word |= idx[:, k].astype(np.uint64) << np.uint64(45 - 3 * k)
    return word.astype('>u8').tobytes()


def encode(rgba, w, h, alpha=False, chunk=4096):
    a = np.frombuffer(bytes(rgba), np.uint8).reshape(h, w, 4)
    px = _blocks(a, w, h)
    out = bytearray()
    for s in range(0, len(px), chunk):
        p = px[s:s + chunk]
        col = _colour(p[:, :, :3])
        if alpha:
            ab = _alpha(p[:, :, 3]); c8 = np.frombuffer(col, np.uint8).reshape(-1, 8); a8 = np.frombuffer(ab, np.uint8).reshape(-1, 8)
            out += np.concatenate([a8, c8], 1).tobytes()
        else:
            out += col
    return bytes(out)
