# this technique only works for weak X0R encryption, with the fact that you may know the crib is

hex_string = "PLEASE_INSERT_CIPHER_IN_HEX"

ct = binascii.unhexlify(hex_string.strip())
crib = b"FLAG{"          # your guess at some plaintext (or could be any text you may suspect inside the cipher)
k = 5                   # key length, if you know it

# For each offset, compute what the key would have to be there
for p in range(len(ct) - len(crib) + 1):
    frag = bytes(ct[p + j] ^ crib[j] for j in range(len(crib)))
    # Printable fragments are plausible if the key is readable text
    if all(32 <= b < 127 for b in frag):
        print(p, p % k, frag)
