from treap import TreapNode, insert_node, inorder_collect
from hash_map import HashMap
from operations import (find_value_by_pos, range_sum, range_max, range_min,
                        range_decompress, range_update, merge_all_ranges)

# Programa principal que lee `entrada.txt`, construye el treap de intervalos
# y procesa consultas, escribiendo el resultado en `salida.txt`.

def main():
    with open("entrada.txt", "r") as f:
        lines = [line.strip() for line in f if line.strip()]

    idx = 0
    N = int(lines[idx]); idx += 1
    root = None
    freq_map = HashMap()
    for _ in range(N):
        v, l, r = map(int, lines[idx].split())
        idx += 1
        node = TreapNode(l, r, v)
        root = insert_node(root, node)
        freq_map.add(v, r - l + 1)

    # `freq_map` mantiene la frecuencia (cantidad de posiciones) por valor
    # mientras construimos el treap inicial.

    Q = int(lines[idx]); idx += 1
    out = []
    # Procesar Q consultas. Cada línea de `lines` contiene una consulta cuyo
    # primer token es la operación; los tokens siguientes son sus parámetros.
    for _ in range(Q):
        # Extraer tokens de la consulta actual
        parts = lines[idx].split()
        op = parts[0]
        idx += 1

        # VALUE pos -> buscar el valor en la posición `pos`
        if op == "VALUE":
            pos = int(parts[1])
            val = find_value_by_pos(root, pos)
            out.append(f"VALUE {pos} = {val}")

        # SUM L R -> suma de valores en el rango [L, R]
        elif op == "SUM":
            L, R = int(parts[1]), int(parts[2])
            out.append(f"SUM {L} {R} = {range_sum(root, L, R)}")

        # UPDATE L R val -> asigna `val` al intervalo [L, R]
        # Actualiza también `freq_map` internamente dentro de la operación.
        elif op == "UPDATE":
            L, R, val = int(parts[1]), int(parts[2]), int(parts[3])
            root = range_update(root, L, R, val, freq_map)
            out.append(f"UPDATE {L} {R} {val} = OK")

        # FREQUENCY val -> consulta cuántas posiciones tienen el valor `val`
        elif op == "FREQUENCY":
            val = int(parts[1])
            out.append(f"FREQUENCY {val} = {freq_map.get(val)}")

        # MAX_RANGE / MIN_RANGE -> máximo/mínimo en el intervalo [L, R]
        elif op == "MAX_RANGE":
            L, R = int(parts[1]), int(parts[2])
            out.append(f"MAX_RANGE {L} {R} = {range_max(root, L, R)}")
        elif op == "MIN_RANGE":
            L, R = int(parts[1]), int(parts[2])
            out.append(f"MIN_RANGE {L} {R} = {range_min(root, L, R)}")

        # DECOMPRESS L R -> devuelve la descompresión (lista de valores) en [L,R]
        elif op == "DECOMPRESS":
            L, R = int(parts[1]), int(parts[2])
            res = []
            # `range_decompress` añade valores (como strings) a `res`
            range_decompress(root, L, R, res)
            out.append(f"DECOMPRESS {L} {R} = " + " ".join(res))

        # COUNT_RANGES -> número de intervalos almacenados actualmente
        elif op == "COUNT_RANGES":
            nodes = []
            inorder_collect(root, nodes)
            out.append(f"COUNT_RANGES = {len(nodes)}")

        # MERGE -> fusiona intervalos adyacentes con el mismo valor y reconstruye
        # el `freq_map` retornado por `merge_all_ranges`.
        elif op == "MERGE":
            root, freq_map = merge_all_ranges(root, freq_map)
            out.append("MERGE = OK")

    with open("salida.txt", "w") as f:
        f.write("\n".join(out))

if __name__ == "__main__":
    main()