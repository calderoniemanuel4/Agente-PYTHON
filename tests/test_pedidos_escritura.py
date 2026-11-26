import subprocess
import sys
import unittest
from pathlib import Path

from pydantic import ValidationError

from labs.pedidos import crear_catalogo_pedidos
from labs.pedidos_escritura import aplicar_cambio, preparar_cambio


PROJECT_ROOT = Path(__file__).resolve().parents[1]
PROPUESTA = '{"id":"PED-001","estado":"enviado"}'


class EscrituraPedidosTests(unittest.TestCase):
    def test_solo_escribe_despues_de_confirmar(self) -> None:
        pedidos = crear_catalogo_pedidos()
        cambio = preparar_cambio(
            "actualizar_estado_pedido",
            PROPUESTA,
            permite_escritura=True,
            pedidos=pedidos,
        )
        self.assertEqual(pedidos["PED-001"], "en preparación")
        with self.assertRaises(PermissionError):
            aplicar_cambio(cambio, confirmado=False, pedidos=pedidos)
        self.assertEqual(pedidos["PED-001"], "en preparación")
        resultado = aplicar_cambio(cambio, confirmado=True, pedidos=pedidos)
        self.assertEqual(resultado["estado_anterior"], "en preparación")
        self.assertEqual(resultado["estado_actual"], "enviado")
        self.assertEqual(pedidos["PED-001"], "enviado")

    def test_rechaza_herramienta_permiso_y_argumentos_invalidos(self) -> None:
        pedidos = crear_catalogo_pedidos()
        casos = [
            ("cancelar_pedido", PROPUESTA, True, ValueError),
            ("actualizar_estado_pedido", PROPUESTA, False, PermissionError),
            (
                "actualizar_estado_pedido",
                '{"id":"PED-999","estado":"enviado"}',
                True,
                LookupError,
            ),
            (
                "actualizar_estado_pedido",
                '{"id":"PED-001","estado":"cancelado"}',
                True,
                ValidationError,
            ),
            (
                "actualizar_estado_pedido",
                '{"id":"PED-001","estado":"enviado","confirmado":true}',
                True,
                ValidationError,
            ),
        ]
        for nombre, argumentos, permiso, error in casos:
            with self.subTest(argumentos=argumentos), self.assertRaises(error):
                preparar_cambio(
                    nombre,
                    argumentos,
                    permite_escritura=permiso,
                    pedidos=pedidos,
                )
        self.assertEqual(pedidos["PED-001"], "en preparación")

    def test_cli_requiere_confirmacion_exacta(self) -> None:
        comando = [sys.executable, "-m", "labs.pedidos_escritura", PROPUESTA]
        rechazado = subprocess.run(
            comando,
            cwd=PROJECT_ROOT,
            input="sí\n",
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(rechazado.returncode, 0)
        self.assertIn("La operación no fue confirmada", rechazado.stderr)
        self.assertNotIn("estado_actual", rechazado.stdout)

        aprobado = subprocess.run(
            comando,
            cwd=PROJECT_ROOT,
            input="CONFIRMAR PED-001 enviado\n",
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertIn('"estado_actual": "enviado"', aprobado.stdout)


if __name__ == "__main__":
    unittest.main()
