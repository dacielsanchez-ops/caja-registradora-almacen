from dataclasses import dataclass
from typing import Dict, List


@dataclass
class Producto:
    codigo: str
    nombre: str
    precio: float
    descuento: float = 0.0  # Porcentaje de 0 a 100 (ej. 15.0 = 15%)

    def __post_init__(self):
        if self.precio < 0:
            raise ValueError("El precio no puede ser negativo.")
        if not (0 <= self.descuento <= 100):
            raise ValueError("El descuento debe estar entre 0 y 100.")

    def precio_con_descuento(self) -> float:
        return round(self.precio * (1 - self.descuento / 100), 2)


class Catalogo:
    def __init__(self, productos: List[Producto] | None = None):
        self._productos: Dict[str, Producto] = {}
        if productos:
            for p in productos:
                self.agregar_producto(p)

    def agregar_producto(self, producto: Producto) -> None:
        self._productos[producto.codigo] = producto

    def buscar_por_codigo(self, codigo: str) -> Producto:
        if codigo not in self._productos:
            raise KeyError(f"Producto con código '{codigo}' no encontrado.")
        return self._productos[codigo]


class CajaRegistradora:
    def __init__(self, catalogo: Catalogo):
        self.catalogo = catalogo
        self.carrito: List[Producto] = []
        self.compra_finalizada: bool = False
        self.total_final: float = 0.0

    def escanear_producto(self, codigo: str) -> float:
        """Agrega un producto por código y retorna el subtotal acumulado."""
        if self.compra_finalizada:
            raise RuntimeError("La compra ya fue finalizada. Inicie una nueva compra.")
        producto = self.catalogo.buscar_por_codigo(codigo)
        self.carrito.append(producto)
        return self.obtener_subtotal()

    def obtener_subtotal(self) -> float:
        """Retorna la suma de precios sin aplicar descuentos."""
        return round(sum(p.precio for p in self.carrito), 2)

    def obtener_descuento_total(self) -> float:
        """Retorna el monto total descontado."""
        return round(sum(p.precio - p.precio_con_descuento() for p in self.carrito), 2)

    def finalizar_compra(self) -> float:
        """Cierra la lista de productos, aplica descuentos y retorna el total a pagar."""
        if not self.carrito:
            raise RuntimeError("No hay productos escaneados en la compra.")
        self.total_final = round(sum(p.precio_con_descuento() for p in self.carrito), 2)
        self.compra_finalizada = True
        return self.total_final

    def pagar(self, monto_recibido: float) -> float:
        """Recibe el pago del cliente y devuelve el cambio correspondiente."""
        if not self.compra_finalizada:
            raise RuntimeError("Debe finalizar la compra antes de registrar el pago.")
        if monto_recibido < self.total_final:
            raise ValueError(
                f"Pago insuficiente. Total a pagar: {self.total_final:.2f}, recibido: {monto_recibido:.2f}."
            )
        return round(monto_recibido - self.total_final, 2)

    def reiniciar(self) -> None:
        """Prepara la caja para el siguiente cliente."""
        self.carrito.clear()
        self.compra_finalizada = False
        self.total_final = 0.0
        
