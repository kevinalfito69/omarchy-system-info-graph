# System Graphs — panduan singkat

Grafik CPU, RAM, serta download/upload untuk bar Omarchy Quattro. Warnanya mengikuti tema aktif secara otomatis. Screenshot di README diambil dari widget yang sedang berjalan pada desktop, bukan data simulasi.

## Pengaturan

Entri widget menggunakan ID publik `io.github.kevinalfito69.system-graphs`. Prototipe lokal sebelumnya memakai `vinfix.system-graphs`; nonaktifkan prototipe jika memasang versi publik agar tidak muncul dua kali.

- `graphWidth`: lebar setiap grafik horizontal, default 76 piksel.
- `historySeconds`: riwayat 15–180 detik, default 60.
- `networkMode`: `traffic` untuk grafik unduh/unggah, `signal` untuk kekuatan Wi-Fi.
- `netFloorKiB`: ambang gabungan unduh + unggah (KiB/s), default 1. Ambang dikurangi sekali per sampel sebelum penskalaan; angka di tooltip tetap utuh. `0` menonaktifkan ambang.
- `showLabels`: tampilkan teks CPU/RAM/NET di atas grafik; `false` menampilkan grafik saja (default `true`).
- Arahkan kursor ke grafik untuk melihat angka lengkap. Grafik jaringan memakai skala otomatis; tinggi grafik bukan persentase kapasitas internet.
- Sinyal Wi-Fi bergantung dukungan driver. Kabel atau VPN dapat menunjukkan trafik tanpa angka sinyal.

Instalasi, pemindahan widget, pembaruan, dan penghapusan menggunakan perintah standar Omarchy di [README utama](../README.md). Python 3 diperlukan, tanpa paket pip tambahan atau hak root.

## Berkas publikasi

- `manifest.json`: metadata dan entry point di root repo.
- `README.md` dan `LICENSE`: dokumentasi komunitas berbahasa Inggris dan lisensi MIT.
- `preview.png`: screenshot asli untuk kartu marketplace.
- `docs/screenshots/bar.png`: screenshot konteks bagian kiri bar.
- `docs/PUBLISHING.md`: urutan penerbitan.
- `docs/SUBMISSION.md`: draft formulir marketplace.

Repo publik: `kevinalfito69/omarchy-system-info-graph`. Pengajuan ke marketplace belum dilakukan.
