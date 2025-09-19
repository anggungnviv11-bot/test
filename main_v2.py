# Nama file: auth.py

# Variabel untuk menyimpan data pengguna
users = {}

def register(username, password):
    """Fungsi untuk mendaftarkan pengguna baru."""
    if username in users:
        return "Username sudah terdaftar!"
    users[username] = password
    return "Registrasi berhasil!"

def login(username, password):
    """Fungsi untuk login pengguna."""
    # Cek apakah username ada dan password-nya cocok
    if username in users and users[username] == password:
        return "Login berhasil!"
    return "Login gagal!"