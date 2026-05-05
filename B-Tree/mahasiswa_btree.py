"""
B-Tree khusus untuk data Mahasiswa dengan CRUD operations dan JSON persistence
"""

import json
from btree_implementation import BTree, BTreeNode
from mahasiswa import Mahasiswa


class MahasiswaBTreeNode(BTreeNode):
    """Node B-Tree yang menyimpan objek Mahasiswa"""
    
    def __init__(self, leaf=False):
        super().__init__(leaf)
        # keys akan menyimpan NIM (string)
        # data akan menyimpan objek Mahasiswa lengkap
        self.data = []  # Menyimpan objek Mahasiswa
    
    def to_dict(self):
        """Konversi node ke dictionary untuk JSON"""
        return {
            'leaf': self.leaf,
            'keys': self.keys,
            'data': [mhs.to_dict() for mhs in self.data],
            'children': [child.to_dict() for child in self.children] if not self.leaf else []
        }
    
    @staticmethod
    def from_dict(data_dict):
        """Buat node dari dictionary"""
        node = MahasiswaBTreeNode(data_dict['leaf'])
        node.keys = data_dict['keys']
        node.data = [Mahasiswa.from_dict(mhs) for mhs in data_dict['data']]
        if not node.leaf and 'children' in data_dict:
            node.children = [MahasiswaBTreeNode.from_dict(child) for child in data_dict['children']]
        return node


