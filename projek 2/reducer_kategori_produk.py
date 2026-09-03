#!/usr/bin/env python3
import sys

current_kategori = None
total_jumlah = 0

for line in sys.stdin:
    kategori, jumlah = line.strip().split("\t")
    jumlah = int(jumlah)
    
    if kategori == current_kategori:
        total_jumlah += jumlah
    else:
        if current_kategori:
            print(f"{current_kategori},{total_jumlah}")
        current_kategori = kategori
        total_jumlah = jumlah

if current_kategori:
    print(f"{current_kategori},{total_jumlah}")
    