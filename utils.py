def konversi_suhu(nilai, dari, ke):
    dari = dari.lower()
    ke = ke.lower()

    # Celsius ke ...
    if dari == "c" and ke == "f":
        return (nilai * 9/5) + 32
    elif dari == "c" and ke == "k":
        return nilai + 273.15

    # Fahrenheit ke ...
    elif dari == "f" and ke == "c":
        return (nilai - 32) * 5/9
    elif dari == "f" and ke == "k":
        return (nilai - 32) * 5/9 + 273.15

    # Kelvin ke ...
    elif dari == "k" and ke == "c":
        return nilai - 273.15
    elif dari == "k" and ke == "f":
        return (nilai - 273.15) * 9/5 + 32

    # Kalau input tidak valid
    else:
        return "Error: satuan tidak dikenali!"
