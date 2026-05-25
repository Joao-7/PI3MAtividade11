def contar_digitos(n):
    qtn_digitos = 0
    while n > 0:
        qtn_digitos += 1
        n //= 10
        
    return qtn_digitos