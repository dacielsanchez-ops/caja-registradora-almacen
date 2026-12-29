import unittest
from caja_registradora import Producto, Catalogo, CajaRegistradora


class TestCajaRegistradora(unittest.TestCase):
    def setUp(self):
        self.catalogo = Catalogo([
            Producto(codigo="A001", nombre="Arroz 1kg", precio=100.0, descuento=10.0),   # Final: 90.0
            Producto(codigo="A002", nombre="Aceite 1L", precio=200.0, descuento=0.0),    # Final: 200.0
            Producto(codigo="A003", nombre="Leche 1L", precio=80.0, descuento=25.0),     # Final: 60.0
        ])
        self.caja = CajaRegistradora(self.catalogo)

    def test_escanear_y_mostrar_subtotal(self):
        self.assertEqual(self.caja.escanear_producto("A001"), 100.0)
        self.assertEqual(self.caja.escanear_producto("A002"), 300.0)
        self.assertEqual(len(self.caja.carrito), 2)
        self.assertEqual(self.caja.obtener_subtotal(), 300.0)

    def test_escanear_codigo_inexistente_lanza_error(self):
        with self.assertRaises(KeyError):
            self.caja.escanear_producto("NO_EXISTE")

    def test_finalizar_compra_aplica_descuentos(self):
        self.caja.escanear_producto("A001")  # 100 -> 90
        self.caja.escanear_producto("A002")  # 200 -> 200
        self.caja.escanear_producto("A003")  # 80  -> 60

        self.assertEqual(self.caja.obtener_subtotal(), 380.0)
        self.assertEqual(self.caja.obtener_descuento_total(), 30.0)
        total = self.caja.finalizar_compra()
        self.assertEqual(total, 350.0)

    def test_calcular_cambio_correcto(self):
        self.caja.escanear_producto("A001")  # 90
        self.caja.escanear_producto("A003")  # 60
        self.caja.finalizar_compra()         # Total: 150

        cambio = self.caja.pagar(200.0)
        self.assertEqual(cambio, 50.0)

    def test_pago_insuficiente_lanza_error(self):
        self.caja.escanear_producto("A002")  # 200
        self.caja.finalizar_compra()
        with self.assertRaises(ValueError):
            self.caja.pagar(150.0)

    def test_no_permite_escanear_despues_de_finalizar(self):
        self.caja.escanear_producto("A001")
        self.caja.finalizar_compra()
        with self.assertRaises(RuntimeError):
            self.caja.escanear_producto("A002")

    def test_no_permite_pagar_sin_finalizar(self):
        self.caja.escanear_producto("A001")
        with self.assertRaises(RuntimeError):
            self.caja.pagar(100.0)

    def test_reiniciar_para_siguiente_cliente(self):
        self.caja.escanear_producto("A001")
        self.caja.finalizar_compra()
        self.caja.reiniciar()

        self.assertEqual(self.caja.obtener_subtotal(), 0.0)
        self.assertEqual(len(self.caja.carrito), 0)
        self.assertFalse(self.caja.compra_finalizada)


if __name__ == "__main__":
    unittest.main()
