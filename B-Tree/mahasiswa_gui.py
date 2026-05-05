"""
GUI Application untuk CRUD Data Mahasiswa dengan B-Tree
Menggunakan Tkinter
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from mahasiswa import Mahasiswa
from mahasiswa_btree import MahasiswaBTree
import os


class MahasiswaGUI:
    """GUI Application untuk manajemen data mahasiswa dengan B-Tree"""
    
    def __init__(self, root):
        """
        Inisialisasi GUI
        
        Args:
            root: Tkinter root window
        """
        self.root = root
        self.root.title("Sistem Manajemen Data Mahasiswa - B-Tree")
        self.root.geometry("1000x700")
        self.root.configure(bg='#ecf0f1')
        
        # Inisialisasi B-Tree
        self.btree = MahasiswaBTree(m=3)
        
        # Setup GUI components
        self.setup_ui()
        
        # Load data jika ada
        if os.path.exists('database_mhs.json'):
            self.load_data()
    
    def setup_ui(self):
        """Setup komponen UI"""
        # Title
        title_frame = tk.Frame(self.root, bg='#2c3e50', height=80)
        title_frame.pack(fill=tk.X, padx=0, pady=0)
        
        title_label = tk.Label(
            title_frame,
            text="SISTEM MANAJEMEN DATA MAHASISWA",
            font=('Arial', 20, 'bold'),
            bg='#2c3e50',
            fg='white'
        )
        title_label.pack(pady=20)
        
        subtitle_label = tk.Label(
            title_frame,
            text="Menggunakan B-Tree Data Structure",
            font=('Arial', 12),
            bg='#2c3e50',
            fg='#bdc3c7'
        )
        subtitle_label.pack()
        
        # Main container
        main_container = tk.Frame(self.root, bg='#ecf0f1')
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Left Panel - Form Input
        left_panel = tk.Frame(main_container, bg='white', relief=tk.RAISED, borderwidth=2)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Form Title
        form_title = tk.Label(
            left_panel,
            text="FORM DATA MAHASISWA",
            font=('Arial', 14, 'bold'),
            bg='#3498db',
            fg='white',
            pady=10
        )
        form_title.pack(fill=tk.X)
        
        # Form Fields
        form_frame = tk.Frame(left_panel, bg='white', padx=20, pady=20)
        form_frame.pack(fill=tk.BOTH, expand=True)
        
        # NIM
        tk.Label(form_frame, text="NIM:", font=('Arial', 11, 'bold'), bg='white').grid(
            row=0, column=0, sticky='w', pady=10
        )
        self.nim_entry = tk.Entry(form_frame, font=('Arial', 11), width=30)
        self.nim_entry.grid(row=0, column=1, pady=10, padx=10)
        
        # Nama
        tk.Label(form_frame, text="Nama:", font=('Arial', 11, 'bold'), bg='white').grid(
            row=1, column=0, sticky='w', pady=10
        )
        self.nama_entry = tk.Entry(form_frame, font=('Arial', 11), width=30)
        self.nama_entry.grid(row=1, column=1, pady=10, padx=10)
        
        # Prodi
        tk.Label(form_frame, text="Prodi:", font=('Arial', 11, 'bold'), bg='white').grid(
            row=2, column=0, sticky='w', pady=10
        )
        self.prodi_entry = tk.Entry(form_frame, font=('Arial', 11), width=30)
        self.prodi_entry.grid(row=2, column=1, pady=10, padx=10)
        
        # Buttons Frame
        button_frame = tk.Frame(form_frame, bg='white')
        button_frame.grid(row=3, column=0, columnspan=2, pady=20)
        
        # CREATE Button
        create_btn = tk.Button(
            button_frame,
            text="CREATE",
            font=('Arial', 10, 'bold'),
            bg='#27ae60',
            fg='white',
            width=12,
            height=2,
            command=self.create_mahasiswa,
            cursor='hand2'
        )
        create_btn.grid(row=0, column=0, padx=5)
        
        # READ Button
        read_btn = tk.Button(
            button_frame,
            text="READ",
            font=('Arial', 10, 'bold'),
            bg='#3498db',
            fg='white',
            width=12,
            height=2,
            command=self.read_mahasiswa,
            cursor='hand2'
        )
        read_btn.grid(row=0, column=1, padx=5)
        
        # UPDATE Button
        update_btn = tk.Button(
            button_frame,
            text="UPDATE",
            font=('Arial', 10, 'bold'),
            bg='#f39c12',
            fg='white',
            width=12,
            height=2,
            command=self.update_mahasiswa,
            cursor='hand2'
        )
        update_btn.grid(row=1, column=0, padx=5, pady=5)
        
        # DELETE Button
        delete_btn = tk.Button(
            button_frame,
            text="DELETE",
            font=('Arial', 10, 'bold'),
            bg='#e74c3c',
            fg='white',
            width=12,
            height=2,
            command=self.delete_mahasiswa,
            cursor='hand2'
        )
        delete_btn.grid(row=1, column=1, padx=5, pady=5)
        
        # CLEAR Button
        clear_btn = tk.Button(
            button_frame,
            text="CLEAR FORM",
            font=('Arial', 10, 'bold'),
            bg='#95a5a6',
            fg='white',
            width=25,
            height=1,
            command=self.clear_form,
            cursor='hand2'
        )
        clear_btn.grid(row=2, column=0, columnspan=2, padx=5, pady=10)
        
        # Right Panel - Display Data
        right_panel = tk.Frame(main_container, bg='white', relief=tk.RAISED, borderwidth=2)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Display Title
        display_title = tk.Label(
            right_panel,
            text="DAFTAR MAHASISWA",
            font=('Arial', 14, 'bold'),
            bg='#2ecc71',
            fg='white',
            pady=10
        )
        display_title.pack(fill=tk.X)
        
        # Treeview for displaying data
        tree_frame = tk.Frame(right_panel, bg='white')
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Scrollbar
        tree_scroll = tk.Scrollbar(tree_frame)
        tree_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Treeview
        self.tree = ttk.Treeview(
            tree_frame,
            yscrollcommand=tree_scroll.set,
            selectmode='browse'
        )
        self.tree.pack(fill=tk.BOTH, expand=True)
        tree_scroll.config(command=self.tree.yview)
        
        # Define columns
        self.tree['columns'] = ('NIM', 'Nama', 'Prodi')
        self.tree.column('#0', width=0, stretch=tk.NO)
        self.tree.column('NIM', anchor=tk.W, width=120)
        self.tree.column('Nama', anchor=tk.W, width=200)
        self.tree.column('Prodi', anchor=tk.W, width=150)
        
        # Create headings
        self.tree.heading('#0', text='', anchor=tk.W)
        self.tree.heading('NIM', text='NIM', anchor=tk.W)
        self.tree.heading('Nama', text='Nama', anchor=tk.W)
        self.tree.heading('Prodi', text='Prodi', anchor=tk.W)
        
        # Bind double click to populate form
        self.tree.bind('<Double-1>', self.on_tree_select)
        
        # Display buttons
        display_btn_frame = tk.Frame(right_panel, bg='white')
        display_btn_frame.pack(fill=tk.X, padx=10, pady=10)
        
        refresh_btn = tk.Button(
            display_btn_frame,
            text="🔄 REFRESH",
            font=('Arial', 10, 'bold'),
            bg='#9b59b6',
            fg='white',
            width=15,
            command=self.refresh_display,
            cursor='hand2'
        )
        refresh_btn.pack(side=tk.LEFT, padx=5)
        
        show_tree_btn = tk.Button(
            display_btn_frame,
            text="🌳 SHOW TREE",
            font=('Arial', 10, 'bold'),
            bg='#16a085',
            fg='white',
            width=15,
            command=self.show_tree_structure,
            cursor='hand2'
        )
        show_tree_btn.pack(side=tk.LEFT, padx=5)
        
        # Bottom Panel - File Operations
        bottom_panel = tk.Frame(self.root, bg='#34495e', height=60)
        bottom_panel.pack(fill=tk.X, padx=0, pady=0)
        
        file_btn_frame = tk.Frame(bottom_panel, bg='#34495e')
        file_btn_frame.pack(pady=10)
        
        save_btn = tk.Button(
            file_btn_frame,
            text="💾 SAVE TO JSON",
            font=('Arial', 10, 'bold'),
            bg='#27ae60',
            fg='white',
            width=20,
            command=self.save_data,
            cursor='hand2'
        )
        save_btn.pack(side=tk.LEFT, padx=10)
        
        load_btn = tk.Button(
            file_btn_frame,
            text="📁 LOAD FROM JSON",
            font=('Arial', 10, 'bold'),
            bg='#2980b9',
            fg='white',
            width=20,
            command=self.load_data,
            cursor='hand2'
        )
        load_btn.pack(side=tk.LEFT, padx=10)
    
    def create_mahasiswa(self):
        """CREATE - Menambahkan mahasiswa baru"""
        nim = self.nim_entry.get().strip()
        nama = self.nama_entry.get().strip()
        prodi = self.prodi_entry.get().strip()
        
        if not nim or not nama or not prodi:
            messagebox.showwarning("Input Error", "Semua field harus diisi!")
            return
        
        mahasiswa = Mahasiswa(nim, nama, prodi)
        if self.btree.create(mahasiswa):
            messagebox.showinfo("Success", f"Data mahasiswa {nama} berhasil ditambahkan!")
            self.clear_form()
            self.refresh_display()
        else:
            messagebox.showerror("Error", f"NIM {nim} sudah terdaftar!")
    
    def read_mahasiswa(self):
        """READ - Mencari dan menampilkan data mahasiswa"""
        nim = self.nim_entry.get().strip()
        
        if not nim:
            messagebox.showwarning("Input Error", "Masukkan NIM untuk mencari!")
            return
        
        mahasiswa = self.btree.read(nim)
        if mahasiswa:
            # Populate form dengan data yang ditemukan
            self.nama_entry.delete(0, tk.END)
            self.nama_entry.insert(0, mahasiswa.nama)
            self.prodi_entry.delete(0, tk.END)
            self.prodi_entry.insert(0, mahasiswa.prodi)
            
            messagebox.showinfo("Data Ditemukan", str(mahasiswa))
        else:
            messagebox.showwarning("Not Found", f"NIM {nim} tidak ditemukan!")
    
    def update_mahasiswa(self):
        """UPDATE - Memperbarui data mahasiswa"""
        nim = self.nim_entry.get().strip()
        nama = self.nama_entry.get().strip()
        prodi = self.prodi_entry.get().strip()
        
        if not nim:
            messagebox.showwarning("Input Error", "Masukkan NIM untuk update!")
            return
        
        if not nama and not prodi:
            messagebox.showwarning("Input Error", "Masukkan Nama atau Prodi untuk update!")
            return
        
        if self.btree.update(nim, nama if nama else None, prodi if prodi else None):
            messagebox.showinfo("Success", f"Data NIM {nim} berhasil diupdate!")
            self.refresh_display()
        else:
            messagebox.showerror("Error", f"NIM {nim} tidak ditemukan!")
    
    def delete_mahasiswa(self):
        """DELETE - Menghapus data mahasiswa"""
        nim = self.nim_entry.get().strip()
        
        if not nim:
            messagebox.showwarning("Input Error", "Masukkan NIM untuk menghapus!")
            return
        
        # Konfirmasi penghapusan
        confirm = messagebox.askyesno("Konfirmasi", f"Yakin ingin menghapus NIM {nim}?")
        if not confirm:
            return
        
        if self.btree.delete_mahasiswa(nim):
            messagebox.showinfo("Success", f"Data NIM {nim} berhasil dihapus!")
            self.clear_form()
            self.refresh_display()
        else:
            messagebox.showerror("Error", f"NIM {nim} tidak ditemukan!")
    
    def clear_form(self):
        """Membersihkan form input"""
        self.nim_entry.delete(0, tk.END)
        self.nama_entry.delete(0, tk.END)
        self.prodi_entry.delete(0, tk.END)
        self.nim_entry.focus()
    
    def refresh_display(self):
        """Refresh tampilan treeview"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Get all mahasiswa
        all_mhs = self.btree.get_all_mahasiswa()
        
        # Insert to treeview
        for mhs in all_mhs:
            self.tree.insert('', tk.END, values=(mhs.nim, mhs.nama, mhs.prodi))
    
    def on_tree_select(self, event):
        """Handle double click pada treeview"""
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected[0])
            values = item['values']
            
            # Populate form
            self.nim_entry.delete(0, tk.END)
            self.nim_entry.insert(0, values[0])
            self.nama_entry.delete(0, tk.END)
            self.nama_entry.insert(0, values[1])
            self.prodi_entry.delete(0, tk.END)
            self.prodi_entry.insert(0, values[2])
    
    def show_tree_structure(self):
        """Menampilkan struktur B-Tree"""
        # Create new window
        tree_window = tk.Toplevel(self.root)
        tree_window.title("Struktur B-Tree")
        tree_window.geometry("600x500")
        
        # Title
        title = tk.Label(
            tree_window,
            text="STRUKTUR B-TREE",
            font=('Arial', 14, 'bold'),
            bg='#2c3e50',
            fg='white',
            pady=10
        )
        title.pack(fill=tk.X)
        
        # Text widget untuk menampilkan struktur
        text_frame = tk.Frame(tree_window)
        text_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        text_scroll = tk.Scrollbar(text_frame)
        text_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        text_widget = scrolledtext.ScrolledText(
            text_frame,
            font=('Courier', 10),
            yscrollcommand=text_scroll.set
        )
        text_widget.pack(fill=tk.BOTH, expand=True)
        text_scroll.config(command=text_widget.yview)
        
        # Capture tree structure
        import sys
        from io import StringIO
        
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        
        print(f"B-Tree Order: {self.btree.m}")
        print(f"Tinggi Pohon: {self.btree.get_height()}")
        print(f"Total Mahasiswa: {len(self.btree.get_all_mahasiswa())}")
        print("\nStruktur Pohon:")
        print("-" * 50)
        self.btree.print_tree()
        
        output = sys.stdout.getvalue()
        sys.stdout = old_stdout
        
        text_widget.insert(tk.END, output)
        text_widget.config(state=tk.DISABLED)
    
    def save_data(self):
        """Menyimpan data ke JSON"""
        self.btree.save_to_json('database_mhs.json')
        messagebox.showinfo("Success", "Data berhasil disimpan ke database_mhs.json!")
    
    def load_data(self):
        """Memuat data dari JSON"""
        if self.btree.load_from_json('database_mhs.json'):
            self.refresh_display()
            messagebox.showinfo("Success", "Data berhasil dimuat dari database_mhs.json!")
        else:
            messagebox.showwarning("Warning", "File database_mhs.json tidak ditemukan!")


def main():
    """Main function untuk menjalankan aplikasi"""
    root = tk.Tk()
    app = MahasiswaGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
