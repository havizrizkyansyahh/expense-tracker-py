import csv
import os

FILENAME = "list_pengeluaran_pribadi.csv"
HEADER = ["txid", "nama_transaksi", "biaya"]

my_expenses = []

def main_program():
    data_from_csv = load_from_csv()
    my_expenses.extend(data_from_csv)
    while True:
        print("===PENCATATAN PENGELUARAN PRIBADI===")
        print("1. Tambah Pengeluaran")
        print("2. Lihat Semua Pengeluaran")
        print("3. Lihat Total Pengeluaran")
        print("4. Simpan data pengeluaran ke CSV")
        print("5. Keluar")
        menu = input("Pilih menu(1-5): ")

        if menu == '1':
            print("===Masukkan nama transaksi dan biaya transaksi tersebut===")
            while True:
                add_expense()
                inputAgain = input("Tambah transaksi lagi? (y/n): ").lower()
                if inputAgain == 'n':
                    break
                elif inputAgain != 'y':
                    print("Pilihan tidak valid!")
        elif menu == '2':
            print("===LIST PENGELUARAN PRIBADI===")
            show_all_expenses()
        elif menu == '3':
            print("===TOTAL PENGELUARAN PRIBADI===")
            print(format_rupiah(calculate_total_expenses()))
        elif menu == '4':
            if my_expenses != []:
                save_to_CSV = input("Apakah anda ingin menyimpan data ini ke CSV? ").lower()
                if save_to_CSV == 'y':
                    save_to_csv(my_expenses)
        elif menu == '5':
            print("Terima kasih telah menggunakan program ini!")
            break
        else:
            print("Angka yang anda masukkan tidak valid!")
            continue

def format_rupiah(nominal):
    nominal_int = int(nominal)
    format_koma = f"{nominal_int:,}"

    return f"Rp{format_koma}"

def add_expense():
    expense = {}
    txnumber = len(my_expenses) + 1
    prefix = "transaksi"
    txid = f"{prefix}{txnumber}"

    expense["txid"] = txid
    expense["nama_transaksi"] = input("Nama transaksi: ")
    try:
        expense["biaya"] = int(input("biaya yang dikeluarkan: "))
    except ValueError:
        expense["biaya"] = -1

    if expense["nama_transaksi"].strip() == "":
        print("Tidak boleh kosong!")
    elif expense["biaya"] <= 0:
        print("Tidak boleh kosong dan bilangan negative!")
    else:
        my_expenses.append(expense)

def calculate_total_expenses():
    total_expenses = 0
    for expense in my_expenses:
        total_expenses += expense["biaya"]
    return total_expenses

def show_all_expenses():
    for expense in my_expenses:
        print(f"{expense['nama_transaksi']} \n{format_rupiah(expense['biaya'])} \n")

def save_to_csv(my_expenses):
    try:
        with open(FILENAME, mode='w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=HEADER)
            writer.writeheader()
            writer.writerows(my_expenses)
        print("Data berhasil disimpan ke CSV!")
    except Exception as e:
        print(f"Gagal menyimpan: {e}")

def load_from_csv():
    temp_list = []

    if not os.path.exists(FILENAME):
        return []

    try:
        with open(FILENAME, mode='r', newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                row["biaya"] = int(row["biaya"])
                temp_list.append(row)
        print(f"Berhasil memuat {len(temp_list)} data dari file.")
        return temp_list
    except:
        print("Gagal membaca file, memulai dengan data kosong.")
        return []

main_program()