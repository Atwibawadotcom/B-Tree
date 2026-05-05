"""
PROGRAM UTAMA - TUGAS PRAKTIKUM MODUL 5 B-TREE (VERSI AMAN)
Implementasi lengkap sesuai instruksi praktikum

Author: Praktikum ADT B-Tree
"""

import sys
import os

# Set recursion limit lebih tinggi
sys.setrecursionlimit(15000)


def print_header():
    """Mencetak header program"""
    print("\n" + "="*70)
    print(" "*15 + "TUGAS PRAKTIKUM MODUL 5 - B-TREE")
    print(" "*15 + "ADT B-Tree Implementation")
    print("="*70 + "\n")


def print_menu():
    """Mencetak menu utama"""
    print("\n" + "="*70)
    print("MENU UTAMA")
    print("="*70)
    print("1. Demonstrasi Dasar B-Tree (Instruksi Praktikum 1-3)")
    print("2. GUI - CRUD Data Mahasiswa (Instruksi Praktikum 4)")
    print("3. Perbandingan Performa B-Tree vs Binary Tree (Tugas 1-2)")
    print("4. Test CRUD Mahasiswa via Console")
    print("5. Test Debug (Cek semua fungsi)")
    print("6. Exit")
    print("="*70)


def demo_basic_btree():
    """Demonstrasi dasar B-Tree sesuai instruksi praktikum 1-3"""
    from btree_implementation import BTree
    
    print("\n" + "="*70)
    print("DEMONSTRASI DASAR B-TREE")
    print("="*70)
    
    # Instruksi 1: Pengamatan Struktur Node
    print("\n--- INSTRUKSI 1: Pengamatan Struktur Node (Multi-way vs Binary) ---")
    btree = BTree(m=3)
    print("Orde B-Tree: 3 (maksimal 2 kunci per node)")
    
    print("\nMemasukkan angka 10, 20...")
    btree.insert(10)
    btree.insert(20)
    print("Struktur pohon:")
    btree.print_tree()
    
    print("\nANALISIS:")
    print("Pada B-Tree, kedua angka 10 dan 20 berada dalam SATU node yang sama.")
    print("Berbeda dengan Binary Tree yang langsung membentuk cabang baru,")
    print("B-Tree mengumpulkan beberapa kunci dalam satu node (multi-way).")
    print("Ini membuat B-Tree lebih efisien untuk operasi disk I/O.")
    
    # Instruksi 2: Visualisasi Pertumbuhan ke Atas (Splitting)
    print("\n\n--- INSTRUKSI 2: Visualisasi Pertumbuhan ke Atas (Splitting) ---")
    print("Memasukkan angka 30 (menyebabkan overflow)...")
    btree.insert(30)
    print("\nStruktur pohon setelah splitting:")
    btree.print_tree()
    
    print("\nANALISIS SPLITTING:")
    print("1. Node [10, 20] penuh, kemudian 30 ditambahkan → overflow")
    print("2. Median (20) dipromosikan ke atas menjadi Root baru")
    print("3. Pohon tumbuh KE ATAS, bukan ke bawah")
    print("4. Hasil: Root=[20], Left Child=[10], Right Child=[30]")
    print("5. Nilai median (20) menjaga keseimbangan: sisi kiri dan kanan proporsional")
    
    # Lanjutkan insert untuk demo lebih kompleks
    print("\n\nMelanjutkan insert data: 40, 50, 60...")
    for num in [40, 50, 60]:
        btree.insert(num)
        print(f"\nSetelah insert {num}:")
        btree.print_tree()
    
    print(f"\nTinggi pohon: {btree.get_height()} level")
    print(f"Data terurut: {btree.traverse()}")
    
    # Instruksi 3: Visualisasi Merging
    print("\n\n--- INSTRUKSI 3: Visualisasi Merging (Penghapusan) ---")
    
    # Buat tree baru untuk demo merging
    btree2 = BTree(m=3)
    data = [10, 20, 30, 40, 50]
    print(f"Membuat B-Tree baru dengan data: {data}")
    for d in data:
        btree2.insert(d)
    
    print("\nStruktur sebelum penghapusan:")
    btree2.print_tree()
    
    print("\nMenghapus angka 40...")
    btree2.delete(40)
    print("Struktur setelah penghapusan:")
    btree2.print_tree()
    
    print("\nANALISIS MERGING:")
    print("1. Saat node kekurangan kunci (underflow), terjadi Borrowing atau Merging")
    print("2. BORROWING: Meminjam kunci dari node tetangga yang memiliki kelebihan")
    print("3. MERGING: Menggabungkan dua node jika tetangga juga minimal")
    print("4. Merging menarik kunci dari parent ke bawah untuk penggabungan")
    print("5. Proses ini mencegah pemborosan memori dan menjaga efisiensi disk storage")
    
    input("\nTekan Enter untuk kembali ke menu...")


