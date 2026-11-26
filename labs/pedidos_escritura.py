"""Semana 2: confirmar una escritura ficticia antes de ejecutarla."""

import argparse
import json
import sys
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, ValidationError

if __package__:
    from .pedidos import crear_catalogo_pedidos
else:
    from pedidos import crear_catalogo_pedidos


class CambioEstadoPedido(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    id: str = Field(pattern=r"^PED-[0-9]{3}$")
    estado: Literal["en preparación", "enviado"]


def preparar_cambio(
    nombre: str,
    argumentos: str,
    *,
    permite_escritura: bool,
    pedidos: dict[str, str],
) -> CambioEstadoPedido:
    if nombre != "actualizar_estado_pedido":
        raise ValueError("Herramienta no permitida.")
    if not permite_escritura:
        raise PermissionError("No hay permiso para modificar pedidos.")
    cambio = CambioEstadoPedido.model_validate_json(argumentos)
    if cambio.id not in pedidos:
        raise LookupError("Pedido no encontrado.")
    return cambio


def aplicar_cambio(
    cambio: CambioEstadoPedido,
    *,
    confirmado: bool,
    pedidos: dict[str, str],
) -> dict[str, str]:
    if not confirmado:
        raise PermissionError("La operación no fue confirmada.")
    estado_anterior = pedidos[cambio.id]
    pedidos[cambio.id] = cambio.estado
    return {
        "id": cambio.id,
        "estado_anterior": estado_anterior,
        "estado_actual": cambio.estado,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "argumentos",
        help='JSON, por ejemplo: {"id":"PED-001","estado":"enviado"}',
    )
    parser.add_argument("--herramienta", default="actualizar_estado_pedido")
    parser.add_argument("--sin-permiso", action="store_true")
    args = parser.parse_args()
    pedidos = crear_catalogo_pedidos()

    try:
        cambio = preparar_cambio(
            args.herramienta,
            args.argumentos,
            permite_escritura=not args.sin_permiso,
            pedidos=pedidos,
        )
    except ValidationError:
        parser.exit(1, "Argumentos inválidos para actualizar el pedido.\n")
    except (PermissionError, ValueError, LookupError) as error:
        sys.exit(str(error))

    print(f"Propuesta: {cambio.id}: {pedidos[cambio.id]} → {cambio.estado}.")
    confirmacion_esperada = f"CONFIRMAR {cambio.id} {cambio.estado}"
    try:
        confirmacion = input(
            f"Para aplicar el cambio, escribí '{confirmacion_esperada}': "
        )
    except EOFError:
        sys.exit("La operación no fue confirmada.")
    try:
        resultado = aplicar_cambio(
            cambio,
            confirmado=confirmacion == confirmacion_esperada,
            pedidos=pedidos,
        )
    except PermissionError as error:
        sys.exit(str(error))
    print(json.dumps(resultado, ensure_ascii=False))


if __name__ == "__main__":
    main()
