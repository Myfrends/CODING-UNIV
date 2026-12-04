
saldo = 8000000

def tarik_tunai(pin, nominal):
    result = "Gagal"
    global saldo

    if pin == 412261:
        saldo -= nominal

        print("Anda berhasil tarik uang {}".format(nominal))
        print("Sisa saldo {}".format(saldo))

        result = "Sukses"
    else:
        print("PIN Anda salah")

    return result


proses_tarik = tarik_tunai(412261, 3000000)
print(proses_tarik)
