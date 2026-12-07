#!/usr/bin/env python3
"""
Pemeriksa LKPS 1.0 LAMGAMA (templat lamgamaversi202601).

Memeriksa aturan logika dan aturan pengisian dari Buku 4 Petunjuk Pengisian
LKPS 1.0 LAMGAMA 2026, Bab II dan Bab VI. Jalankan di komputer sendiri:

    pip install openpyxl
    python cek_lkps_lamgama.py LKPS_Prodi.xlsx

Simpan file di Excel sekali sebelum diperiksa agar hasil rumus tersimpan.
Skrip ini tidak mengubah file Anda.
"""
import re
import sys

try:
    from openpyxl import load_workbook
except ImportError:
    sys.exit("Pasang dulu: pip install openpyxl")

TEMPLATE_VERSION = "lamgamaversi202601"
ERROR_VALUES = {"#DIV/0!", "#VALUE!", "#N/A", "#REF!", "#NAME?", "#NUM!", "#NULL!"}
BAD_MARKS = {"v", "V", "x", "X", "✓", "✔", "-", "N/A", "n/a", "NA"}

problems = []
warnings = []


def err(sheet, cell, msg):
    problems.append(f"[{sheet}] {cell}: {msg}")


def warn(sheet, cell, msg):
    warnings.append(f"[{sheet}] {cell}: {msg}")


def find_sheet(wb, key):
    """Cari sheet berdasarkan nomor (mis. '4.8' tidak cocok dengan '4.8.1')."""
    pattern = re.compile(r"^\s*(sheet\s*|tabel\s*)?" + re.escape(key) + r"(?![\d.])", re.I)
    for ws in wb.worksheets:
        if pattern.match(ws.title):
            return ws
    if key.lower() == "identitas":
        for ws in wb.worksheets:
            if "identitas" in ws.title.lower():
                return ws
    return None


def num(v):
    if v is None or v == "":
        return None
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v).strip().replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return "TEKS"


def row_vals(ws, row, cols):
    return [num(ws[f"{c}{row}"].value) for c in cols]


def check_numeric(ws, row, cols, vals):
    ok = True
    for c, v in zip(cols, vals):
        if v == "TEKS":
            err(ws.title, f"{c}{row}", f"berisi teks '{ws[f'{c}{row}'].value}', harus angka murni")
            ok = False
    return ok


def check_scan(wb):
    """Pemeriksaan umum di semua sheet."""
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for cell in row:
                v = cell.value
                if v is None:
                    continue
                s = str(v).strip()
                if s in ERROR_VALUES:
                    err(ws.title, cell.coordinate, f"nilai galat {s}")
                elif s in BAD_MARKS and cell.row > 5:
                    warn(ws.title, cell.coordinate,
                         f"berisi '{s}'. Kolom √ harus diisi dari dropdown atau dikosongkan")
                elif s.lower().startswith("http://"):
                    warn(ws.title, cell.coordinate, "tautan diawali http://, gunakan https://")
                elif isinstance(v, str) and re.fullmatch(r"\s*\d{1,3}(\.\d{3})+\s*", s):
                    warn(ws.title, cell.coordinate, f"'{s}' tampak memakai titik ribuan; tulis angka murni")
                elif isinstance(v, str) and re.search(r"^\s*Rp", s):
                    warn(ws.title, cell.coordinate, f"'{s}' memakai 'Rp'; tulis angka murni")
                if isinstance(v, float) and v > 1e14:
                    warn(ws.title, cell.coordinate,
                         "angka sangat panjang (NUPTK/nomor SK?) tersimpan sebagai angka; ubah ke format Text")


def check_identitas(wb):
    ws = find_sheet(wb, "identitas")
    if not ws:
        warn("Identitas", "-", "sheet tidak ditemukan")
        return
    ver = ws["C35"].value
    if ver is not None and str(ver).strip() != TEMPLATE_VERSION:
        err(ws.title, "C35", f"kode versi '{ver}', seharusnya '{TEMPLATE_VERSION}'")
    for cell, label in [("E6", "Program Studi"), ("E8", "Program"), ("E10", "Status akreditasi terakhir"),
                        ("E18", "Perguruan Tinggi"), ("P32", "Nama Pengusul")]:
        if not ws[cell].value:
            warn(ws.title, cell, f"{label} belum diisi")


def check_31(wb):
    ws = find_sheet(wb, "3.1")
    if not ws:
        return
    for r in range(6, 9):
        cols = ["C", "D", "E", "F"]
        n, mn, avg, mx = row_vals(ws, r, cols)
        if not check_numeric(ws, r, cols, [n, mn, avg, mx]):
            continue
        if None in (mn, avg, mx):
            continue
        if not (mn <= avg <= mx):
            err(ws.title, f"D{r}:F{r}", f"IPK harus minimum ≤ rata-rata ≤ maksimum ({mn} / {avg} / {mx})")
        if mx > 4:
            err(ws.title, f"F{r}", f"IPK maksimum {mx} melebihi 4,00")


def check_32(wb):
    ws = find_sheet(wb, "3.2")
    if not ws:
        return
    for r in range(6, 9):
        cols = ["C", "D", "E", "F", "G"]
        vals = row_vals(ws, r, cols)
        if not check_numeric(ws, r, cols, vals):
            continue
        c, d, e, f, g = [v or 0 for v in vals]
        if d > c:
            err(ws.title, f"D{r}", f"lulusan terlacak ({d:g}) melebihi jumlah lulusan ({c:g})")
        if any(vals[2:]) and e + f + g != d:
            err(ws.title, f"E{r}:G{r}", f"jumlah WT ({e + f + g:g}) harus sama dengan lulusan terlacak ({d:g})")


