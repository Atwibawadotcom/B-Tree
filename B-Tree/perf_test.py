import random
import time
import matplotlib.pyplot as plt
from btree_implementation import BTree
from binary_tree_implementation import BinarySearchTree


class PerformanceComparison:

    def __init__(self, size=1000, btree_order=5):
        self.size = size
        self.btree_order = btree_order
        self.data = []
        self.samples = []

    # ================= DATA =================
    def generate_data(self):
        self.data = random.sample(range(1, 10000), self.size)
        self.samples = random.sample(self.data, min(100, len(self.data)//10))

    # ================= INSERT =================
    def measure_insert(self):
        btree = BTree(self.btree_order)
        start = time.time()
        for x in self.data:
            btree.insert(x)
        btree_time = time.time() - start

        bst = BinarySearchTree()
        start = time.time()
        try:
            for x in self.data:
                bst.insert(x)
            bst_time = time.time() - start
        except:
            bst_time = float('inf')

        return btree_time, bst_time

    # ================= SEARCH =================
    def measure_search(self):
        btree = BTree(self.btree_order)
        bst = BinarySearchTree()

        for x in self.data:
            btree.insert(x)
            bst.insert(x)

        start = time.time()
        for s in self.samples:
            btree.search(s)
        btree_time = time.time() - start

        start = time.time()
        try:
            for s in self.samples:
                bst.search(s)
            bst_time = time.time() - start
        except:
            bst_time = float('inf')

        return btree_time, bst_time

    # ================= DELETE =================
    def measure_delete(self):
        delete_sample = random.sample(self.data, min(100, len(self.data)//10))

        btree = BTree(self.btree_order)
        bst = BinarySearchTree()

        for x in self.data:
            btree.insert(x)
            bst.insert(x)

        start = time.time()
        for d in delete_sample:
            btree.delete(d)
        btree_time = time.time() - start

        start = time.time()
        try:
            for d in delete_sample:
                bst.delete(d)
            bst_time = time.time() - start
        except:
            bst_time = float('inf')

        return btree_time, bst_time

    # ================= HEIGHT =================
    def measure_height(self):
        btree = BTree(self.btree_order)
        for x in self.data:
            btree.insert(x)

        return btree.get_height(), None  # skip BST height

    # ================= MAIN TEST =================
    def run_comprehensive_test(self):
        print("Generating random data...")
        self.generate_data()

        print("Measuring insert time...")
        insert = self.measure_insert()

        print("Measuring search time...")
        search = self.measure_search()

        print("Measuring delete time...")
        delete = self.measure_delete()

        print("Calculating tree heights...")
        height = self.measure_height()

        return {
            "insert": insert,
            "search": search,
            "delete": delete,
            "height": height
        }

    # ================= VISUAL =================
    def visualize_results(self, results):
        labels = ["Insert", "Search", "Delete"]

        btree_vals = [results["insert"][0], results["search"][0], results["delete"][0]]
        bst_vals = [results["insert"][1], results["search"][1], results["delete"][1]]

        x = range(len(labels))

        plt.figure(figsize=(10,6))
        plt.bar([i-0.2 for i in x], btree_vals, width=0.4, label="B-Tree")
        plt.bar([i+0.2 for i in x], bst_vals, width=0.4, label="BST")

        plt.xticks(x, labels)
        plt.ylabel("Time (seconds)")
        plt.title(f"Perbandingan B-Tree vs BST (n={self.size})")
        plt.legend()
        plt.grid()

        plt.show()

    # ================= ANALISIS =================
    def print_analysis(self, results):
        print("\n===== ANALISIS =====")

        print("\nInsert:")
        print("B-Tree:", results["insert"][0])
        print("BST:", results["insert"][1])

        print("\nSearch:")
        print("B-Tree:", results["search"][0])
        print("BST:", results["search"][1])

        print("\nDelete:")
        print("B-Tree:", results["delete"][0])
        print("BST:", results["delete"][1])

        print("\nHeight:")
        print("B-Tree:", results["height"][0])
        print("BST: skip (untuk menghindari macet)")

        print("\nKESIMPULAN:")
        print("- B-Tree stabil O(log n)")
        print("- BST bisa O(n) jika tidak seimbang")