#!/usr/bin/env python3
import sys

current_kategori = None
total_penjualan = 0
count_transaksi = 0

for line in sys.stdin:
    parts = line.strip().split("\t")
    kategori = parts[0]
    nilai = int(parts[1])
    count = int(parts[2])
    
    if kategori == current_kategori:
        total_penjualan += nilai
        count_transaksi += count
    else:
        if current_kategori:
            rata_rata = total_penjualan / count_transaksi
            print(f"{current_kategori},{rata_rata:.2f}")
        current_kategori = kategori
        total_penjualan = nilai
        count_transaksi = count

if current_kategori:
    rata_rata = total_penjualan / count_transaksi
    print(f"{current_kategori},{rata_rata:.2f}")