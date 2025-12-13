# def to_bitstring(byte_data):
#     return "".join(f"{byte:08b}" for byte in byte_data)

# def from_bitstring(bitstring):
#     return bytes(int(bitstring[i:i+8], 2) for i in range(0, len(bitstring), 8))

def pad_bits(bits, group=4):
    padding = (group - (len(bits) % group)) % group
    return bits + ("0" * padding), padding
