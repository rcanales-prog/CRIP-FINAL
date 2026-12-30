import sys
import time

import click

from bitwise_xor import xor


### int a char
def char_from_int(byte: int) -> str:
    return chr(byte) if 32 <= byte < 127 else "."
