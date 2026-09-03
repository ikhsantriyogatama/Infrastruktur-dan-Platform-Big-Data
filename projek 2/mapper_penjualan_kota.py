#!/usr/bin/env python3
import sys

for line in sys.stdin:
    parts = line.strip().split(",")
    if len(parts) == 7:
        kota = parts[2]
        try:
            jumlah = int(parts[5])
            harga = int(parts[6])
            total = jumlah * harga
            print(f"{kota}\t{total}")
        except:
            continue
        