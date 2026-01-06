Aleacion = ["CM1", "CM2", "CM3", "CMHC", "CM4", "WS170", "CM6", "CMZG"]
ton = float(input("Ingrese ingrese tonelaje: "))
silicio = int(input("Ingrese el porcentaje de silicio (%): "))
carbono = 20
soplo_si = ton * (silicio/100) * 0.60
soplo_C = ton * (carbono/100) * 0.95
soplo_total = soplo_si + soplo_C

print(f"Soplo total: {soplo_total} min")



 