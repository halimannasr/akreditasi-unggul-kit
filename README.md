# Akreditasi Unggul Kit

Toolkit terbuka untuk panitia akreditasi perguruan tinggi di Indonesia: **skill Claude** yang bekerja seperti asesor, **checklist bukti** per kriteria, **timeline persiapan 7 hari**, **kumpulan prompt**, dan **bank pertanyaan asesmen lapangan**.

Berlaku untuk akreditasi **institusi (BAN-PT)** dan **program studi (BAN-PT dan LAM)**, termasuk **PTKI di bawah Kementerian Agama**.

> Toolkit ini membantu tim **menyiapkan diri dengan jujur dan rapi**. Peringkat ditentukan oleh asesor dan oleh capaian nyata kampus Anda, bukan oleh toolkit ini.

## Kisah di balik toolkit ini

<!-- Ceritakan pengalaman tim Anda di sini: kampus/instrumen apa, berapa orang, bagaimana 7 hari itu berjalan, peran AI, apa yang paling membantu, dan pelajaran yang dipetik. Jangan sertakan data internal kampus. -->

ini toolkit yang kami buat ketika kami diminta mempersiapkan akreditasi dalam waktu yang sangat efisien.

## Isi

```
skills/asesor-akreditasi/
├── SKILL.md                          # Instruksi skill: Claude sebagai asesor
├── references/
│   ├── lembaga-dan-regulasi.md       # Regulasi, status, tenggat, daftar 11 LAM, PTKI (Des 2026)
│   ├── instrumen-per-lembaga.md      # Struktur kriteria, syarat perlu, dokumen, sistem unggah per lembaga
│   ├── kriteria-dan-bukti.md         # Checklist bukti model CRAM dan 9 kriteria + temuan klasik
│   ├── menulis-led.md                # Pola PPEPP, contoh narasi lemah vs kuat
│   ├── data-dan-konsistensi.md       # Cek data LED vs tabel vs PDDikti
│   ├── asesmen-lapangan.md           # Persiapan dan bank pertanyaan visitasi
│   ├── strategi-unggul.md            # Syarat perlu, standar luaran, "melampaui SN Dikti"
│   └── lam/
│       └── lamgama.md                # LKPS 1.0 LAMGAMA: sheet per jenjang, aturan, sheet khusus Unggul
├── scripts/
│   └── cek_lkps_lamgama.py           # Pemeriksa otomatis file LKPS LAMGAMA (jalan di komputer sendiri)
└── templates/
    ├── timeline-7-hari.md            # Rencana kerja H-7 s.d. H-1
    ├── matriks-gap-analysis.csv      # Lembar kerja gap analysis (buka di Excel/Sheets)
    └── kumpulan-prompt.md            # Prompt siap pakai
```

Semua file bisa dipakai **tanpa AI** sebagai checklist dan panduan.

### Memeriksa LKPS LAMGAMA secara otomatis

```bash
pip install openpyxl
python skills/asesor-akreditasi/scripts/cek_lkps_lamgama.py LKPS_Prodi.xlsx
```

Skrip memeriksa aturan logika dan pengisian dari Buku 4 Petunjuk Pengisian LKPS 1.0 LAMGAMA 2026: IPK, tracer study, persentase kepuasan, masa studi, nama dan NUPTK dosen di sheet 4.1 dan 4.2, nilai galat, tanda √ yang salah, tautan tanpa https, dan lainnya. Skrip berjalan di komputer Anda, jadi data dosen dan mahasiswa tidak dikirim ke mana pun.

## Cara memakai skill di Claude

1. Unduh folder `skills/asesor-akreditasi` (atau file `asesor-akreditasi.skill` dari halaman *Releases*).
2. Tambahkan sebagai skill di Claude (menu pengaturan Skills, jika tersedia di akun/organisasi Anda). Untuk Claude Code, salin foldernya ke `~/.claude/skills/`.
3. Mulai percakapan, misalnya: *"Kami mau menyiapkan akreditasi prodi PAI menuju Unggul, tenggat unggah 10 hari lagi. Ini instrumennya."* lalu unggah instrumen resmi.

Tanpa skill pun, Anda bisa menyalin prompt dari [`kumpulan-prompt.md`](skills/asesor-akreditasi/templates/kumpulan-prompt.md).

## Prinsip

1. **Instrumen resmi adalah acuan.** Regulasi sering berubah; selalu unduh instrumen terbaru dari [BAN-PT](https://www.banpt.or.id) atau LAM terkait.
2. **Tidak ada bukti, tidak ada skor.** Setiap klaim harus bisa ditunjukkan dokumennya.
3. **Tidak memalsukan.** Skill ini menolak membuat data fiktif atau dokumen bertanggal mundur.
4. **Lindungi data pribadi.** Anonimkan data dosen dan mahasiswa sebelum diunggah ke AI, sesuai kebijakan kampus dan UU Pelindungan Data Pribadi.

## Status regulasi

Ringkasan di [`lembaga-dan-regulasi.md`](skills/asesor-akreditasi/references/lembaga-dan-regulasi.md) dan [`instrumen-per-lembaga.md`](skills/asesor-akreditasi/references/instrumen-per-lembaga.md) diperbarui **7 Desember 2026**: Permendiktisaintek 39/2025 jo. 10/2026, IAPT 4.1 (model CRAM, 39 indikator), IAPS 5.1, aturan transisi BAN-PT 2026, serta instrumen BAN-PT dan 11 LAM: LAMDIK, LAMEMBA, LAM-PTKes, LAM INFOKOM, LAMSPAK, LAM Teknik, LAMSAMA, LAM PTIP, LAMDEPILAR, LAMWISATA, dan **LAMGAMA** (prodi rumpun ilmu agama, diluncurkan September 2026). Setiap poin ditandai tingkat keyakinannya (resmi/sosialisasi/sekunder). Jika Anda menemukan perubahan, mohon kirim *issue* atau *pull request*.

## Kontribusi

Sangat diterima, terutama:

- Melengkapi bagian yang belum terbaca: Buku 1–3 LAMGAMA, ambang Unggul IAPT 4.1, dan isi IAPS 5.1.
- Pemeriksa LKPS untuk LAM lain (mengikuti contoh `cek_lkps_lamgama.py`).
- Checklist khusus per LAM.
- Pengalaman dan pelajaran dari kampus lain (tanpa data rahasia).
- Pembaruan regulasi.

Lihat [CONTRIBUTING.md](CONTRIBUTING.md).

## Lisensi

Konten dilisensikan [CC BY 4.0](LICENSE): bebas dipakai, diubah, dan dibagikan, termasuk untuk keperluan institusi, dengan menyebut sumbernya.

Disusun oleh Halim Faqihuddin Annasr.
