def shannon_fano(freq_dict):
    """
    Builds Shannon–Fano codebook from a frequency dictionary.
    freq_dict: {symbol: frequency}
    Returns: {symbol: code}
    """
    # Sort by frequency (descending)
    items = sorted(freq_dict.items(), key=lambda x: x[1], reverse=True)

    codebook = {}
    build_shannon_fano(items, codebook, "")
    return codebook


def build_shannon_fano(items, codebook, prefix):
    if len(items) == 1:
        # Only one symbol -> assign prefix
        symbol, _ = items[0]
        codebook[symbol] = prefix or "0"
        return

    # Split into two groups with as equal frequency sum as possible
    total = sum(freq for _, freq in items)
    acc = 0
    split_index = 0

    for i, (_, freq) in enumerate(items):
        acc += freq
        if acc >= total / 2:
            split_index = i
            break

    left = items[:split_index+1]
    right = items[split_index+1:]

    # Recurse
    build_shannon_fano(left, codebook, prefix + "0")
    build_shannon_fano(right, codebook, prefix + "1")


def shannon_fano_encode(text, codebook):
    return "".join(codebook[ch] for ch in text)


def shannon_fano_decode(encoded_bits, codebook):
    reverse = {v: k for k, v in codebook.items()}
    current = ""
    output = ""

    for bit in encoded_bits:
        current += bit
        if current in reverse:
            output += reverse[current]
            current = ""

    return output
