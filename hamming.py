def hamming_encode_4bits(data_bits):
    d1, d2, d3, d4 = map(int, data_bits)
    p1 = d1 ^ d2 ^ d4
    p2 = d1 ^ d3 ^ d4
    p3 = d2 ^ d3 ^ d4
    return f"{p1}{p2}{d1}{p3}{d2}{d3}{d4}"

def hamming_decode_7bits(bits):
    b = list(map(int, bits))
    p1 = b[0]
    p2 = b[1]
    d1 = b[2]
    p3 = b[3]
    d2 = b[4]
    d3 = b[5]
    d4 = b[6]

    c1 = p1 ^ d1 ^ d2 ^ d4
    c2 = p2 ^ d1 ^ d3 ^ d4
    c3 = p3 ^ d2 ^ d3 ^ d4

    error_position = c1 * 1 + c2 * 2 + c3 * 4

    if error_position != 0:
        b[error_position - 1] ^= 1

    d1 = b[2]
    d2 = b[4]
    d3 = b[5]
    d4 = b[6]

    return f"{d1}{d2}{d3}{d4}", error_position != 0
