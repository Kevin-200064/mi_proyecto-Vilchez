"""
Modulo de Repositorio - Inventario
Define las interfaces y servicios de acceso a datos
"""

from abc import ABC, abstractmethod
from typing import List, Optional, Dict 
from ..models.producto import Producto, Categoria 

# 1. INTERFAZ DE REPOSITORIO
class IRepositorio(ABC):
    
    @abstractmethod
    def agregar(self, producto: Producto) -> bool:
        pass
    
    @abstractmethod
    def obtener(self, id_producto: int) -> Optional[Producto]:
        pass
    
    @abstractmethod
    def obtener_todos(self) -> List[Producto]:
        pass
    
    @abstractmethod
    def eliminar(self, id_producto: int) -> bool:
        pass
    
# 2. IMPLEMENTACIÓN DE REPOSITORIO (EN MEMORIA)
class RepositorioMemoria(IRepositorio): 
    """
    Implementacion del repositorio en memoria.
    Almacena productos en una lista (diccionario).
    """
    
    def __init__(self):
        self._productos: Dict[int, Producto] = {}
        
    def agregar(self, producto: Producto) -> bool: 
        if producto.id_producto in self._productos:
            raise ValueError(f"El producto con ID {producto.id_producto} ya existe")
        self._productos[producto.id_producto] = producto 
        return True
        
    def obtener(self, id_producto: int) -> Optional[Producto]: 
        return self._productos.get(id_producto)
    
    def obtener_todos(self) -> List[Producto]:
        return list(self._productos.values())
    
    def eliminar(self, id_producto: int) -> bool:
        if id_producto in self._productos:
            del self._productos[id_producto]
            return True
        return False
    
    def obtener_por_categoria(self, categoria: Categoria) -> List[Producto]:
        return [p for p in self._productos.values() if p.categoria == categoria]
    
    
# 3. SERVICIO DE LÓGICA DE NEGOCIO
class Inventario:
    """
    Gestor del inventario de productos.
    Responsable de la logica de negocio.
    """
    
    def __init__(self, repositorio: IRepositorio):
        self.repositorio = repositorio
        
    def agregar_producto(self, nombre: str, descripcion: str, precio: float, cantidad: int, categoria: Categoria) -> Producto:
        producto = Producto(nombre, descripcion, precio, cantidad, categoria)
        self.repositorio.agregar(producto) 
        return producto
    
    def aumentar_stock(self, id_producto: int, cantidad: int) -> bool: 
        producto = self.repositorio.obtener(id_producto)
        if not producto:
            raise ValueError(f"Producto con ID {id_producto} no existe")
        
        producto.actualizar_cantidad(producto.cantidad + cantidad)
        return True
    
    def disminuir_stock(self, id_producto: int, cantidad: int) -> bool:
        producto = self.repositorio.obtener(id_producto)
        if not producto:
            raise ValueError(f"Producto con ID {id_producto} no existe")
        
        if producto.cantidad < cantidad:
             raise ValueError(f"Stock insuficiente. Disponible: {producto.cantidad}. Se requieren: {cantidad}")
             
        producto.actualizar_cantidad(producto.cantidad - cantidad)
        return True
        