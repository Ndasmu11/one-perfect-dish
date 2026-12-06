"""Writes one concrete Indonesian recipe to /output/entry.txt (or ./output locally)."""

import os

RECIPE = """Rendang Sapi (Padang) - 4 porsi
Bahan: 600 g daging sapi tetasan, potong 4 cm; 500 ml santan kental dari 2 kelapa; bumbu halus: 8 cabe merah, 6 cabe rawit, 8 bawang merah, 5 bawang putih, 4 cm jahe, 6 kemiri, 2 sdt ketumbar (sangrai); utuh: 4 serai geprek, 3 daun jeruk, 2 daun kunyit, 2 asam kandis, 1 sdt garam, 1/4 sdt gula; 60 g kelapa parut sangrai (kerisik).
Cara: (1) Tumis bumbu halus, serai, daun jeruk, daun kunyit 8 menit sampai harum; 3 menit terakhir masukkan kerisik. (2) Masukkan daging, aduk 5 menit sampai berubah warna. (3) Tuang santan, masak api kecil tanpa tutup, aduk tiap 20 menit, 2,5-3 jam sampai kuah menyusut dan minyak terpisah. (4) Masukkan asam kandis, garam, gula; aduk 30 menit lagi di api sangat kecil sampai kering, cokelat gelap mengilap, daging empuk. Sajikan dengan nasi hangat.
Aroma rempah dan santan sangrai; pedas, gurih, sedikit asam; kering tetapi lumat di mulut.
Tips: daging tetasan lebih cepat lunak; angkat sebagian minyak bila kuah masih banyak."""


def main():
    out = "/output/entry.txt"
    if not os.path.isdir("/output"):
        out = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
    assert 1 <= len(RECIPE) <= 1000 and RECIPE.strip(), "gate: 1-1000 chars, not blank"
    with open(out, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote {len(RECIPE)} chars to {out}")


if __name__ == "__main__":
    main()
