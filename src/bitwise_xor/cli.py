import os
from sys import exit
from typing import BinaryIO

import click

from bitwise_xor.xor import bitwise_xor


@click.command(context_settings={"help_option_names": ["-h", "--help"]})
@click.option(
    "-f",
    "--file",
    type=click.File("rb"),
    default="-",
    show_default=True,
    help="Archivo a leer (default: stdin)",
)
@click.option(
    "-k",
    "--key",
    type=str,
    help="Llave XOR (texto UTF-8)",
)
@click.option(
    "--key-hex",
    type=str,
    help="Llave XOR en hex",
)
@click.option(
    "-g",
    "--generate-key",
    type=int,
    metavar="N",
    help="Genera N bytes aleatorios como clave",
)
@click.option(
    "--show/--no-show",
    default=True,
    show_default=True,
    help="Muestra el procedimiento byte a byte",
)
@click.option(
    "--format",
    "fmt",
    type=click.Choice(["hex", "bin", "dec", "ascii"]),
    default="ascii",
    show_default=True,
)
@click.option(
    "-n",
    "--limit",
    type=int,
    help="Procesar solo los primeros N bytes",
)
def CLI(file: BinaryIO, key, key_hex, generate_key, show, fmt, limit):
    if key and key_hex:
        raise click.UsageError("Usa solo una de --key o --key-hex")
    if key_hex:
        try:
            raw = bytes.fromhex(key_hex)
        except ValueError as e:
            raise click.BadParameter(f"hex invalido: {e}", param_hint="--key-hex")
    elif generate_key is not None:
        if generate_key <= 0:
            raise click.BadParameter("debe ser > 0", param_hint="--generate-key")
        raw = os.urandom(generate_key)
        click.echo(f"clave generada (hex): {raw.hex()}", err=True)
    elif key is not None:
        raw = key.encode()
    else:
        raw = click.prompt("Key", err=True, hide_input=True).encode()

    if not raw:
        raise click.UsageError("La llave no puede estar vacia")

    ## TODO implementar las otras opciones
    bitwise_xor(file, raw)


if __name__ == "__main__":
    exit(CLI())
