"""
Implementasi Binary Search Tree untuk perbandingan dengan B-Tree
"""

class BinaryNode:
    """Kelas untuk merepresentasikan node dalam Binary Tree"""
    
    def __init__(self, key):
        """
        Inisialisasi BinaryNode
        
        Args:
            key: Nilai kunci node
        """
        self.key = key
        self.left = None
        self.right = None
    
    def __repr__(self):
        return f"BinaryNode(key={self.key})"


class BinarySearchTree:
    """Kelas Binary Search Tree untuk perbandingan performa"""
    
    def __init__(self):
        """Inisialisasi Binary Search Tree"""
        self.root = None
        self.node_count = 0
    
    def insert(self, key):
        """
        Menyisipkan kunci ke dalam BST
        
        Args:
            key: Kunci yang akan disisipkan
        """
        if self.root is None:
            self.root = BinaryNode(key)
            self.node_count = 1
        else:
            self._insert_recursive(self.root, key)
    
    def _insert_recursive(self, node, key):
        """
        Fungsi rekursif untuk insert
        
        Args:
            node: Node saat ini
            key: Kunci yang akan disisipkan
        """
        if key < node.key:
            if node.left is None:
                node.left = BinaryNode(key)
                self.node_count += 1
            else:
                self._insert_recursive(node.left, key)
        elif key > node.key:
            if node.right is None:
                node.right = BinaryNode(key)
                self.node_count += 1
            else:
                self._insert_recursive(node.right, key)
        # Jika key sama, tidak insert (no duplicates)
    
    def search(self, key):
        """
        Mencari kunci dalam BST
        
        Args:
            key: Kunci yang dicari
            
        Returns:
            BinaryNode jika ditemukan, None jika tidak
        """
        return self._search_recursive(self.root, key)
    
    def _search_recursive(self, node, key):
        """
        Fungsi rekursif untuk search
        
        Args:
            node: Node saat ini
            key: Kunci yang dicari
            
        Returns:
            BinaryNode jika ditemukan, None jika tidak
        """
        if node is None or node.key == key:
            return node
        
        if key < node.key:
            return self._search_recursive(node.left, key)
        else:
            return self._search_recursive(node.right, key)
    
    def delete(self, key):
        """
        Menghapus kunci dari BST
        
        Args:
            key: Kunci yang akan dihapus
        """
        self.root = self._delete_recursive(self.root, key)
    
    def _delete_recursive(self, node, key):
        """
        Fungsi rekursif untuk delete
        
        Args:
            node: Node saat ini
            key: Kunci yang akan dihapus
            
        Returns:
            Node setelah penghapusan
        """
        if node is None:
            return node
        
        # Cari node yang akan dihapus
        if key < node.key:
            node.left = self._delete_recursive(node.left, key)
        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)
        else:
            # Node ditemukan
            self.node_count -= 1
            
            # Node dengan 0 atau 1 anak
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            
            # Node dengan 2 anak: cari successor
            successor = self._find_min(node.right)
            node.key = successor.key
            node.right = self._delete_recursive(node.right, successor.key)
            self.node_count += 1  # Kompensasi karena successor dipindah, bukan dihapus
        
        return node
    
    def _find_min(self, node):
        """Mencari node dengan nilai minimum"""
        current = node
        while current.left is not None:
            current = current.left
        return current
    
    def traverse(self):
        """
        Melakukan in-order traversal
        
        Returns:
            List berisi semua kunci terurut
        """
        result = []
        self._inorder_recursive(self.root, result)
        return result
    
    def _inorder_recursive(self, node, result):
        """
        Fungsi rekursif untuk in-order traversal
        
        Args:
            node: Node saat ini
            result: List untuk menyimpan hasil
        """
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.key)
            self._inorder_recursive(node.right, result)
    
    def get_height(self, node=None):
        """
        Menghitung tinggi pohon
        
        Args:
            node: Node mulai perhitungan (default: root)
            
        Returns:
            int: Tinggi pohon
        """
        if node is None:
            node = self.root
        
        if node is None:
            return 0
        
        left_height = self.get_height(node.left)
        right_height = self.get_height(node.right)
        
        return 1 + max(left_height, right_height)
    
    def print_tree(self, node=None, level=0, prefix="Root: "):
        """
        Mencetak struktur pohon
        
        Args:
            node: Node yang akan dicetak
            level: Level kedalaman
            prefix: Prefix untuk tampilan
        """
        if node is None:
            node = self.root
        
        if node is not None:
            print("  " * level + prefix + str(node.key))
            if node.left is not None or node.right is not None:
                if node.left:
                    self.print_tree(node.left, level + 1, "L--- ")
                else:
                    print("  " * (level + 1) + "L--- None")
                
                if node.right:
                    self.print_tree(node.right, level + 1, "R--- ")
                else:
                    print("  " * (level + 1) + "R--- None")
