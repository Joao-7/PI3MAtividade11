def verificar_palindromo(palavra):
    invertida = palavra[::-1]
    if palavra == invertida:
        return True
    else:
        return False
# :(