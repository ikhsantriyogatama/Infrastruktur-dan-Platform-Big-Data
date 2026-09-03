#!/usr/bin/env python3
import sys

current_kota = None
total_penjualan = 0

for line in sys.stdin:
    kota, nilai = line.strip().split("\t")
    nilai = int(nilai)
    
    if kota == current_kota:
        total_penjualan += nilai
    else:
        if current_kota:
            print(f"{current_kota},{total_penjualan}")
        current_kota = kota
        total_penjualan = nilai

if current_kota:
    print(f"{current_kota},{total_penjualan}")
    