import os, sys

TIP = bytes([0x01, 0x60, 0x02, 0x7f, 0x7f, 0x01, 0x7f])
FUNKCIJE = bytes([0x01, 0x00])
IZVOZ = bytes([0x01, 0x06]) + b'saberi' + bytes([0x00, 0x00])


def telo(instrukcije):
    t = bytes([0x00]) + instrukcije + bytes([0x0b])
    return bytes([0x01, len(t)]) + t


def sekcija(broj, sadrzaj):
    return bytes([broj, len(sadrzaj)]) + sadrzaj


def modul(instrukcije):
    return (b'\x00asm' + bytes([0x01, 0x00, 0x00, 0x00]) + sekcija(1, TIP) + sekcija(3, FUNKCIJE)
            + sekcija(7, IZVOZ) + sekcija(10, telo(instrukcije)))


dobar = modul(bytes([0x20, 0x00, 0x20, 0x01, 0x6a]))
los = modul(bytes([0x20, 0x00, 0x6a]))
open('saberi.wasm', 'wb').write(dobar)
open('saberi_los.wasm', 'wb').write(los)
print(f'saberi.wasm: {len(dobar)} B')
print(' '.join(f'{b:02x}' for b in dobar))
