from treap import (TreapNode, split, merge, insert_node, erase_node,
                   get_rightmost, get_leftmost, inorder_collect, build_from_sorted_nodes)
from hash_map import HashMap

# Operaciones sobre el conjunto de intervalos almacenados en el treap.
# Estas funciones implementan consultas segmentadas (suma, max, min),
# descompresión parcial, actualizaciones de rango y fusión de intervalos.

def find_value_by_pos(root, pos):
    # Busca el valor en la posición `pos` recorriendo el treap por intervalos.
    if not root:
        return None
    if pos < root.inicio:
        return find_value_by_pos(root.left, pos)
    if pos > root.fin:
        return find_value_by_pos(root.right, pos)
    return root.valor

# ---------- Divide y vencer en las siguientes funciones ----------
def range_sum(root, L, R):
    # Suma los valores en el rango [L, R]. Aprovecha que cada nodo representa
    # un intervalo uniforme: contribución = valor * longitud_intersección.
    if not root or root.fin < L or root.inicio > R:
        return 0
    ini = max(root.inicio, L)
    fin = min(root.fin, R)
    contrib = root.valor * (fin - ini + 1)
    return contrib + range_sum(root.left, L, R) + range_sum(root.right, L, R)

def range_max(root, L, R):
    # Máximo en el rango [L, R]. Si el nodo no intersecta, retorna -inf práctico.
    if not root or root.fin < L or root.inicio > R:
        return -10**18
    best = root.valor if (root.inicio <= R and root.fin >= L) else -10**18
    left_max = range_max(root.left, L, R)
    right_max = range_max(root.right, L, R)
    return max(best, left_max, right_max)

def range_min(root, L, R):
    # Mínimo en el rango [L, R]. Si el nodo no intersecta, retorna +inf práctico.
    if not root or root.fin < L or root.inicio > R:
        return 10**18
    best = root.valor if (root.inicio <= R and root.fin >= L) else 10**18
    left_min = range_min(root.left, L, R)
    right_min = range_min(root.right, L, R)
    return min(best, left_min, right_min)

def range_decompress(root, L, R, resultado):
    # Añade a `resultado` los valores en [L, R] en orden (orden por posición),
    # expandiendo cada intervalo uniforme en sus repeticiones (descompresión
    # run-length). Se debe recorrer en-orden (left, node, right) para mantener
    # el orden ascendente por posiciones.
    if not root or root.fin < L or root.inicio > R:
        return
    # primero recorrer subárbol izquierdo
    range_decompress(root.left, L, R, resultado)
    # luego el nodo actual (si intersecta)
    if root.inicio <= R and root.fin >= L:
        ini = max(root.inicio, L)
        fin = min(root.fin, R)
        resultado.extend([str(root.valor)] * (fin - ini + 1))
    # finalmente subárbol derecho
    range_decompress(root.right, L, R, resultado)

def split_range_at(root, pos, freq_map):
    # Asegura que exista un corte en `pos`: si `pos` cae dentro de un nodo,
    # divide ese nodo en dos en `pos` (lado izquierdo termina en pos-1).
    # También actualiza `freq_map` con los cambios de frecuencias.
    if not root:
        return root
    if pos < root.inicio:
        root.left = split_range_at(root.left, pos, freq_map)
        return root
    if pos > root.fin:
        root.right = split_range_at(root.right, pos, freq_map)
        return root
    if pos == root.inicio:
        # Ya hay un corte en `pos`, nada que hacer
        return root
    # Dividir este nodo en dos: [old_inicio, pos-1] y [pos, old_fin]
    old_inicio, old_fin, old_val = root.inicio, root.fin, root.valor
    left_node = TreapNode(old_inicio, pos - 1, old_val)
    right_node = TreapNode(pos, old_fin, old_val)
    # Actualizar frecuencias: restar la longitud antigua y añadir las dos nuevas
    freq_map.add(old_val, - (old_fin - old_inicio + 1))
    freq_map.add(old_val, (pos - old_inicio))
    freq_map.add(old_val, (old_fin - pos + 1))
    left_sub = root.left
    right_sub = root.right
    return merge(merge(left_sub, left_node), merge(right_node, right_sub))

