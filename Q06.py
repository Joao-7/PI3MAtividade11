def contar_divisiveis_por_5(n):
    divisiveis_por_5 = 0
    for i in range(1, n + 1):
        if i % 5 == 0:
            divisiveis_por_5 += 1
    return divisiveis_por_5