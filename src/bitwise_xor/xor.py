import sys
from typing import BinaryIO

# 64 KB
CHUNK = 64 * 1024


def xor(data: bytes, key: bytes, offset: int) -> bytes:
    n: int = len(data)
    start = offset % len(key)
    ## key -> 101101
    ## CHUNK 1
    ## data -> ..11101
    ##           vvvvv
    ##           01011  -> start = offset % len = 1
    aligned = key[start:] + key[:start]
    ## aligned -> 01101
    ## CHUNK 2
    ## data -> 1101010...
    ##         vvvvv
    ##         10111    -> start = 0
    stream = (aligned * (n // len(key) + 1))[:n]
    ## 1010101110101010101010...
    ## 101101
    ##       101101
    ##             101101
    ##                   ...

    ## little endian
    x = int.from_bytes(data, "little") ^ int.from_bytes(stream, "little")
    return x.to_bytes(n, "little")


def bitwise_xor(file: BinaryIO, key: bytes) -> None:
    if not key:
        raise ValueError("La llave no debe ser nula")

    offset: int = 0
    while chunk := file.read(CHUNK):
        result = xor(chunk, key, offset)
        sys.stdout.buffer.write(result)
        offset += len(chunk)
        ## key  -> 101
        ## data -> 1110 1111 1001
        ##         vvvv vvvv vvvv
        ##         010| ||        offset 0
        ##            1 10        offset 3
        ##                ...     ...

    sys.stdout.buffer.flush()