def range_update(root, L, R, new_val, freq_map):
    # Actualiza el rango [L, R] asignando `new_val`.
    # Estrategia:
    # 1) Crear cortes en L y R+1 para que los intervalos queden alineados
    # 2) Separar la parte media y eliminar sus frecuencias de `freq_map`
    # 3) Insertar un nuevo nodo uniforme [L, R] con `new_val` y actualizar frecuencias
    # 4) Intentar fusionar con los intervalos adyacentes si tienen el mismo valor
    root = split_range_at(root, L, freq_map)
    root = split_range_at(root, R + 1, freq_map)
    left, temp = split(root, L - 1)
    mid, right = split(temp, R)
    # Eliminar frecuencias de nodos internos (los que vamos a reemplazar)
    nodes_mid = []
    inorder_collect(mid, nodes_mid)
    for node in nodes_mid:
        freq_map.add(node.valor, - (node.fin - node.inicio + 1))
    # Insertar nuevo nodo uniforme que cubre [L, R]
    new_node = TreapNode(L, R, new_val)
    freq_map.add(new_val, R - L + 1)
    root = merge(merge(left, new_node), right)
    # Fusionar con vecinos adyacentes del mismo valor a izquierda y derecha
    leftmost_right = get_leftmost(right)
    rightmost_left = get_rightmost(left)
    # Si el segmento inmediatamente a la izquierda tiene el mismo valor
    # y termina en L-1, lo fusionamos creando un nodo más grande.
    if rightmost_left and rightmost_left.valor == new_val and rightmost_left.fin == L - 1:
        root = erase_node(root, rightmost_left.inicio)
        root = erase_node(root, L)
        freq_map.add(new_val, - (rightmost_left.fin - rightmost_left.inicio + 1))
        freq_map.add(new_val, - (R - L + 1))
        fused = TreapNode(rightmost_left.inicio, R, new_val)
        freq_map.add(new_val, R - rightmost_left.inicio + 1)
        root = insert_node(root, fused)
        L, R = rightmost_left.inicio, R
    # Si el segmento inmediatamente a la derecha tiene el mismo valor
    # y comienza en R+1, lo fusionamos también.
    if leftmost_right and leftmost_right.valor == new_val and leftmost_right.inicio == R + 1:
        root = erase_node(root, leftmost_right.inicio)
        root = erase_node(root, L)
        freq_map.add(new_val, - (leftmost_right.fin - leftmost_right.inicio + 1))
        freq_map.add(new_val, - (R - L + 1))
        fused = TreapNode(L, leftmost_right.fin, new_val)
        freq_map.add(new_val, leftmost_right.fin - L + 1)
        root = insert_node(root, fused)
    return root

def merge_all_ranges(root, freq_map):
    # Recorre todos los intervalos en orden, fusiona segmentos contiguos con el
    # mismo `valor` y reconstruye un treap a partir de los nodos resultantes.
    nodes = []
    inorder_collect(root, nodes)
    if not nodes:
        return None, HashMap()
    merged = []
    current = nodes[0]
    for node in nodes[1:]:
        if current.valor == node.valor and current.fin + 1 == node.inicio:
            # Se pueden fusionar: expandir el `current` para cubrir ambos
            current = TreapNode(current.inicio, node.fin, current.valor)
        else:
            merged.append(current)
            current = node
    merged.append(current)
    # Reconstruir un HashMap de frecuencias a partir de los nodos fusionados
    new_freq = HashMap()
    for node in merged:
        new_freq.add(node.valor, node.fin - node.inicio + 1)
    # Construir un treap (balanceado) desde la lista ordenada de nodos
    new_root = build_from_sorted_nodes(merged)
    return new_root, new_freq