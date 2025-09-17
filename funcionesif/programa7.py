#programa7
#viridiana torres vega
cantidad=int(input("ingresa la cantidad de articulos:"))
precio=float(input("ingresa el precio por articulo:"))
total=cantidad*precio
if total>500:
    descuento=total*0.20
    total_condescuento=total-descuento
    print("total a pagar con20% de descuento:$",total_condescuento)
else:
    descuento=total*0.10
    total_con_descuento=total-descuento
    print("total a pagar con 10% de descuento:$",total_con_descuento)
    
