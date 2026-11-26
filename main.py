"""Entry: ulasan satu baris seekor anjing tentang tukang pos.

Leluconnya: anjing ini menulis ulasan bintang lima untuk tukang pos
Dave seolah-olah Dave-lah yang sedang dinilai kinerjanya, lengkap
dengan statistik kunjungan dan satu celana robek sebagai bukti
sejarah. Lalu kalimat terakhir membalik semuanya: bukan Dave yang
melatih anjing itu, melainkan anjing itu yang sudah melatih Dave,
sampai Dave mengetuk dua kali dan menunggu anggukan dulu. Tukang
posnya berubah jadi bawahan si anjing.
"""

ENTRY = (
    "Five stars for Dave: 214 visits, one torn trouser leg, a biscuit "
    "every Tuesday, and now he knocks twice and waits for my nod, "
    "because I trained him."
)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
