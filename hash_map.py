# Implementación simple de una tabla hash con encadenamiento (listas enlazadas)
class HashMap:
    def __init__(self, capacity=100003):
        # Capacidad por defecto (un número primo grande ayuda a distribuir claves)
        self.capacity = capacity
        # Tabla: lista de buckets, cada bucket es una lista de tuplas (clave, valor)
        self.table = [[] for _ in range(capacity)]

    def _hash(self, key):
        # Función hash simple: valor absoluto módulo capacidad
        return abs(key) % self.capacity

    def add(self, key, delta):
        # Suma `delta` al valor almacenado en `key`. Si no existe, lo crea.
        h = self._hash(key)
        for i, (k, v) in enumerate(self.table[h]):
            if k == key:
                # Actualizar el valor existente
                self.table[h][i] = (k, v + delta)
                return
        # No existe: añadir nueva entrada
        self.table[h].append((key, delta))

    def get(self, key):
        # Obtiene el valor asociado a `key`, o 0 si no existe
        h = self._hash(key)
        for k, v in self.table[h]:
            if k == key:
                return v
        return 0

    def remove(self, key):
        # Elimina la entrada asociada a `key` si existe
        h = self._hash(key)
        for i, (k, v) in enumerate(self.table[h]):
            if k == key:
                del self.table[h][i]
                return