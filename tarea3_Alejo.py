# --- MAPEO DE REGISTROS MODBUS TUF-2000M - CONSULTA SEGURA ---

modbus_tuf = {
    "0x01": {
        "register_name": "Caudal Instantáneo",
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding"
    },
    "0x03": {
        "register_name": "Velocidad del Fluido",
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input"
    },
    "0x09": {
        "register_name": "Totalizador Positivo",
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding"
    }
}

def consultar_registro_modbus(diccionario, direccion_hex):
    print(f"\n[+] Consultando dirección de memoria Modbus: {direccion_hex}")
    # Uso seguro del método .get() para evitar KeyError
    registro = diccionario.get(direccion_hex)
    
    if registro is not None:
        print(f"    Status: Registro localizado con éxito.")
        print(f"    - Variable:      {registro.get('register_name')}")
        print(f"    - Unidad:        {registro.get('unit')}")
        print(f"    - Multiplicador: {registro.get('multiplier')}")
        print(f"    - Tipo Modbus:   {registro.get('modbus_type')}")
    else:
        print(f"⚠️  ALERTA DE SEGURIDAD: La dirección {direccion_hex} no existe en el mapa de memoria.")
        print("    Excepción KeyError tratada preventivamente mediante el método .get().")

# --- PRUEBAS DE EJECUCIÓN ---
# Consultas exitosas
consultar_registro_modbus(modbus_tuf, "0x01")
consultar_registro_modbus(modbus_tuf, "0x03")
consultar_registro_modbus(modbus_tuf, "0x09")

# Consulta errónea controlada (Dirección inexistente)
consultar_registro_modbus(modbus_tuf, "0x05")