"""
DEMO SEDERHANA - Quick Test B-Tree
Untuk testing cepat tanpa menu
"""

from btree_implementation import BTree
from mahasiswa import Mahasiswa
from mahasiswa_btree import MahasiswaBTree

def demo_btree_basic():
    """Demo B-Tree dasar"""
    print("\n" + "="*70)
    print("DEMO B-TREE SEDERHANA")
    print("="*70)
    
    # Buat B-Tree
    btree = BTree(m=3)
    
    # Insert data
    data = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 65, 75, 85]
    print(f"\nMemasukkan data: {data}")
    
    for num in data:
        btree.insert(num)
    
    print("\nStruktur B-Tree:")
    btree.print_tree()
    
    print(f"\nTinggi pohon: {btree.get_height()}")
    print(f"Data terurut: {btree.traverse()}")
    
    # Search
    search_key = 40
    result = btree.search(search_key)
    print(f"\nMencari {search_key}: {'Ditemukan' if result else 'Tidak ditemukan'}")
    
    # Delete
    delete_key = 40
    print(f"\nMenghapus {delete_key}...")
    btree.delete(delete_key)
    print("Struktur setelah penghapusan:")
    btree.print_tree()
    print(f"Data terurut: {btree.traverse()}")


def demo_mahasiswa():
    """Demo CRUD Mahasiswa"""
    print("\n" + "="*70)
    print("DEMO CRUD MAHASISWA")
    print("="*70)
    
    # Buat B-Tree untuk mahasiswa
    mhs_tree = MahasiswaBTree(m=3)
    
    # CREATE - Tambah data mahasiswa
    print("\n--- CREATE: Menambah 5 Mahasiswa ---")
    mahasiswa_list = [
        Mahasiswa("12345", "Budi Santoso", "Informatika"),
        Mahasiswa("12346", "Ani Wijaya", "Sistem Informasi"),
        Mahasiswa("12347", "Citra Dewi", "Teknik Komputer"),
        Mahasiswa("12348", "Doni Prasetyo", "Informatika"),
        Mahasiswa("12349", "Eka Putri", "Sistem Informasi")
    ]
    
    for mhs in mahasiswa_list:
        mhs_tree.create(mhs)
    
    # SHOW ALL
    print("\n--- Menampilkan Semua Mahasiswa ---")
    mhs_tree.print_all_mahasiswa()
    
    # READ - Cari mahasiswa
    print("--- READ: Mencari Mahasiswa dengan NIM 12347 ---")
    found = mhs_tree.read("12347")
    if found:
        print(f"Ditemukan: {found}")
    
    # UPDATE - Update data
    print("\n--- UPDATE: Mengubah nama mahasiswa NIM 12347 ---")
    mhs_tree.update("12347", nama="Citra Kusuma Dewi")
    updated = mhs_tree.read("12347")
    print(f"Data setelah update: {updated}")
    
    # DELETE - Hapus data
    print("\n--- DELETE: Menghapus mahasiswa NIM 12348 ---")
    mhs_tree.delete_mahasiswa("12348")
    
    print("\n--- Data Setelah Penghapusan ---")
    mhs_tree.print_all_mahasiswa()
    
    # SHOW TREE STRUCTURE
    print("\n--- Struktur B-Tree ---")
    print(f"Orde: {mhs_tree.m}")
    print(f"Tinggi: {mhs_tree.get_height()}")
    print(f"Total Mahasiswa: {len(mhs_tree.get_all_mahasiswa())}")
    print("\nStruktur Detail:")
    mhs_tree.print_tree()
    
    # SAVE TO JSON
    print("\n--- Menyimpan ke JSON ---")
    mhs_tree.save_to_json('demo_database.json')
    
    # LOAD FROM JSON
    print("\n--- Memuat dari JSON ---")
    new_tree = MahasiswaBTree(m=3)
    new_tree.load_from_json('demo_database.json')
    print("Data berhasil dimuat!")
    new_tree.print_all_mahasiswa()


def demo_splitting_detail():
    """Demo detail proses splitting"""
    print("\n" + "="*70)
    print("DEMO DETAIL PROSES SPLITTING")
    print("="*70)
    
    btree = BTree(m=3)
    
    print("\nOrde B-Tree: 3 (maksimal 2 kunci per node)")
    print("\nStep 1: Insert 10")
    btree.insert(10)
    btree.print_tree()
    
    print("\nStep 2: Insert 20")
    btree.insert(20)
    btree.print_tree()
    print("→ Node: [10, 20] (penuh, tapi belum overflow)")
    
    print("\nStep 3: Insert 30 (menyebabkan splitting!)")
    btree.insert(30)
    btree.print_tree()
    print("→ Median (20) naik menjadi root")
    print("→ Left child: [10]")
    print("→ Right child: [30]")
    print("→ Pohon tumbuh KE ATAS!")
    
    print("\nMelanjutkan insert: 40, 50, 60, 70...")
    for num in [40, 50, 60, 70]:
        print(f"\nInsert {num}:")
        btree.insert(num)
        btree.print_tree()


if __name__ == "__main__":
    print("\n" + "="*70)
    print("PILIH DEMO:")
    print("="*70)
    print("1. Demo B-Tree Dasar")
    print("2. Demo CRUD Mahasiswa")
    print("3. Demo Detail Splitting")
    print("4. Jalankan Semua Demo")
    print("="*70)
    
    choice = input("\nPilihan (1-4): ").strip()
    
    if choice == '1':
        demo_btree_basic()
    elif choice == '2':
        demo_mahasiswa()
    elif choice == '3':
        demo_splitting_detail()
    elif choice == '4':
        demo_btree_basic()
        demo_mahasiswa()
        demo_splitting_detail()
    else:
        print("Pilihan tidak valid!")
    
    print("\n" + "="*70)
    print("Demo selesai!")
    print("="*70 + "\n")
