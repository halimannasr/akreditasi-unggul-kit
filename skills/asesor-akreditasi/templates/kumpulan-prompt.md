# Kumpulan Prompt Akreditasi

Prompt ini bisa dipakai dengan Claude (dengan atau tanpa skill `asesor-akreditasi`). Ganti bagian dalam kurung siku. **Anonimkan data pribadi sebelum mengunggah.**

## 1. Mengubah instrumen menjadi matriks kerja

```
Ini instrumen akreditasi [nama dan versi, mis. IAPS 5.1 Sarjana / instrumen LAMDIK].
Ubah menjadi tabel kerja dengan kolom: No butir, kriteria, indikator, syarat perlu
(ya/tidak), deskriptor skor tertinggi, dokumen bukti yang biasanya diminta asesor.
Jangan menambah butir yang tidak ada di dokumen.
```

## 2. Gap analysis satu kriteria

```
Berperanlah sebagai asesor [BAN-PT/LAM ...]. Ini butir-butir kriteria [K..] dari
instrumen resmi [tempel] dan daftar dokumen yang kami punya [tempel daftar file].
Nilai setiap butir: Kuat/Cukup/Lemah/Tidak ada, sebutkan bukti yang kurang,
dan urutkan 5 perbaikan paling berdampak yang bisa selesai dalam [N] hari.
```

## 3. Draf narasi LED

```
Susun narasi LED untuk butir [..] dengan pola PPEPP. Gunakan HANYA data berikut
[tempel data/lembar kerja]. Beri penanda [DATA: ...] untuk data yang belum ada.
Sertakan tabel perbandingan standar SN Dikti vs standar kami vs capaian jika ada
datanya. Gaya bahasa formal dan ringkas.
```

## 4. Review LED seperti asesor

```
Baca draf LED kriteria [..] ini [unggah]. Bandingkan dengan deskriptor skor di
instrumen [tempel]. Untuk setiap butir: perkiraan skor, alasan, kalimat yang
lemah atau tanpa bukti, dan saran perbaikan. Tandai angka yang tidak konsisten
dengan tabel data [unggah].
```

## 5. Cek konsistensi data

```
Ini data mentah [unggah, sudah dianonimkan] dan tabel kinerja kami [unggah].
Hitung ulang indikator [daftar] dengan rumus yang kamu tuliskan, bandingkan
dengan tabel, dan laporkan setiap selisih serta anomali antar-tahun.
```

## 6. Analisis SWOT ke strategi

```
Dari capaian kinerja berikut [tempel], susun analisis SWOT yang berbasis data,
lalu turunkan menjadi strategi (SO, WO, ST, WT) dan program pengembangan dengan
indikator dan target 5 tahun. Jangan menulis poin SWOT yang tidak didukung data.
```

## 7. Simulasi asesmen lapangan

```
Kamu asesor. Aku [ketua prodi/dekan/dosen/mahasiswa]. Berdasarkan LED kami
[unggah], ajukan satu pertanyaan per giliran. Setelah aku jawab, nilai
konsistensinya dengan LED, sebutkan bukti yang akan kamu minta, dan contoh
jawaban yang lebih kuat. Setelah 8 pertanyaan, beri skor kesiapan dan
3 perbaikan utama.
```

## 8. Menjawab catatan asesmen kecukupan

```
Ini catatan asesor dari asesmen kecukupan [tempel]. Untuk setiap catatan,
bantu kami menyusun klarifikasi yang jujur dan singkat, daftar bukti yang
harus dilampirkan, dan jika memang kekurangan, rencana tindak lanjut yang
realistis.
```
