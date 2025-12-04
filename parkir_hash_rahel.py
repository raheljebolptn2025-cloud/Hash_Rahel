import hashlib
from datetime import datetime

parked = {}  # penyimpanan data parkir


def hash_plate(plate):
    return hashlib.sha256(plate.encode()).hexdigest()[:12]


def vehicle_in():
    plate = input("Masukkan plat nomor: ").upper().replace(" ", "")
    h = hash_plate(plate)

    if h in parked:
        print(f"[GAGAL] Kendaraan {plate} sudah terparkir.")
    else:
        parked[h] = {
            "plate": plate,
            "time_in": datetime.now()
        }
        print(f"[MASUK] {plate} berhasil dicatat.")
        print(f"Hash ID : {h}")
        print(f"Waktu   : {parked[h]['time_in']}")


def vehicle_out():
    plate = input("Masukkan plat nomor: ").upper().replace(" ", "")
    h = hash_plate(plate)

    if h not in parked:
        print(f"[GAGAL] Kendaraan {plate} tidak ditemukan.")
    else:
        time_in = parked[h]["time_in"]
        time_out = datetime.now()
        duration = (time_out - time_in).seconds // 60

        print(f"[KELUAR] {plate}")
        print(f"Hash ID  : {h}")
        print(f"Masuk    : {time_in}")
        print(f"Keluar   : {time_out}")
        print(f"Lama parkir: {duration} menit")

        parked.pop(h)


def check_vehicle():
    plate = input("Masukkan plat nomor: ").upper().replace(" ", "")
    h = hash_plate(plate)

    if h in parked:
        print(f"[STATUS] {plate} sedang parkir.")
        print(f"Hash ID : {h}")
        print(f"Masuk   : {parked[h]['time_in']}")
    else:
        print(f"[STATUS] {plate} tidak sedang parkir.")


def main():
    while True:
        print("\n=== SISTEM PARKIR HASH ===")
        print("1. Kendaraan Masuk")
        print("2. Kendaraan Keluar")
        print("3. Cek Status Kendaraan")
        print("4. Keluar Program")

        choice = input("Pilih menu: ")

        if choice == "1":
            vehicle_in()
        elif choice == "2":
            vehicle_out()
        elif choice == "3":
            check_vehicle()
        elif choice == "4":
            print("Program selesai.")
            break
        else:
            print("Menu tidak valid!")


if __name__ == "__main__":
    main()