def check_percent_rows(wb, key, ranges):
    ws = find_sheet(wb, key)
    if not ws:
        return
    for start, end in ranges:
        for r in range(start, end + 1):
            cols = ["C", "D", "E", "F"]
            vals = row_vals(ws, r, cols)
            if all(v is None for v in vals):
                continue
            if not check_numeric(ws, r, cols, vals):
                continue
            total = sum(v or 0 for v in vals)
            if any(0 < (v or 0) <= 1 for v in vals) and total <= 1.0001:
                err(ws.title, f"C{r}:F{r}", "persentase ditulis 0–1; tulis 0–100 (mis. 85 untuk 85%)")
            elif abs(total - 100) > 0.01:
                err(ws.title, f"C{r}:F{r}", f"jumlah baris {total:g}, harus 100")
            if not ws[f"G{r}"].value:
                warn(ws.title, f"G{r}", "rencana tindak lanjut belum diisi")


def check_masa_studi(wb):
    for key, rows in [("4.8.1", range(6, 11)), ("4.8.2", range(6, 8)),
                      ("4.8.3", range(6, 9)), ("4.8.4", range(6, 10))]:
        ws = find_sheet(wb, key)
        if not ws:
            continue
        for r in rows:
            cols = ["C", "D", "E", "F", "G"]
            vals = row_vals(ws, r, cols)
            if all(v is None for v in vals) or not check_numeric(ws, r, cols, vals):
                continue
            c, d, e, f, g = [v or 0 for v in vals]
            if e + f + g > d:
                err(ws.title, f"E{r}:G{r}", f"lulusan per masa studi ({e + f + g:g}) melebihi jumlah lulusan ({d:g})")
            if d > c:
                err(ws.title, f"D{r}", f"jumlah lulusan ({d:g}) melebihi mahasiswa diterima ({c:g})")


def check_zero_years(wb):
    for key, rows in [("4.8", range(5, 10)), ("4.13", range(5, 11))]:
        ws = find_sheet(wb, key)
        if not ws:
            continue
        for r in rows:
            v = num(ws[f"C{r}"].value)
            if v is None:
                warn(ws.title, f"C{r}", "kosong; isi seluruh tahun")
            elif v == 0:
                warn(ws.title, f"C{r}", "bernilai 0, dapat menimbulkan #DIV/0! pada tahun berikutnya")


def read_people(ws, start_row, name_col="B", id_col="C"):
    people = {}
    for r in range(start_row, ws.max_row + 1):
        name = ws[f"{name_col}{r}"].value
        if not name or str(name).strip() in {"…", "...", "Jumlah", "Total"}:
            continue
        nuptk = ws[f"{id_col}{r}"].value
        people[str(name).strip()] = (r, nuptk)
    return people


def check_dosen(wb):
    ws41, ws42 = find_sheet(wb, "4.1"), find_sheet(wb, "4.2")
    if not ws41:
        return
    d41 = read_people(ws41, 6)
    for name, (r, nuptk) in d41.items():
        if nuptk is None:
            warn(ws41.title, f"C{r}", f"NUPTK {name} kosong")
            continue
        if isinstance(nuptk, (int, float)):
            err(ws41.title, f"C{r}", "NUPTK tersimpan sebagai angka; ubah ke format Text agar digit tidak berubah")
        s = re.sub(r"\D", "", str(nuptk))
        if len(s) != 16:
            warn(ws41.title, f"C{r}", f"NUPTK {name} berisi {len(s)} digit, seharusnya 16")
    if not ws42:
        return
    d42 = read_people(ws42, 7)
    for name in d41:
        if name not in d42:
            err(ws42.title, "B", f"'{name}' ada di 4.1 tetapi tidak ada (atau ejaannya berbeda) di 4.2")
    for name, (r, nuptk) in d42.items():
        if name not in d41:
            warn(ws41.title, "B", f"'{name}' ada di 4.2 tetapi tidak ada di 4.1 (periksa ejaan/gelar)")
        elif d41[name][1] is not None and str(d41[name][1]).strip() != str(nuptk).strip():
            err(ws42.title, f"C{r}", f"NUPTK {name} berbeda dengan sheet 4.1")


def check_56(wb):
    ws = find_sheet(wb, "5.6")
    if not ws:
        return
    for r in range(5, ws.max_row + 1):
        v = ws[f"D{r}"].value
        if v == 0 or (isinstance(v, str) and v.strip() == "0"):
            err(ws.title, f"D{r}", "jumlah sitasi 0 ikut terhitung; kosongkan bila tidak ada sitasi")


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    path = sys.argv[1]
    wb = load_workbook(path, data_only=True)

    check_identitas(wb)
    check_scan(wb)
    check_31(wb)
    check_32(wb)
    check_percent_rows(wb, "3.3", [(6, 10)])
    check_percent_rows(wb, "4.12", [(7, 13), (21, 29)])
    check_masa_studi(wb)
    check_zero_years(wb)
    check_dosen(wb)
    check_56(wb)

    print(f"Pemeriksaan LKPS LAMGAMA: {path}\n")
    if problems:
        print(f"KESALAHAN ({len(problems)}) — wajib diperbaiki:")
        for p in problems:
            print("  ✗", p)
        print()
    if warnings:
        print(f"PERINGATAN ({len(warnings)}) — periksa kembali:")
        for w in warnings:
            print("  !", w)
        print()
    if not problems and not warnings:
        print("Tidak ditemukan masalah. Tetap lakukan daftar periksa Bab VI secara manual,")
        print("terutama memastikan setiap tautan bukti dapat dibuka tanpa login.")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
