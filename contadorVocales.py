# Definimos la función que cuenta las vocales de un texto introducido
def contadorVocales(texto):
    contador = 0 # Creamos la variable que contará las palabras
    vocales = "aeiouAEIOUáéíóúÁÉÍÓÚ" # Definimos vocales mayúsculas y minúsculas    
    
    # Añadimos bucle for que repasa cada caracter del texto para ver si es vocal o no
    for caracter in texto:
        if caracter in vocales:
            contador += 1 
            
    return contador # Devolvemos el resultado a contador

# Hacemos varias pruebas

print("El texto insertado tiene " + str(contadorVocales("Aquí pongo un texto")) + " vocales")
print("El texto insertado tiene " + str(contadorVocales("Aquí pongo otro texto más")) + " vocales")
print("El texto insertado tiene " + str(contadorVocales("Este es un tercer texto de prueba para el script")) + " vocales")

