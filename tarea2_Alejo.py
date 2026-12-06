caudal = 10.0  # Valor inicial de prueba en L/min (fuera del bucle)

for ciclo in range(50):
    print(f"Ciclo {ciclo + 1} - Caudal actual: {caudal:.1f} L/min")
    
    # 1. Parada de seguridad por turbulencia
    if caudal > 25:
        print("VALIDACIÓN: Lote descartado por turbulencia")
        break
    
    # 2. Corrección de bajo caudal
    elif caudal < 12:
        print("Ajuste: Abriendo electroválvula de entrada")
        caudal += 1.5
        
    # 3. Control fino en zona óptima
    elif caudal >= 12 and caudal <= 18:
        print("Ajuste: Caudal de destilación en zona óptima")
        caudal += 0.1
        
    # 4. Corrección de sobreflujo
    else:
        print("Ajuste: Cerrando compuerta por exceso de flujo")
        caudal -= 2.0