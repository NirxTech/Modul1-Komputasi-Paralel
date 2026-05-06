import matplotlib.pyplot as plt

# 1. Data dari hasil eksekusi terminal terbaru 
thread_counts = [1, 2, 4, 8, 16, 32]
waktu_serial = 4.0710  # Waktu eksekusi ImplementasiSerial.py
waktu_paralel = [6.8100, 2.6629, 1.5887, 1.2754, 1.2745, 1.3109]

# 2. Menghitung Speedup Aktual (Waktu Serial / Waktu Paralel)
speedup_aktual = [waktu_serial / wp for wp in waktu_paralel]

# Speedup Ideal adalah linear (sama dengan jumlah thread)
speedup_ideal = thread_counts

# 3. Membuat Grafik Speedup
plt.figure(figsize=(10, 6))

# Plot garis Aktual dan Ideal
plt.plot(thread_counts, speedup_aktual, 'bo-', label='Speedup Aktual')
plt.plot(thread_counts, speedup_ideal, 'r--', label='Speedup Ideal')

# Pengaturan label dan judul
plt.xlabel('Jumlah Thread / Proses')
plt.ylabel('Speedup')
plt.title('Speedup vs Jumlah Thread (Waktu Serial: 4.0710s)')
plt.legend()
plt.grid(True)

# Simpan dan tampilkan
plt.savefig('grafik_speedup.png')
plt.show()

print("DATA UNTUK TABEL LAPORAN:")
print(f"{'Proses':<8} | {'Waktu':<10} | {'Speedup':<10} | {'Efficiency':<10}")
print("-" * 50)
for i in range(len(thread_counts)):
    efficiency = speedup_aktual[i] / thread_counts[i]
    print(f"{thread_counts[i]:<8} | {waktu_paralel[i]:<10.4f} | {speedup_aktual[i]:<10.4f} | {efficiency:<10.4f}")