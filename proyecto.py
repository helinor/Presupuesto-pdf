#proyecto
# comando print()

#print("semana de practica con python")
#print('Helinor, estudiante de python')

# recibir datos del usuario
#Comando input()

#input("Escriba la clave : ")
#input('cual es el mejor lenguaje? : ')

#Almacenando varibales

#proyecto= "Mi primer proyecto con python"
#numero= 10

#print(proyecto)
#print(numero)

#Mezclando conceptos
proyecto= input("Escriba la descripcion del proyecto: ")
Horas_estimadass= input("Escriba las horas estimadas para este proyecto: ")
valor_hora= input("Cual es el valor de la hora trabajada?: ")
plazo_estimado=input("Escriba cuantoo tiempo estima que durara el proyecto: ")

#print(proyecto)
#print(Horas_estimadass)
#print(valor_hora)
#print(plazo_estimado)

#Calculos con python

#print(10+4)
#print(123-23)
#print(5*2)
#print(10/2)

valor_total= int(Horas_estimadass) * int(valor_hora)

print(valor_total)

# Generador de PDF
# 1- crear un pdf
# 2- definir tipo de letra
# 3- Llenar los datos
# 4- Guardar entregable

from fpdf import FPDF

pdf = FPDF()

pdf.add_page()
pdf.set_font("Arial")

pdf.image("Template.png", 0, 0)

pdf.text(115, 145, proyecto)
pdf.text(115, 160, Horas_estimadass)
pdf.text(115, 175, valor_hora)
pdf.text(115, 190, plazo_estimado)
pdf.text(115, 205, str(valor_total))


pdf.output("Presupuesto.pdf")

print("Presupuesto generado con exito")
