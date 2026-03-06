def validar_dni(dni):
    """
    Valida un DNI español.
    
    Args:
        dni (str): El DNI a validar (puede incluir guiones o espacios)
    
    Returns:
        bool: True si el DNI es válido, False en caso contrario
    """
    # Letras válidas para DNI
    letras_dni = "TRWAGMYFPDXBNJZSQVHLCKE"
    
    # Limpiar espacios y guiones
    dni = dni.upper().replace("-", "").replace(" ", "")
    
    # Validar formato: 8 dígitos + 1 letra
    if not (len(dni) == 9 and dni[:8].isdigit() and dni[8].isalpha()):
        return False
    
    # Calcular letra correcta
    numero = int(dni[:8])
    letra_esperada = letras_dni[numero % 23]
    
    # Comparar con la letra proporcionada
    return dni[8] == letra_esperada


# Ejemplos de uso
if __name__ == "__main__":
    pruebas = [
        "12345678Z",
        "12345678-Z",
        "12345678 Z",
        "12345678A",  # Letra incorrecta
        "1234567Z",   # Formato incorrecto
    ]
    
    for dni in pruebas:
        resultado = validar_dni(dni)
        print(f"DNI: {dni:15} -> {'✓ Válido' if resultado else '✗ Inválido'}")