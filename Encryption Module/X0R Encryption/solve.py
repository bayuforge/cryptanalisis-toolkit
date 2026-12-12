# this technique brute force all possible key without crib dragging, although it is using a space character (0x20) as the possible key might be
# you can further edit this code so that it can brute force the possible key length or with the crib at line 14

import binascii

hex_string = "PLEASE_INSERT_CIPHER_IN_HEX"

ct = binascii.unhexlify(hex_string.strip())

def guess_key(ct, k):
    key = bytearray()
    for col in range(k):
        column = ct[col::k]
        most_common = Counter(column).most_common(1)[0][0]
        key.append(most_common ^ 0x20)      # assume the most frequent plaintext byte is a space
    return bytes(key)

for k in range(2, 13):
    key = guess_key(ct, k)
    pt = bytes(c ^ key[i % k] for i, c in enumerate(ct))
    score = sum(32 <= b < 127 for b in pt) / len(pt)
    print(k, key, round(score, 3))
