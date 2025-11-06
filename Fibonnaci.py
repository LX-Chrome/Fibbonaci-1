def tafelkaart(n):
    print("Tafel van", end="\t")
    for i in range(1, n + 1):
        print(i, end="\t")
    print()  # Nieuwe regel

    for i in range(1, n + 1):
        print(i, end="\t")
        for j in range(1, n + 1):
            print(i * j, end="\t")
        print()  # Nieuwe regel na elke rij


n = int(input("Voer een getal in voor de tafelkaart: "))

tafelkaart(n)
