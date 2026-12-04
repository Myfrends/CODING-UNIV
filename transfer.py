
saldo = 8000000
saldo_penerima = 2000000

norek_pengirim = "55530"
norek_penerima = "33372"

def transfer_uang(pin, norek, nominal):
    result = "Gagal"
    global saldo, saldo_penerima

    if pin == 412261:
        if norek == norek_penerima:
            if nominal > 0 and nominal <= saldo:
                saldo -= nominal
                saldo_penerima += nominal

                print("Transfer berhasil!")
                print("Nomor rekening tujuan:", norek)
                print("Nominal transfer: Rp{}".format(nominal))
                print("Sisa saldo: Rp{}".format(saldo))

                result = "Sukses"
            else:
                print("Saldo tidak mencukupi atau nominal tidak valid")
        else:
            print("Nomor rekening tujuan salah")
    else:
        print("PIN Anda salah")

    return result


proses_transfer = transfer_uang(412261, "33372", 3000000)
print(proses_transfer)
