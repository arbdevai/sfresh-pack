# S Fresh Pack

Icon pack Android: tile squircle gradasi warna jenuh + glyph putih tebal +
bayangan panjang diagonal + highlight glossy. Fokus aplikasi Indonesia.
Izin hanya dua, khusus update dari dalam aplikasi (sejak v1.2.0):
INTERNET untuk cek/unduh rilis terbaru dan izin install untuk
memasangnya. Tidak ada boot receiver, tidak ada billing, tidak ada
pelacakan. APK kecil (<6 MB) dibanding pack ribuan ikon.

![Contact sheet redraw](docs/contact-sheet-redraw.png)

## Cara pakai

1. Pasang APK dari [Releases](https://github.com/arbdevai/sfresh-pack/releases).
2. SLauncher: Pengaturan → Tampilan → Paket ikon → **S Fresh Pack**.
   Tombol "Terapkan ke SLauncher" di aplikasi pack membuka pengaturan itu
   (SLauncher tidak punya intent terapkan publik, jadi pack tidak bisa
   memasang dirinya sendiri).
3. Launcher lain: Nova / Lawnchair / ADW / GO / Apex dikenali lewat
   intent discovery standar; terapkan dari pengaturan launcher masing-masing.
4. Aplikasi yang belum terpetakan dibungkus masking
   (`iconback`/`iconmask`/`iconupon`/`scale 0.8`) di launcher yang
   mendukungnya, termasuk SLauncher v0.5.11+. Ikon terpetakan adalah tile
   jadi dan tidak dimasking ulang.

Update: sejak v1.2.0 pack punya **in-app update** — buka aplikasi pack,
update dicek otomatis (maksimal 6 jam sekali) atau manual lewat tombol
"Cek update", lalu unduh dengan progres, verifikasi package + versi +
tanda tangan, dan pasang langsung dari dashboard. Sekali saja Android
akan meminta izin "pasang aplikasi tidak dikenal" untuk pack ini.
Versi sebelum 1.2.0 belum punya fitur ini, jadi pasang v1.2.0 manual
terakhir kali dari Releases; setelah itu update berikutnya dari dalam
aplikasi. Signing key sama untuk semua rilis pack ini.

## v1.2.0 — in-app update

Cek GitHub Releases `arbdevai/sfresh-pack`, unduh asset
`SFreshPack-v*.apk` dengan progres persen (bisa dibatalkan), verifikasi
nama package, versionCode lebih baru, dan sertifikat tanda tangan sama
persis dengan yang terpasang sebelum install lewat PackageInstaller.
Ikon, mapping, dan masking tidak berubah dari v1.1.0.

## v1.1.0 — 68 ikon gambar ulang mirip logo

Versi 1.0.x memakai glyph generik per kategori dan terbukti membingungkan
di perangkat nyata (ikon tidak dikenali tanpa membaca label). Sejak
v1.1.0 hanya **68 ikon yang digambar ulang mengikuti bentuk logo
aplikasinya** yang dipetakan di `appfilter.xml` — termasuk WhatsApp,
Shopee, TikTok, Chrome, Gmail, CapCut, Brave, PLN Mobile, dan Mobile
Legends (emblem M geometris). Package dan activity pemetaan gelombang
ini diambil persis dari perangkat acuan (70 launcher activity), bukan
tebakan nama activity.

Aplikasi lain **tidak** lagi ditampilkan dengan glyph generik: aplikasi
yang belum digambar ulang jatuh ke masking ikon aslinya
(`iconback`/`iconmask`/`iconupon`/`scale 0.8`) di launcher yang
mendukungnya, jadi tetap dikenali. Katalog master lama (154 entri di
`tools/apps.json`) tetap ada di repo sebagai bahan gelombang berikutnya,
tetapi entri yang belum digambar ulang tidak dipetakan.

Masih lemah dan diakui apa adanya: **Alpha** (topeng masih generik),
**Muse** (huruf M bergantung warna biru), **Galeri/Foto** (pinwheel
putih bisa terbaca bunga), dan **Patch Inti** (Android generik, tidak
ada ikon manifest untuk diacu). ChatGPT juga masih pendekatan knot
heksagonal. Perbaikan berikutnya mengikuti acuan ikon asli per aplikasi.

Plus item generik `:PHONE :SMS :CAMERA :BROWSER :CALCULATOR :CALENDAR
:CLOCK :CONTACTS :EMAIL :GALLERY` untuk launcher yang mendukungnya.

## Pipeline ikon (SVG murni)

Master setiap ikon adalah file SVG vektor murni di `icons-src/`
(viewBox 0 0 512 512, hanya path/shape/gradient — tanpa teks, font,
emoji, atau raster tertanam). PNG 512x512 di
`app/src/main/res/drawable-nodpi/` dirender langsung dari SVG itu dengan
cairosvg; tidak ada upscale dari sumber kecil. Android icon pack tidak
bisa memakai `.svg` mentah, dan VectorDrawable tidak bisa menyatakan
gradient + `<use>` + clip yang dipakai desain ini, jadi PNG nodpi dari
master SVG adalah format keluarannya.

Tambah aplikasi gambar ulang:

1. Gambar glyph mengikuti logo aplikasi sebagai path di
   `tools/redraw_*.py`, daftarkan metadata (nama, warna brand, package
   persis) di `tools/redraw_meta.py`. Entri katalog lama ada di
   `tools/apps.json`.
2. `pip install cairosvg pillow && python3 tools/generate_icons.py`
   — mengenerate SVG master, PNG, `appfilter.xml`, `drawable.xml`,
   daftar preview, dan contact sheet. Jangan edit file hasil generate.
3. `python3 tools/audit_icons.py` — gagal bila ada master non-vektor,
   PNG bukan 512x512, drawable appfilter hilang, atau manifest
   meminta izin di luar pasangan update (INTERNET + install).
4. Glyph digambar sendiri sebagai path vektor (kotak 0..100, stroke
   tebal seragam) mengikuti bentuk logo aplikasi agar dikenali. Jangan
   menyalin file logo/artwork pack lain; ikon asli perangkat hanya acuan
   lokal dan tidak di-commit.

Sistem desain: canvas 512, tile squircle (superellipse) inset 8px,
glyph putih gambar ulang di kotak tengah 308px, bayangan panjang diagonal dari
salinan vektor glyph yang sama ter-clip tile, highlight atas.
`iconmask` memakai squircle yang sama persis supaya tidak ada
double-crop/double-scale.

## Catatan merek

Glyph digambar sendiri sebagai path vektor mengikuti bentuk logo
aplikasi masing-masing agar dikenali — bukan salinan file logo atau
artwork icon pack mana pun. Nama aplikasi disebut hanya untuk
pemetaan ikon. Logo dan merek dagang adalah milik pemiliknya
masing-masing; pack ini tidak berafiliasi, tidak didukung, dan tidak
mengklaim hubungan dengan aplikasi mana pun yang terpetakan. Pemilik
merek yang keberatan dapat meminta penghapusan lewat issue di repo ini
dan pemetaan/ikon terkait akan dihapus.

## Lisensi

Kode dan glyph orisinal pack ini: MIT. Nama aplikasi pihak ketiga tetap
milik pemiliknya (lihat catatan merek).
