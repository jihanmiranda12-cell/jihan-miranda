# fungsi
huruf = input("Masukkan Huruf : ")

def linear_search(daftar_data, target):
    panjang_data = len(daftar_data)

    for index in range(panjang_data):
        if daftar_data[index] == target:
            return index

    return "Data Tidak Ada"

antrian = ["A", "B", "C", "D", "E"]
posisi = linear_search(antrian, huruf)

print("Posisi Index ke -", posisi)