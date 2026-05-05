"""
Implementasi B-Tree dengan OOP
Modul 5 - ADT B-Tree
"""

class BTreeNode:
    """Kelas untuk merepresentasikan node dalam B-Tree"""
    
    def __init__(self, leaf=False):
        """
        Inisialisasi BTreeNode
        
        Args:
            leaf (bool): True jika node adalah leaf, False jika bukan
        """
        self.leaf = leaf  # True jika node adalah leaf
        self.keys = []    # Menyimpan kunci-kunci dalam node (maksimal m-1)
        self.children = [] # Menyimpan referensi ke anak (maksimal m)
    
    def __repr__(self):
        return f"BTreeNode(keys={self.keys}, leaf={self.leaf})"


class BTree:
    """Kelas utama B-Tree dengan semua operasi standar"""
    
    def __init__(self, m=3):
        """
        Inisialisasi B-Tree
        
        Args:
            m (int): Orde dari B-Tree (jumlah maksimal anak per node)
        """
        self.root = BTreeNode(True)
        self.m = m  # Orde dari B-Tree
        self.min_keys = (m + 1) // 2 - 1  # Minimum kunci per node (kecuali root)
    
    def search(self, k, x=None):
        """
        Mencari kunci k dalam pohon
        
        Args:
            k: Kunci yang dicari
            x: Node tempat pencarian dimulai (default: root)
            
        Returns:
            Tuple (node, index) jika ditemukan, None jika tidak
        """
        if x is None:
            x = self.root
        
        i = 0
        # Cari posisi kunci dalam node
        while i < len(x.keys) and k > x.keys[i]:
            i += 1
        
        # Jika kunci ditemukan
        if i < len(x.keys) and k == x.keys[i]:
            return (x, i)
        # Jika node adalah leaf dan kunci tidak ditemukan
        elif x.leaf:
            return None
        # Rekursif ke anak yang sesuai
        else:
            return self.search(k, x.children[i])
    
    def insert(self, k):
        """
        Menyisipkan kunci k ke dalam B-Tree
        
        Args:
            k: Kunci yang akan disisipkan
        """
        root = self.root
        
        # Jika root penuh, lakukan splitting
        if len(root.keys) == self.m - 1:
            new_node = BTreeNode()
            self.root = new_node
            new_node.children.insert(0, root)
            self._split_child(new_node, 0)
            self._insert_key(new_node, k)
        else:
            self._insert_key(root, k)
    
    def _split_child(self, x, i):
        """
        Memecah anak yang penuh menjadi dua node
        
        Args:
            x: Node parent
            i: Index anak yang akan dipecah
        """
        m = self.m
        y = x.children[i]
        z = BTreeNode(y.leaf)
        
        # Tentukan index median
        mid_idx = (m - 1) // 2
        median = y.keys[mid_idx]
        
        # Bagi kunci
        z.keys = y.keys[mid_idx + 1:]
        y.keys = y.keys[:mid_idx]
        
        # Bagi anak jika bukan leaf
        if not y.leaf:
            z.children = y.children[mid_idx + 1:]
            y.children = y.children[:mid_idx + 1]
        
        # Promosikan median ke parent
        x.keys.insert(i, median)
        x.children.insert(i + 1, z)
    
    def _insert_key(self, x, k):
        """
        Insert kunci k ke dalam node x
        
        Args:
            x: Node target
            k: Kunci yang akan disisipkan
        """
        i = len(x.keys) - 1
        
        if x.leaf:
            # Insert ke leaf node dengan sorting
            x.keys.append(None)
            while i >= 0 and k < x.keys[i]:
                x.keys[i + 1] = x.keys[i]
                i -= 1
            x.keys[i + 1] = k
        else:
            # Cari anak yang tepat
            while i >= 0 and k < x.keys[i]:
                i -= 1
            i += 1
            
            # Jika anak penuh, split terlebih dahulu
            if len(x.children[i].keys) == self.m - 1:
                self._split_child(x, i)
                if k > x.keys[i]:
                    i += 1
            
            self._insert_key(x.children[i], k)
    
    def delete(self, k):
        """
        Menghapus kunci k dari B-Tree
        
        Args:
            k: Kunci yang akan dihapus
        """
        self._delete_recursive(self.root, k)
        
        # Jika root menjadi kosong setelah penggabungan, update root
        if len(self.root.keys) == 0 and not self.root.leaf:
            self.root = self.root.children[0]
    
    def _delete_recursive(self, x, k):
        """
        Fungsi rekursif untuk penghapusan kunci
        
        Args:
            x: Node saat ini
            k: Kunci yang akan dihapus
        """
        t = (self.m + 1) // 2  # Batas minimum kunci
        i = 0
        
        while i < len(x.keys) and k > x.keys[i]:
            i += 1
        
        # Kasus 1: Kunci ditemukan di node x
        if i < len(x.keys) and x.keys[i] == k:
            if x.leaf:
                # Kasus 1a: x adalah leaf, langsung hapus
                x.keys.pop(i)
            else:
                # Kasus 1b: x bukan leaf
                self._delete_internal_node(x, k, i)
        # Kasus 2: Kunci tidak ditemukan di node x
        else:
            if x.leaf:
                print(f"Kunci {k} tidak ditemukan di pohon.")
                return
            
            # Cek apakah anak yang dituju memiliki kunci minimum
            if len(x.children[i].keys) < t:
                self._fill(x, i)
            
            # Setelah filling, index i mungkin berubah
            if i > len(x.keys):
                self._delete_recursive(x.children[i-1], k)
            else:
                self._delete_recursive(x.children[i], k)
    
    def _delete_internal_node(self, x, k, i):
        """
        Menghapus kunci dari internal node
        
        Args:
            x: Node saat ini
            k: Kunci yang akan dihapus
            i: Index kunci dalam node
        """
        t = (self.m + 1) // 2
        
        if i < len(x.children):
            child = x.children[i]
            
            # Cari Predecessor
            if len(child.keys) >= t:
                pred = self._get_predecessor(child)
                x.keys[i] = pred
                self._delete_recursive(child, pred)
            # Cari Successor
            elif i + 1 < len(x.children) and len(x.children[i + 1].keys) >= t:
                sibling = x.children[i + 1]
                succ = self._get_successor(sibling)
                x.keys[i] = succ
                self._delete_recursive(sibling, succ)
            # Merge
            else:
                if i + 1 < len(x.children):
                    self._merge(x, i)
                    self._delete_recursive(child, k)
                else:
                    self._merge(x, i - 1)
                    self._delete_recursive(x.children[i - 1], k)
    
    def _get_predecessor(self, x):
        """Mendapatkan predecessor (nilai terbesar di subtree kiri)"""
        while not x.leaf:
            x = x.children[-1]
        return x.keys[-1]
    
    def _get_successor(self, x):
        """Mendapatkan successor (nilai terkecil di subtree kanan)"""
        while not x.leaf:
            x = x.children[0]
        return x.keys[0]
    
    def _fill(self, x, i):
        """
        Mengisi node anak yang kekurangan kunci
        
        Args:
            x: Node parent
            i: Index anak yang kekurangan kunci
        """
        t = (self.m + 1) // 2
        
        # Pinjam dari tetangga kiri
        if i != 0 and len(x.children[i - 1].keys) >= t:
            self._borrow_from_prev(x, i)
        # Pinjam dari tetangga kanan
        elif i != len(x.keys) and len(x.children[i + 1].keys) >= t:
            self._borrow_from_next(x, i)
        # Merge dengan tetangga
        else:
            if i != len(x.keys):
                self._merge(x, i)
            else:
                self._merge(x, i - 1)
    
    def _borrow_from_prev(self, x, i):
        """Meminjam kunci dari tetangga kiri"""
        child = x.children[i]
        sibling = x.children[i - 1]
        
        child.keys.insert(0, x.keys[i - 1])
        x.keys[i - 1] = sibling.keys.pop(-1)
        
        if not child.leaf:
            child.children.insert(0, sibling.children.pop(-1))
    
    def _borrow_from_next(self, x, i):
        """Meminjam kunci dari tetangga kanan"""
        child = x.children[i]
        sibling = x.children[i + 1]
        
        child.keys.append(x.keys[i])
        x.keys[i] = sibling.keys.pop(0)
        
        if not child.leaf:
            child.children.append(sibling.children.pop(0))
    
    def _merge(self, x, i):
        """
        Menggabungkan dua node anak
        
        Args:
            x: Node parent
            i: Index anak pertama yang akan digabung
        """
        child = x.children[i]
        sibling = x.children[i + 1]
        
        # Tarik kunci dari parent ke tengah
        child.keys.append(x.keys.pop(i))
        
        # Gabungkan semua kunci sibling ke child
        child.keys.extend(sibling.keys)
        
        if not child.leaf:
            child.children.extend(sibling.children)
        
        x.children.pop(i + 1)
    
    def print_tree(self, x=None, level=0):
        """
        Mencetak struktur pohon
        
        Args:
            x: Node yang akan dicetak (default: root)
            level: Level kedalaman node
        """
        if x is None:
            x = self.root
        
        print(f"Level {level} ({len(x.keys)} keys): {x.keys}")
        
        if not x.leaf:
            for child in x.children:
                self.print_tree(child, level + 1)
    
    def traverse(self, x=None):
        """
        Melakukan traversal in-order pada B-Tree
        
        Args:
            x: Node mulai traversal (default: root)
            
        Returns:
            List berisi semua kunci terurut
        """
        if x is None:
            x = self.root
        
        result = []
        i = 0
        
        for i in range(len(x.keys)):
            # Kunjungi anak kiri
            if not x.leaf:
                result.extend(self.traverse(x.children[i]))
            # Tambahkan kunci
            result.append(x.keys[i])
        
        # Kunjungi anak kanan terakhir
        if not x.leaf:
            result.extend(self.traverse(x.children[len(x.keys)]))
        
        return result
    
    def get_height(self, x=None):
        """
        Menghitung tinggi pohon
        
        Args:
            x: Node mulai perhitungan (default: root)
            
        Returns:
            int: Tinggi pohon
        """
        if x is None:
            x = self.root
        
        if x.leaf:
            return 1
        else:
            return 1 + self.get_height(x.children[0])
    
    def is_full(self, node):
        """
        Memeriksa apakah node penuh
        
        Args:
            node: Node yang akan diperiksa
            
        Returns:
            bool: True jika penuh, False jika tidak
        """
        return len(node.keys) == self.m - 1