def run_gui_mahasiswa():
    """Menjalankan GUI untuk CRUD Mahasiswa"""
    print("\n" + "="*70)
    print("MEMBUKA GUI CRUD DATA MAHASISWA...")
    print("="*70)
    print("\nCatatan: Pastikan tkinter sudah terinstall di sistem Anda")
    print("Jika terjadi error, install dengan: pip install tk\n")
    
    try:
        from mahasiswa_gui import main
        main()
    except ImportError as e:
        print(f"Error: {e}")
        print("Tkinter tidak tersedia. Gunakan menu 4 untuk CRUD via console.")
        input("\nTekan Enter untuk kembali ke menu...")
    except Exception as e:
        print(f"Error saat menjalankan GUI: {e}")
        input("\nTekan Enter untuk kembali ke menu...")


def run_performance_comparison():
    """Menjalankan perbandingan performa B-Tree vs Binary Tree"""
    from perf_test import PerformanceComparison
    
    print("\n" + "="*70)
    print("PERBANDINGAN PERFORMA B-TREE vs BINARY SEARCH TREE")
    print("="*70)
    
    print("\n⚠️  PERINGATAN:")
    print("Data besar (>1000) bisa menyebabkan Binary Tree sangat tinggi")
    print("dan memakan waktu lama atau error recursion limit.\n")
    
    print("Pilih ukuran data untuk testing:")
    print("1. 100 data (sangat cepat, RECOMMENDED)")
    print("2. 500 data (cepat)")
    print("3. 1,000 data (sedang)")
    print("4. 2,000 data (lambat)")
    print("5. Custom")
    
    choice = input("\nPilihan (1-5): ").strip()
    
    data_size_map = {
        '1': 100,
        '2': 500,
        '3': 1000,
        '4': 2000
    }
    
    if choice in data_size_map:
        data_size = data_size_map[choice]
    elif choice == '5':
        try:
            data_size = int(input("Masukkan ukuran data: "))
            if data_size > 5000:
                confirm = input(f"⚠️  {data_size} data sangat besar! Lanjutkan? (y/n): ")
                if confirm.lower() != 'y':
                    print("Dibatalkan.")
                    input("\nTekan Enter untuk kembali ke menu...")
                    return
        except:
            print("Input tidak valid, menggunakan default 100")
            data_size = 100
    else:
        print("Pilihan tidak valid, menggunakan default 100")
        data_size = 100
    
    print(f"\nMenjalankan test dengan {data_size:,} data...")
    print("Mohon tunggu, ini mungkin memakan waktu beberapa detik...\n")
    
    try:
        comparator = PerformanceComparison(size=data_size, btree_order=5)
        results = comparator.run_comprehensive_test()
        comparator.print_analysis(results)
        
        show_graph = input("\nTampilkan grafik perbandingan? (y/n): ").strip().lower()
        if show_graph == 'y':
            try:
                comparator.visualize_results(results)
            except Exception as e:
                print(f"Error menampilkan grafik: {e}")
                print("Pastikan matplotlib terinstall: pip install matplotlib")
    except ImportError:
        print("\nError: matplotlib tidak tersedia.")
        print("Install dengan: pip install matplotlib")
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()
    
    input("\nTekan Enter untuk kembali ke menu...")


