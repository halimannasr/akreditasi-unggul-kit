# Data Kinerja dan Konsistensi

Sejak Permendiktisaintek 39/2025, perpanjangan dan pemantauan akreditasi **memanfaatkan data PDDikti**. Data yang tidak konsisten adalah salah satu penyebab terbesar nilai turun, karena asesor dan sistem membandingkan angka dari berbagai sumber.

## Sumber data yang harus cocok satu sama lain

1. PDDikti (dosen, mahasiswa, lulusan, aktivitas perkuliahan)
2. Tabel kinerja (LKPT/LKPS atau format tabel instrumen LAM)
3. Narasi LED
4. Laporan tahunan, laporan AMI, Renstra
5. Situs web resmi PT/prodi
6. SINTA/Garuda/Scopus (publikasi dan sitasi dosen)
7. Untuk PTKI: data di sistem Kemenag yang digunakan kampus (misalnya EMIS), jika dipakai

## Pemeriksaan wajib sebelum unggah

**Periode**
- [ ] TS (tahun sekarang), TS-1, TS-2 sesuai definisi instrumen dan tanggal pengusulan. Tahun akademik vs tahun anggaran jangan tertukar.

**Dosen**
- [ ] Jumlah dosen tetap sama di PDDikti, tabel, dan LED.
- [ ] Dosen yang dihitung memenuhi syarat instrumen (status kepegawaian, homebase, NIDN/NUPTK, bidang keahlian sesuai prodi).
- [ ] Satu dosen tidak dihitung di dua prodi (cek homebase).
- [ ] Jabatan akademik dan pendidikan terakhir sesuai SK terbaru.

**Mahasiswa dan lulusan**
- [ ] Jumlah mahasiswa aktif per tahun sama dengan PDDikti (pelaporan per semester sudah lengkap).
- [ ] Lulusan per angkatan dihitung dengan cara yang sama di semua tabel.
- [ ] Masa studi dan persentase tepat waktu dihitung dari data mentah per angkatan, bukan perkiraan.

**Rasio dan persentase**
- [ ] Hitung ulang setiap rasio dari angka dasarnya. Tulis rumusnya di lembar kerja agar bisa diaudit.
- [ ] Penyebut sesuai definisi instrumen (misalnya dosen tetap vs seluruh dosen).

**Penelitian, PkM, publikasi**
- [ ] Judul, tahun, dan sumber dana sama di tabel dan bukti (kontrak, SK).
- [ ] Publikasi bisa diverifikasi (DOI, tautan, tangkapan layar indeks).
- [ ] Tidak ada publikasi ganda atau publikasi di jurnal yang dihentikan pengindeksannya.

**Keuangan**
- [ ] Angka sesuai laporan keuangan (yang diaudit).

## Cara kerja dengan AI untuk data

1. **Anonimkan dulu.** Hapus NIK, nomor telepon, alamat, nilai per mahasiswa bernama, dan gaji perorangan. Ganti nama dengan kode bila tidak diperlukan.
2. Unggah tabel mentah (CSV/Excel) dan minta: "Hitung ulang indikator berikut dari data mentah, tunjukkan rumusnya, dan bandingkan dengan angka di tabel kami. Laporkan semua selisih."
3. Minta daftar **anomali**: lonjakan atau penurunan tajam antar-tahun, angka bulat yang mencurigakan, total yang tidak sama dengan jumlah rincian.
4. Selalu periksa ulang hasil hitungan AI dengan rumus spreadsheet. AI bisa salah hitung; spreadsheet adalah acuan akhir.

## Lembar kerja indikator (format yang disarankan)

| Kode | Indikator | Rumus | Data dasar (sumber) | Nilai TS-2 | TS-1 | TS | Di LED hal. | Cocok? |
|---|---|---|---|---|---|---|---|---|
| K9-01 | % lulus tepat waktu | lulus ≤ masa studi normal / jumlah mahasiswa angkatan | PDDikti, data BAAK | | | | | |

Lembar kerja ini juga sangat berguna saat asesmen lapangan, ketika asesor menanyakan asal-usul angka.
