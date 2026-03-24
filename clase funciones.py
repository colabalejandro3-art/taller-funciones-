def saludar():
    print("Hola mundo")
saludar() 
#funcion de suma 
def sumar(a, b):
    """suma dos numeros"""
    resultado = a + b 
    return resultado
total = sumar(7, 9)
print(total)

#funcion restar
def restar(a, b):
    """resta dos numeros"""
    resultado = a - b 
    return resultado
total = restar(7, 9)
print(total)

#funcion multiplicacion
def multiplicacion(a, b):
    """multiplica dos numeros"""
    resultado = a * b
    return resultado
total = multiplicacion(7, 9)
print(total)

#funcion divicion
def dividir(a, b):
    """dividir dos numero"""
    resultado = a / b
    return resultado
total = dividir(7, 9)
print(total)

#exponente 
def potencia(base, exponente=4):
    """calcula la potencia, exponente 8 por defecto"""
    return base ** exponente 
print (potencia(12)) 
print(potencia(12,16))

#argumentos
def crear_persona(nombre, edad, ciudad):
    return f"{nombre}, {edad} años, de {ciudad}"
print(crear_persona("ana", 25, "madrid"))
print(crear_persona(edad=30, ciudad="barcelona", nombre="carlos"))

#valor retorno de valor multiple 
def operaciones(a, b):
    suma = a + b 
    resta = a - b 
    multiplicacion = a * b 
    division = a / b if b !=0 else "error"
    return suma, resta, multiplicacion, division
resultados = operaciones(4,0)
print(resultados)

#argumentos variables 
def sumar_todo(*args):
    """suma cualquier cantidad de numeros"""
    total = 0 
    for numero in args:
        total += numero
    return total 
    
    
print(sumar_todo(2, 3, 8))
print(sumar_todo(3, 4, 5, 6))