def test_crud_console():
    """Test CRUD Mahasiswa via console"""
    from mahasiswa import Mahasiswa
    from mahasiswa_btree import MahasiswaBTree
    
    print("\n" + "="*70)
    print("TEST CRUD DATA MAHASISWA - CONSOLE MODE")
    print("="*70)
    
    btree = MahasiswaBTree(m=3)
    
    # Load data jika ada
    if os.path.exists('database_mhs.json'):
        print("\nMemuat data dari database_mhs.json...")
        btree.load_from_json('database_mhs.json')
    
    while True:
        print("\n" + "-"*70)
        print("MENU CRUD MAHASISWA")
        print("-"*70)
        print("1. CREATE - Tambah Mahasiswa")
        print("2. READ - Cari Mahasiswa")
        print("3. UPDATE - Update Mahasiswa")
        print("4. DELETE - Hapus Mahasiswa")
        print("5. SHOW ALL - Tampilkan Semua Mahasiswa")
        print("6. SHOW TREE - Tampilkan Struktur B-Tree")
        print("7. SAVE - Simpan ke JSON")
        print("8. LOAD - Muat dari JSON")
        print("9. Kembali ke Menu Utama")
        print("-"*70)
        
        choice = input("Pilihan (1-9): ").strip()
        
        if choice == '1':
            # CREATE
            print("\n--- CREATE MAHASISWA ---")
            nim = input("NIM: ").strip()
            nama = input("Nama: ").strip()
            prodi = input("Prodi: ").strip()
            
            if nim and nama and prodi:
                mhs = Mahasiswa(nim, nama, prodi)
                btree.create(mhs)
            else:
                print("Error: Semua field harus diisi!")
        
        elif choice == '2':
            # READ
            print("\n--- READ MAHASISWA ---")
            nim = input("NIM yang dicari: ").strip()
            mhs = btree.read(nim)
            if mhs:
                print(f"\nData ditemukan:")
                print(mhs)
            else:
                print(f"NIM {nim} tidak ditemukan!")
        
        elif choice == '3':
            # UPDATE
            print("\n--- UPDATE MAHASISWA ---")
            nim = input("NIM yang akan diupdate: ").strip()
            nama = input("Nama baru (kosongkan jika tidak diubah): ").strip()
            prodi = input("Prodi baru (kosongkan jika tidak diubah): ").strip()
            
            btree.update(
                nim,
                nama if nama else None,
                prodi if prodi else None
            )
        
        elif choice == '4':
            # DELETE
            print("\n--- DELETE MAHASISWA ---")
            nim = input("NIM yang akan dihapus: ").strip()
            confirm = input(f"Yakin ingin menghapus NIM {nim}? (y/n): ").strip().lower()
            if confirm == 'y':
                btree.delete_mahasiswa(nim)
        
        elif choice == '5':
            # SHOW ALL
            print("\n--- DAFTAR SEMUA MAHASISWA ---")
            btree.print_all_mahasiswa()
        
        elif choice == '6':
            # SHOW TREE
            print("\n--- STRUKTUR B-TREE ---")
            print(f"Orde: {btree.m}")
            print(f"Tinggi: {btree.get_height()}")
            print(f"Total Mahasiswa: {len(btree.get_all_mahasiswa())}")
            print("\nStruktur:")
            btree.print_tree()
        
        elif choice == '7':
            # SAVE
            btree.save_to_json('database_mhs.json')
        
        elif choice == '8':
            # LOAD
            btree.load_from_json('database_mhs.json')
        
        elif choice == '9':
            # Kembali
            break
        
        else:
            print("Pilihan tidak valid!")


def run_debug_test():
    """Menjalankan test debug"""
    print("\n" + "="*70)
    print("MENJALANKAN TEST DEBUG...")
    print("="*70)
    
    try:
        import test_debug
    except Exception as e:
        print(f"Error: {e}")
        print("\nPastikan file test_debug.py ada di folder yang sama.")
    
    input("\nTekan Enter untuk kembali ke menu...")


def main():
    """Fungsi utama program"""
    while True:
        print_header()
        print_menu()
        
        choice = input("Pilih menu (1-6): ").strip()
        
        if choice == '1':
            demo_basic_btree()
        
        elif choice == '2':
            run_gui_mahasiswa()
        
        elif choice == '3':
            run_performance_comparison()
        
        elif choice == '4':
            test_crud_console()
        
        elif choice == '5':
            run_debug_test()
        
        elif choice == '6':
            print("\n" + "="*70)
            print("Terima kasih telah menggunakan program ini!")
            print("="*70 + "\n")
            sys.exit(0)
        
        else:
            print("\nPilihan tidak valid! Silakan pilih 1-6.")
            input("Tekan Enter untuk melanjutkan...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram dihentikan oleh user.")
        sys.exit(0)
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)