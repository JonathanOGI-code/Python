# En esta zona del curso veremos lo que es el primer dia de lo que se puede hacer con los fundamentos con python
# Python es un lenguaje versatil que tiene muchas areas de uso entre ellas para maching learning y data analist que suelen ser las mas conocidas

# Fundamentos basicos de python 

# 1 - Print y Inputs
print("Me encanta estudiar python") # Un print basicamente imprime o muestra algo en la pantalla o en general lo que tu le quieras mostra sin importar el dato
print("python es lo mejor que puede existir")
print("Mi nombre es Jonathan Osiris Gonzalez Ibarra ")

input("Dime tu nombre:") # Un input basicamente hace que la oracion o lo mostrado tenga la capacidad de interactuar con el que vaya a usar el programa generado
input("Dime tu edad:")
input("Dime tu fecha de nacimiento:")


"""Estos suelen ser lo mas basico de lo basico al verse como tipo mostrar en pantalla la informacion que escribiste y decirle a la computadora que
pregunte sobre que informacion obtener, usualmente esta no se guardara a menos que la pongas en una variable y dentro de esa variable usarla en otra
parte del codigo mismo. """

# Si llegas a correr el programa notaras que fuera de mostrarte en la consola todo y  por que no podemos todavia guardarlo en lo que es una variable

# 2 - Tipos de datos

print("Hola") # String  o palabras
print(110)    # int o numeros enteros 
print(11.2)   # Float o valores con decimales
print(1,2,3,4,5,6) # listas o valores en listados
print([1,2,3,4,5]) # Set


# 3 - Strings

"""Los strings es basicamente la posibilidad de escribir caracteres en el programa de diferente manera, esto basicamente el programa lo identifique
como un string, que basicamente son caracteres escritos y tienen diferentes metodologias de uso para que su ubicacion y su forma de escribir sea distinta.

En otras palabras, cualquier cosa que pongas entre comillas Python lo va a leer como texto y lo va a tratar como tipo de dato 'str'.
"""

# 3.1 - Diferentes formas de escribir un string

# Comillas dobles
print("Hola, soy un string con comillas dobles")

# Comillas simples
print('Hola, soy un string con comillas simples')

# Comillas triples para texto en varias lineas
print("""Este es un texto
que ocupa
varias lineas""")

"""Aqui podemos ver que el programa no se limita a solo una linea, si no que podemos usar diferentes maneras
de escribir texto segun lo que necesitemos, por ejemplo si es una frase sencilla, algo mas largo o texto en varias lineas."""


# 3.2 - Secuencias especiales de los strings

print("hola \nmundo \n¿estanbien?") # Genera un espacio abajo de cada string por el salto de linea
print("\tHola") # Tabulea la palabra que este despues de esto
print("\aHola") # Suena un beep (dependiendo de la consola puede que no se note)
print("\\Hola") # solo pone una linea invertida
print("\"Hola\"") # Pone comillas para que no se malinterprete con el string
print("\rHola") # Hace un retorno carro (sobrescribe lo anterior en algunas consolas)
print("\bHola") # Hace un retroceso (borra un caracter hacia atras)
print("\fHola") # Hace un salto de pagina (hoy casi no se usa)

"""
Por ahora todos estos son algunos que pueden ayudarte a fluir mas con el codigo y puedas entenderlo de una mejor manera.
Estas secuencias se llaman caracteres de escape y sirven para darle formato al texto o para mostrar simbolos que de otra forma
Python confundiria con parte del codigo.
"""


# 3.3 - Concatenacion de strings (unir textos)

nombre = "Jonathan"
apellido = "Gonzalez"
segundo_apellido = "Ibarra"

nombre_completo = nombre + " " + apellido + " " + segundo_apellido
print(nombre_completo)

"""La concatenacion es basicamente unir textos, esto nos sirve para juntar nombres, mensajes, frases, etc.
Siempre que uses + entre strings, Python los va a unir en uno solo, pero hay que cuidar los espacios para que no se vea todo pegado."""


# 3.4 - f-strings (forma moderna de trabajar con texto y variables)

edad = 20
mensaje_presentacion = f"Hola, me llamo {nombre} {apellido} {segundo_apellido} y tengo {edad} años."
print(mensaje_presentacion)

"""Los f-strings son una manera mucho mas sencilla y ordenada de mezclar texto con variables.
Solo se pone una f antes de las comillas y dentro de las llaves {} pones la variable que quieras mostrar.
Esto hace que el codigo sea mas legible y facil de mantener, sobre todo cuando hay muchas variables."""


# 3.5 - Longitud de un string y acceso a letras individuales

palabra = "Python"

print(len(palabra))  # Cuenta cuantos caracteres tiene el texto
print(palabra[0])    # Muestra la primera letra (posición 0)
print(palabra[1])    # Muestra la segunda letra
print(palabra[-1])   # Muestra la ultima letra usando indice negativo

"""Aqui entra algo importante y es que los strings tambien tienen posiciones, como si fueran una fila de letras.
Python empieza a contar desde el 0, por eso la primera letra es [0], la segunda [1] y asi sucesivamente.
Con len() podemos saber que tan largo es un texto, lo cual sirve para validaciones o revisiones."""


# 3.6 - Cortes de strings (slicing)

texto = "Programacion en Python"

print(texto[0:11])   # Toma desde la posicion 0 hasta la 10 (la 11 ya no la incluye)
print(texto[13:])    # Toma desde la posicion 13 hasta el final
print(texto[:11])    # Toma desde el inicio hasta la posicion 10

"""Esto se llama slicing y es como recortar partes del texto.
Podemos indicar desde donde y hasta donde queremos obtener una parte del string, sin modificar el original."""


# 3.7 - Metodos importantes de los strings

cadena = "  python es GENIAL  "

print(cadena.upper())      # Convierte todo a mayusculas
print(cadena.lower())      # Convierte todo a minusculas
print(cadena.capitalize()) # Pone la primera letra en mayuscula y el resto en minuscula
print(cadena.strip())      # Quita espacios al inicio y al final
print(cadena.replace("GENIAL", "muy bueno")) # Reemplaza una palabra por otra
print(cadena.count("o"))   # Cuenta cuantas veces aparece la letra "o"

"""
Los strings tienen funciones internas llamadas metodos, que nos ayudan a transformarlos sin tanto esfuerzo.
Esto sirve por ejemplo para normalizar texto (poner todo en minusculas), limpiar espacios, cambiar palabras o 
contar cuantas veces aparece algo en un texto.
"""


# 3.8 - Verificar si un texto esta dentro de un string

frase = "Python es un lenguaje poderoso"

print("Python" in frase)  # Devuelve True si la palabra esta dentro del string
print("Java" in frase)    # Devuelve False si no se encuentra

"""Esta forma de preguntar con 'in' es muy util para buscar palabras dentro de un texto,
por ejemplo para saber si un mensaje contiene cierta palabra clave o si un usuario escribio algo especifico."""


