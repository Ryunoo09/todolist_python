import json
import os

FILE_NAME = "todolist.json"

# --- Data dummy awal ---
DUMMY_TASKS = [
    {
        "id": 1,
        "judul": "Belajar Python Dasar",
        "deskripsi": "Mempelajari tipe data, list, dan dictionary di Python.",
        "status": "Belum selesai",
        "estimasi": 60
    },
    {
        "id": 2,
        "judul": "Membaca Dokumentasi JSON",
        "deskripsi": "Pelajari cara menggunakan modul json untuk membaca dan menulis file.",
        "status": "Belum selesai",
        "estimasi": 30
    },
    {
        "id": 3,
        "judul": "Mengerjakan mini project CLI",
        "deskripsi": "Membuat aplikasi To-Do List berbasis CLI sederhana.",
        "status": "Belum selesai",
        "estimasi": 90
    }
]

# --- Fungsi bantu ---
def load_tasks():
    """Memuat data tugas dari file JSON, atau membuat file baru dengan data dummy jika belum ada."""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w") as f:
            json.dump(DUMMY_TASKS, f, indent=4)
        return DUMMY_TASKS
    with open(FILE_NAME, "r") as f:
        return json.load(f)

def save_tasks(tasks):
    """Menyimpan data tugas ke file JSON."""
    with open(FILE_NAME, "w") as f:
        json.dump(tasks, f, indent=4)

def tampilkan_tugas(tasks):
    """Menampilkan daftar tugas."""
    if not tasks:
        print("\n📭 Belum ada tugas yang tersimpan.\n")
        return
    print("\n📋 Daftar Tugas:")
    print("="*60)
    for task in tasks:
        print(f"ID: {task['id']}")
        print(f"Judul: {task['judul']}")
        print(f"Deskripsi: {task['deskripsi']}")
        print(f"Status: {task['status']}")
        print(f"Estimasi Waktu: {task['estimasi']} menit")
        print("-"*60)
    print()

def tambah_tugas(tasks):
    """Menambahkan tugas baru ke daftar."""
    judul = input("Masukkan judul tugas: ")
    deskripsi = input("Masukkan deskripsi tugas: ")
    estimasi = input("Masukkan estimasi waktu (menit): ")

    try:
        estimasi = int(estimasi)
    except ValueError:
        print("⚠️ Estimasi harus berupa angka. Tugas tidak disimpan.")
        return

    new_id = max([t["id"] for t in tasks], default=0) + 1
    new_task = {
        "id": new_id,
        "judul": judul,
        "deskripsi": deskripsi,
        "status": "Belum selesai",
        "estimasi": estimasi
    }
    tasks.append(new_task)
    save_tasks(tasks)
    print(f"✅ Tugas '{judul}' berhasil ditambahkan!\n")

def tandai_selesai(tasks):
    """Menandai tugas sebagai selesai berdasarkan ID."""
    try:
        task_id = int(input("Masukkan ID tugas yang ingin ditandai selesai: "))
    except ValueError:
        print("⚠️ ID harus berupa angka.")
        return

    for task in tasks:
        if task["id"] == task_id:
            if task["status"] == "Selesai":
                print("ℹ️ Tugas ini sudah ditandai selesai sebelumnya.")
            else:
                task["status"] = "Selesai"
                save_tasks(tasks)
                print(f"✅ Tugas '{task['judul']}' berhasil ditandai selesai!\n")
            return
    print("❌ Tugas dengan ID tersebut tidak ditemukan.")

def hapus_tugas(tasks):
    """Menghapus tugas berdasarkan ID."""
    try:
        task_id = int(input("Masukkan ID tugas yang ingin dihapus: "))
    except ValueError:
        print("⚠️ ID harus berupa angka.")
        return

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print(f"🗑️ Tugas '{task['judul']}' berhasil dihapus!\n")
            return
    print("❌ Tugas dengan ID tersebut tidak ditemukan.")

def menu():
    """Menampilkan menu utama aplikasi."""
    tasks = load_tasks()

    while True:
        print("=== Aplikasi To-Do List CLI ===")
        print("1. Lihat daftar tugas")
        print("2. Tambah tugas baru")
        print("3. Tandai tugas selesai")
        print("4. Hapus tugas")
        print("5. Keluar")

        pilihan = input("Pilih menu (1-5): ")
        if pilihan == "1":
            tampilkan_tugas(tasks)
        elif pilihan == "2":
            tambah_tugas(tasks)
        elif pilihan == "3":
            tandai_selesai(tasks)
        elif pilihan == "4":
            hapus_tugas(tasks)
        elif pilihan == "5":
            print("👋 Terima kasih telah menggunakan To-Do List CLI.")
            break
        else:
            print("⚠️ Pilihan tidak valid. Coba lagi.\n")

# --- Eksekusi Program ---
if __name__ == "__main__":
    menu()
