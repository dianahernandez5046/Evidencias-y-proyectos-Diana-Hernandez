# mini proyecto 2

# tuve que preguntar a la ia como hacer esto y guiarme poco a poco

compras = [] #aca le pregunte como añadir + de 1 cosa
while True:
    nombre = input("Inserte Producto:")
# se puede poner cualquier producto
    try:
        cantidad = int(input("Inserte Cantidad:"))
        if cantidad <= 0:
            print("ERROR")
            continue
# si la cantidad es 0 se reinicia con el continue
        precio = float(input("Inserte Precio:"))
        if precio <= 0:
            print("ERROR")
            continue
    except ValueError:
        print("ERROR")
        continue
# pedi ayuda a la ia para que me explicara como hacer para que cantidad y precio solo acepten numeros
    compras.append((nombre,cantidad,precio,precio*cantidad))
    añadir = input("Añadir otro producto ¿s/n?: ")
    if añadir == "s":
        continue
    else:
        break
# tambien le pregunte a la ia para que servia float pq se me olvido
# tambien como usar el append
print("=*="*25)
# variables:
IVA = 0.16
subtotal = 0
for nombre in compras:
    subtotal += nombre[3]
iva = subtotal*IVA
total = subtotal + iva

# se supone que aca ya debe imprimir la informacion correctamente:

for nombre in compras:
    print("Producto:",nombre[0],"Cantidad:",nombre[1],"Precio unitario:",nombre[2],"Precio total:",nombre[3])
print("=*="*25)
print("Subtotal:", subtotal)
print(f"Total + IVA: ${total:.2f}")