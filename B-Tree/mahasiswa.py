"""
Class Mahasiswa untuk menyimpan data mahasiswa
"""

class Mahasiswa:
    """Kelas untuk merepresentasikan data mahasiswa"""
    
    def __init__(self, nim, nama, prodi):
        """
        Inisialisasi objek Mahasiswa
        
        Args:
            nim (str): Nomor Induk Mahasiswa
            nama (str): Nama mahasiswa
            prodi (str): Program studi
        """
        self.nim = nim
        self.nama = nama
        self.prodi = prodi
    
    def __repr__(self):
        return f"Mahasiswa(NIM={self.nim}, Nama={self.nama}, Prodi={self.prodi})"
    
    def __str__(self):
        return f"NIM: {self.nim} | Nama: {self.nama} | Prodi: {self.prodi}"
    
    def __lt__(self, other):
        """Operator less than untuk perbandingan"""
        if isinstance(other, Mahasiswa):
            return self.nim < other.nim
        return self.nim < other
    
    def __gt__(self, other):
        """Operator greater than untuk perbandingan"""
        if isinstance(other, Mahasiswa):
            return self.nim > other.nim
        return self.nim > other
    
    def __eq__(self, other):
        """Operator equal untuk perbandingan"""
        if isinstance(other, Mahasiswa):
            return self.nim == other.nim
        return self.nim == other
    
    def __le__(self, other):
        """Operator less than or equal"""
        if isinstance(other, Mahasiswa):
            return self.nim <= other.nim
        return self.nim <= other
    
    def __ge__(self, other):
        """Operator greater than or equal"""
        if isinstance(other, Mahasiswa):
            return self.nim >= other.nim
        return self.nim >= other
    
    def to_dict(self):
        """
        Konversi objek Mahasiswa ke dictionary
        
        Returns:
            dict: Dictionary berisi data mahasiswa
        """
        return {
            'nim': self.nim,
            'nama': self.nama,
            'prodi': self.prodi
        }
    
    @staticmethod
    def from_dict(data):
        """
        Membuat objek Mahasiswa dari dictionary
        
        Args:
            data (dict): Dictionary berisi data mahasiswa
            
        Returns:
            Mahasiswa: Objek Mahasiswa
        """
        return Mahasiswa(data['nim'], data['nama'], data['prodi'])
    
    def update(self, nama=None, prodi=None):
        """
        Update data mahasiswa
        
        Args:
            nama (str): Nama baru (optional)
            prodi (str): Prodi baru (optional)
        """
        if nama is not None:
            self.nama = nama
        if prodi is not None:
            self.prodi = prodi
