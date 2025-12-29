import requests
import colorama
import re
# Web a analizar
web = "https://www.vulnhub.com/"
# Variable donde se realizada la peticion metodo GET
resultadopeticion = requests.get(web)
# Almacenamos la variable en formato texto
contenido = resultadopeticion.text
# La printiamos para mostrar el resultado en la bash

# Se crea un Patron de busqueda para el Web Scrapping
patron = r"/entry/[\w-]*"
# Aqui hacemos un filtro del patron en formato string
maquinas_repetidas = re.findall(patron, str(contenido))

sin_duplicados = list(set(maquinas_repetidas))

maquinas_final = []

for i in sin_duplicados:
    nombre_maquinas = i.replace("/entry/", "")

    maquinas_final.append(nombre_maquinas)

print(maquinas_final)







