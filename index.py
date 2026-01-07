dataSiswa = {
    'Komar':'123',
    'Rudy':'321',
    'Juan':'890'
}

name = input('Masukan nama siswa:')
pas = input('Masukan password:')

if name in dataSiswa and pas == dataSiswa[name]:
    print('Login berhasil')
else:
    print('Login gagal')