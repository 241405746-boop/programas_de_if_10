#programa8
#viridiana torres vega
dias_travajados=int(input("ingrese los dias trabajados en la semana:"))
sueldo_diario=float(input("ingrese su sueldo diario:"))
extra=input("trabajo dias extras(si/no):")
if extra.lower()=="si":
    sueldo_semanal=  sueldo_diario
    print("su eldo regulares:$",sueldo_semanal)