def pembayaran(saldo, nominal, anggota):
    diskon = 0.15 if anggota else 0.05
    harga_bayar = nominal - (nominal * diskon)
    
    if saldo >= harga_bayar:
        return "Berhasil", harga_bayar, saldo - harga_bayar
    else:
        return "Gagal", harga_bayar, saldo

saldoku = 8000000
harga = 5000000


status, bayar, sisa = pembayaran(saldoku, harga, True)
print(f"Anggota -> {status}, Bayar: {bayar}, Sisa: {sisa}")


status, bayar, sisa = pembayaran(saldoku, harga, False)
print(f"Non-Anggota -> {status}, Bayar: {bayar}, Sisa: {sisa}")