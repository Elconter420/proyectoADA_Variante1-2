import random

class TreapNode:
    # Campos principales del nodo:
    # - inicio, fin: intervalo cerrado [inicio, fin] que representa este segmento
    # - valor: valor asociado a todos los elementos del intervalo
    # - prior: prioridad aleatoria usada por el treap para mantener equilibrio
    # - left, right: punteros a subárboles izquierdo y derecho
    __slots__ = ('inicio', 'fin', 'valor', 'prior', 'left', 'right')
    def __init__(self, inicio, fin, valor):
        self.inicio = inicio
        self.fin = fin
        self.valor = valor
        # prioridad aleatoria para mantener propiedades de heap en el treap
        self.prior = random.randint(1, 1 << 30)
        self.left = None
        self.right = None

def split(root, key_inicio):
    # Separa el treap en dos: <= key_inicio (izquierda) y > key_inicio (derecha)
    if not root:
        return (None, None)
    if root.inicio <= key_inicio:
        # El nodo actual y su subárbol izquierdo quedan en la parte izquierda
        left, right = split(root.right, key_inicio)
        root.right = left
        return (root, right)
    else:
        # El nodo actual pertenece a la parte derecha
        left, right = split(root.left, key_inicio)
        root.left = right
        return (left, root)

def merge(left, right):
    # Mezcla dos treaps cuyos intervalos son disjuntos en orden (todos los inicios
    # en `left` <= todos los inicios en `right`). Mantiene la propiedad de heap
    # según `prior` para elegir la raíz.
    if not left or not right:
        return left or right
    if left.prior > right.prior:
        left.right = merge(left.right, right)
        return left
    else:
        right.left = merge(left, right.left)
        return right

def insert_node(root, node):
    # Inserta un nodo por su clave `inicio` usando split + merge.
    left, right = split(root, node.inicio)
    return merge(merge(left, node), right)

def erase_node(root, inicio):
    # Borra el nodo cuyo `inicio` es igual al argumento `inicio`.
    # Separamos en tres partes y descartamos la parte del medio.
    left, mid = split(root, inicio - 1)
    mid, right = split(mid, inicio)
    return merge(left, right)

def get_rightmost(root):
    # Devuelve el nodo con mayor `inicio` (extremo derecho del treap)
    if not root:
        return None
    while root.right:
        root = root.right
    return root

def get_leftmost(root):
    # Devuelve el nodo con menor `inicio` (extremo izquierdo del treap)
    if not root:
        return None
    while root.left:
        root = root.left
    return root

def inorder_collect(root, lista):
    # Recorre el treap en-orden y añade nodos a `lista`.
    # Útil para obtener los intervalos ordenados por `inicio`.
    if not root:
        return
    inorder_collect(root.left, lista)
    lista.append(root)
    inorder_collect(root.right, lista)

def build_from_sorted_nodes(nodes):
    # Construye un treap "balanceado" a partir de una lista ordenada de nodos.
    # Nota: no reordena `prior`, por lo que el resultado no es un treap aleatorio
    # perfecto, pero sirve para reconstruir a partir de nodos ya fusionados.
    if not nodes:
        return None
    mid = len(nodes) // 2
    root = nodes[mid]
    root.left = build_from_sorted_nodes(nodes[:mid])
    root.right = build_from_sorted_nodes(nodes[mid+1:])
    return root