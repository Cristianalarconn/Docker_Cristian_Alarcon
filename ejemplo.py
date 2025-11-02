from datetime import datetime

def dar_mi_mensaje_segun_hora():
    hora_actual = datetime.now().hour
    if hora_actual < 12:
        return "Cristian te dice:Buenos dias"
    elif hora_actual < 18:
        return "Cristian te dice:Buenas tardes"
    else:
        return "Cristian te dice:Buenas noches"

def main():
    print("Primer ejemplo con python y docker saluda, soy Cristian Alarcon")
    nombre = input("¿Cual es tu nombre amigo? ")

    hora = datetime.now().strftime("%H:%M:%S")
    saludo = dar_mi_mensaje_segun_hora()

    print(f"\n{saludo} {nombre}, la hora actual es {hora}.")

if __name__ == "__main__":
    main()
