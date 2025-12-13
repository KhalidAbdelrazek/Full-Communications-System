def pad_bits(bits, group=4):
    padding = (group - (len(bits) % group)) % group
    return bits + ("0" * padding), padding