class MahasiswaBTree(BTree):
    """B-Tree khusus untuk mengelola data Mahasiswa"""
    
    def __init__(self, m=3):
        """
        Inisialisasi MahasiswaBTree
        
        Args:
            m (int): Orde dari B-Tree
        """
        self.root = MahasiswaBTreeNode(True)
        self.m = m
        self.min_keys = (m + 1) // 2 - 1
    
    def create(self, mahasiswa):
        """
        CREATE: Menambahkan data mahasiswa baru
        
        Args:
            mahasiswa (Mahasiswa): Objek mahasiswa yang akan ditambahkan
            
        Returns:
            bool: True jika berhasil, False jika NIM sudah ada
        """
        # Cek apakah NIM sudah ada
        if self.read(mahasiswa.nim) is not None:
            print(f"Error: NIM {mahasiswa.nim} sudah terdaftar!")
            return False
        
        self._insert_mahasiswa(mahasiswa)
        print(f"Data mahasiswa {mahasiswa.nama} berhasil ditambahkan!")
        return True
    
    def read(self, nim):
        """
        READ: Mencari data mahasiswa berdasarkan NIM
        
        Args:
            nim (str): NIM yang dicari
            
        Returns:
            Mahasiswa: Objek mahasiswa jika ditemukan, None jika tidak
        """
        result = self._search_mahasiswa(nim)
        if result:
            node, index = result
            return node.data[index]
        return None
    
    def update(self, nim, nama=None, prodi=None):
        """
        UPDATE: Memperbarui data mahasiswa
        
        Args:
            nim (str): NIM mahasiswa yang akan diupdate
            nama (str): Nama baru (optional)
            prodi (str): Prodi baru (optional)
            
        Returns:
            bool: True jika berhasil, False jika tidak ditemukan
        """
        result = self._search_mahasiswa(nim)
        if result:
            node, index = result
            node.data[index].update(nama, prodi)
            print(f"Data mahasiswa NIM {nim} berhasil diupdate!")
            return True
        else:
            print(f"Error: NIM {nim} tidak ditemukan!")
            return False
    
    def delete_mahasiswa(self, nim):
        """
        DELETE: Menghapus data mahasiswa berdasarkan NIM
        
        Args:
            nim (str): NIM mahasiswa yang akan dihapus
            
        Returns:
            bool: True jika berhasil, False jika tidak ditemukan
        """
        result = self._search_mahasiswa(nim)
        if result:
            self._delete_mahasiswa(nim)
            print(f"Data mahasiswa NIM {nim} berhasil dihapus!")
            return True
        else:
            print(f"Error: NIM {nim} tidak ditemukan!")
            return False
    
    def _insert_mahasiswa(self, mahasiswa):
        """Insert objek mahasiswa ke B-Tree"""
        root = self.root
        
        if len(root.keys) == self.m - 1:
            new_node = MahasiswaBTreeNode()
            self.root = new_node
            new_node.children.insert(0, root)
            self._split_child_mahasiswa(new_node, 0)
            self._insert_key_mahasiswa(new_node, mahasiswa)
        else:
            self._insert_key_mahasiswa(root, mahasiswa)
    
    def _split_child_mahasiswa(self, x, i):
        """Split child node untuk mahasiswa tree"""
        m = self.m
        y = x.children[i]
        z = MahasiswaBTreeNode(y.leaf)
        
        mid_idx = (m - 1) // 2
        
        # Bagi kunci dan data
        z.keys = y.keys[mid_idx + 1:]
        z.data = y.data[mid_idx + 1:]
        
        median_key = y.keys[mid_idx]
        median_data = y.data[mid_idx]
        
        y.keys = y.keys[:mid_idx]
        y.data = y.data[:mid_idx]
        
        if not y.leaf:
            z.children = y.children[mid_idx + 1:]
            y.children = y.children[:mid_idx + 1]
        
        x.keys.insert(i, median_key)
        x.data.insert(i, median_data)
        x.children.insert(i + 1, z)
    
    def _insert_key_mahasiswa(self, x, mahasiswa):
        """Insert mahasiswa ke node x"""
        i = len(x.keys) - 1
        
        if x.leaf:
            x.keys.append(None)
            x.data.append(None)
            
            while i >= 0 and mahasiswa.nim < x.keys[i]:
                x.keys[i + 1] = x.keys[i]
                x.data[i + 1] = x.data[i]
                i -= 1
            
            x.keys[i + 1] = mahasiswa.nim
            x.data[i + 1] = mahasiswa
        else:
            while i >= 0 and mahasiswa.nim < x.keys[i]:
                i -= 1
            i += 1
            
            if len(x.children[i].keys) == self.m - 1:
                self._split_child_mahasiswa(x, i)
                if mahasiswa.nim > x.keys[i]:
                    i += 1
            
            self._insert_key_mahasiswa(x.children[i], mahasiswa)
    
    def _search_mahasiswa(self, nim, x=None):
        """Mencari mahasiswa berdasarkan NIM"""
        if x is None:
            x = self.root
        
        i = 0
        while i < len(x.keys) and nim > x.keys[i]:
            i += 1
        
        if i < len(x.keys) and nim == x.keys[i]:
            return (x, i)
        elif x.leaf:
            return None
        else:
            return self._search_mahasiswa(nim, x.children[i])
    
    def _delete_mahasiswa(self, nim):
        """Hapus mahasiswa dari tree"""
        self._delete_recursive_mahasiswa(self.root, nim)
        
        if len(self.root.keys) == 0 and not self.root.leaf:
            self.root = self.root.children[0]
    
    def _delete_recursive_mahasiswa(self, x, nim):
        """Fungsi rekursif untuk delete mahasiswa"""
        t = (self.m + 1) // 2
        i = 0
        
        while i < len(x.keys) and nim > x.keys[i]:
            i += 1
        
        if i < len(x.keys) and x.keys[i] == nim:
            if x.leaf:
                x.keys.pop(i)
                x.data.pop(i)
            else:
                self._delete_internal_node_mahasiswa(x, nim, i)
        else:
            if x.leaf:
                return
            
            if len(x.children[i].keys) < t:
                self._fill_mahasiswa(x, i)
            
            if i > len(x.keys):
                self._delete_recursive_mahasiswa(x.children[i-1], nim)
            else:
                self._delete_recursive_mahasiswa(x.children[i], nim)
    
    def _delete_internal_node_mahasiswa(self, x, nim, i):
        """Delete dari internal node"""
        t = (self.m + 1) // 2
        
        if i < len(x.children):
            child = x.children[i]
            
            if len(child.keys) >= t:
                pred_key, pred_data = self._get_predecessor_mahasiswa(child)
                x.keys[i] = pred_key
                x.data[i] = pred_data
                self._delete_recursive_mahasiswa(child, pred_key)
            elif i + 1 < len(x.children) and len(x.children[i + 1].keys) >= t:
                sibling = x.children[i + 1]
                succ_key, succ_data = self._get_successor_mahasiswa(sibling)
                x.keys[i] = succ_key
                x.data[i] = succ_data
                self._delete_recursive_mahasiswa(sibling, succ_key)
            else:
                if i + 1 < len(x.children):
                    self._merge_mahasiswa(x, i)
                    self._delete_recursive_mahasiswa(child, nim)
                else:
                    self._merge_mahasiswa(x, i - 1)
                    self._delete_recursive_mahasiswa(x.children[i - 1], nim)
    
    def _get_predecessor_mahasiswa(self, x):
        """Get predecessor (key, data)"""
        while not x.leaf:
            x = x.children[-1]
        return (x.keys[-1], x.data[-1])
    
    def _get_successor_mahasiswa(self, x):
        """Get successor (key, data)"""
        while not x.leaf:
            x = x.children[0]
        return (x.keys[0], x.data[0])
    
    def _fill_mahasiswa(self, x, i):
        """Fill node yang kekurangan key"""
        t = (self.m + 1) // 2
        
        if i != 0 and len(x.children[i - 1].keys) >= t:
            self._borrow_from_prev_mahasiswa(x, i)
        elif i != len(x.keys) and len(x.children[i + 1].keys) >= t:
            self._borrow_from_next_mahasiswa(x, i)
        else:
            if i != len(x.keys):
                self._merge_mahasiswa(x, i)
            else:
                self._merge_mahasiswa(x, i - 1)
    
    def _borrow_from_prev_mahasiswa(self, x, i):
        """Pinjam dari tetangga kiri"""
        child = x.children[i]
        sibling = x.children[i - 1]
        
        child.keys.insert(0, x.keys[i - 1])
        child.data.insert(0, x.data[i - 1])
        
        x.keys[i - 1] = sibling.keys.pop(-1)
        x.data[i - 1] = sibling.data.pop(-1)
        
        if not child.leaf:
            child.children.insert(0, sibling.children.pop(-1))
    
    def _borrow_from_next_mahasiswa(self, x, i):
        """Pinjam dari tetangga kanan"""
        child = x.children[i]
        sibling = x.children[i + 1]
        
        child.keys.append(x.keys[i])
        child.data.append(x.data[i])
        
        x.keys[i] = sibling.keys.pop(0)
        x.data[i] = sibling.data.pop(0)
        
        if not child.leaf:
            child.children.append(sibling.children.pop(0))
    
    def _merge_mahasiswa(self, x, i):
        """Merge dua node"""
        child = x.children[i]
        sibling = x.children[i + 1]
        
        child.keys.append(x.keys.pop(i))
        child.data.append(x.data.pop(i))
        
        child.keys.extend(sibling.keys)
        child.data.extend(sibling.data)
        
        if not child.leaf:
            child.children.extend(sibling.children)
        
        x.children.pop(i + 1)
    
    def get_all_mahasiswa(self):
        """
        Mendapatkan semua data mahasiswa terurut berdasarkan NIM
        
        Returns:
            List: List objek Mahasiswa
        """
        result = []
        self._traverse_mahasiswa(self.root, result)
        return result
    
    def _traverse_mahasiswa(self, x, result):
        """Traversal in-order untuk mahasiswa"""
        i = 0
        for i in range(len(x.keys)):
            if not x.leaf:
                self._traverse_mahasiswa(x.children[i], result)
            result.append(x.data[i])
        
        if not x.leaf:
            self._traverse_mahasiswa(x.children[len(x.keys)], result)
    
    def save_to_json(self, filename='database_mhs.json'):
        """
        Menyimpan struktur B-Tree ke file JSON
        
        Args:
            filename (str): Nama file JSON
        """
        tree_data = {
            'm': self.m,
            'root': self.root.to_dict()
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(tree_data, f, indent=2, ensure_ascii=False)
        
        print(f"Data berhasil disimpan ke {filename}")
    
    def load_from_json(self, filename='database_mhs.json'):
        """
        Memuat struktur B-Tree dari file JSON
        
        Args:
            filename (str): Nama file JSON
            
        Returns:
            bool: True jika berhasil, False jika gagal
        """
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                tree_data = json.load(f)
            
            self.m = tree_data['m']
            self.min_keys = (self.m + 1) // 2 - 1
            self.root = MahasiswaBTreeNode.from_dict(tree_data['root'])
            
            print(f"Data berhasil dimuat dari {filename}")
            return True
        except FileNotFoundError:
            print(f"File {filename} tidak ditemukan!")
            return False
        except Exception as e:
            print(f"Error saat memuat data: {e}")
            return False
    
    def print_all_mahasiswa(self):
        """Mencetak semua data mahasiswa"""
        all_mhs = self.get_all_mahasiswa()
        if not all_mhs:
            print("Tidak ada data mahasiswa.")
        else:
            print("\n=== DAFTAR MAHASISWA ===")
            for i, mhs in enumerate(all_mhs, 1):
                print(f"{i}. {mhs}")
            print("========================\n")
