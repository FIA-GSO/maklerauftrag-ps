wohnung_fläche = 0

while True:
    print("\n--- Neuer Raum ---")
    raum_name = input("Name des Raums: ")

    raum_fläche = 0

    while True:
        print("\nRechteck im Raum", raum_name)
        länge = float(input("Länge in Metern: "))
        breite = float(input("Breite in Metern: "))

        rechteck_fläche = länge * breite
        print("Fläche dieses Rechtecks:", rechteck_fläche, "m²")

        raum_fläche += rechteck_fläche

        weiter = input("Noch ein Rechteck in diesem Raum? (j/n): ")
        if weiter.lower() != "j":
            break

    print("\nFläche des Raums", raum_name, ":", raum_fläche, "m²")

    wohnung_fläche += raum_fläche

    weiter_raum = input("Noch ein Raum? (j/n): ")
    if weiter_raum.lower() != "j":
        break

print("\n========================================")
print("Gesamtfläche der Wohnung:", wohnung_fläche, "m²")
print("========================================")
    

