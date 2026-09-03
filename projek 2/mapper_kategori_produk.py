#!/usr/bin/env python3
import sys

for line in sys.stdin:
    parts = line.strip().split(",")
    if len(parts) == 7:
        kategori = parts[4]
        try:
            jumlah = int(parts[5])
            print(f"{kategori}\t{jumlah}")
        except:
            continue
        