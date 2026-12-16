# S Fresh Pack

Icon pack Android: tile squircle gradasi warna jenuh + glyph putih tebal +
bayangan panjang diagonal + highlight glossy. Fokus aplikasi Indonesia.
**Tanpa izin apa pun** — tidak ada INTERNET, tidak ada boot receiver,
tidak ada billing. APK kecil (<6 MB) dibanding pack ribuan ikon.

![Contact sheet](docs/contact-sheet.png)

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

Update: pack sengaja tanpa izin INTERNET, jadi tombol cek update membuka
halaman Releases di browser. Unduh APK terbaru dan pasang di atas versi
lama (signing key sama untuk semua rilis pack ini).

## Gelombang 1 (154 ikon)

- **AI** (4): ChatGPT, Gemini, Copilot, Perplexity
- **Alat** (7): Authenticator, Bitwarden, Termux, ZArchiver, Solid Explorer, ADM, SHAREit
- **Belajar** (4): Duolingo, Ruangguru, Muslim Pro, Quran
- **Belanja** (6): Shopee, Tokopedia, Lazada, Blibli, Bukalapak, OLX
- **Browser** (5): Chrome, Firefox, Brave, Opera, Edge
- **Game** (17): Mobile Legends, Roblox, Free Fire, PUBG Mobile, Genshin Impact, eFootball, Call of Duty Mobile, Wild Rift, Clash of Clans, Clash Royale, Candy Crush, Among Us, Minecraft, Stumble Guys, 8 Ball Pool, Ludo King, Higgs Domino
- **Hiburan** (10): YouTube, Netflix, Spotify, Vidio, Viu, Twitch, SoundCloud, Shazam, Wattpad, Webtoon
- **Kesehatan** (4): Halodoc, Alodokter, Strava, Samsung Health
- **Keuangan** (16): GoPay, DANA, OVO, LinkAja, Flip, Livin' by Mandiri, BRImo, BCA mobile, myBCA, Jenius, SeaBank, Bank Jago, blu BCA Digital, BSI Mobile, Kredivo, Akulaku
- **Komunikasi** (10): WhatsApp, WhatsApp Business, Telegram, Signal, Messenger, LINE, Google Meet, Zoom, Microsoft Teams, Slack
- **Kreatif** (7): CapCut, Canva, Picsart, Lightroom, Snapseed, KineMaster, Alight Motion
- **Layanan** (6): MyTelkomsel, myIM3, PLN Mobile, MyPertamina, SatuSehat, Mobile JKN
- **Perjalanan** (8): Traveloka, tiket.com, KAI Access, Agoda, Booking.com, Airbnb, Google Maps, Waze
- **Produktivitas** (15): Gmail, Outlook, Google Drive, Google Docs, Google Sheets, Google Slides, Google Keep, Google Translate, Notion, Trello, Dropbox, OneDrive, Word, Excel, PowerPoint
- **Sistem** (21): Telepon, Pesan, Kamera, Galeri, Jam, Kalender, Kontak, Kalkulator, Pengaturan, File, Browser, Email, SLauncher, DevMCP, Sclone, Sstiker, DrxTool, NASA Voucher, Al-Qur'an Pro, MT Manager, Play Store
- **Sosial** (10): Instagram, Threads, Facebook, TikTok, X, Snapchat, Pinterest, Reddit, LinkedIn, Discord
- **Transportasi** (4): Gojek, Grab, inDrive, Maxim

Plus item generik `:PHONE :SMS :CAMERA :BROWSER :CALCULATOR :CALENDAR
:CLOCK :CONTACTS :EMAIL :GALLERY` untuk launcher yang mendukungnya.

Pemetaan gelombang 1 per package (activity belum terverifikasi satu per
satu; parser SLauncher jatuh ke lookup per package). Sumber package name
dicatat per aplikasi di `tools/apps.json` (`package_source`: audit acuan,
daftar flowerpot Lawnchair lokal, web, file lokal, atau `unverified`
untuk yang belum terbukti dari sumber yang bisa dicek — koreksi diterima
lewat issue). Dari 154 aplikasi, **55 package berstatus `unverified`**;
kalau package-nya salah ketik, dampaknya hanya ikon aplikasi itu tidak
terpasang dan aplikasi tersebut dibungkus masking squircle seperti
aplikasi tak terpetakan lainnya.

## Pipeline ikon (SVG murni)

Master setiap ikon adalah file SVG vektor murni di `icons-src/`
(viewBox 0 0 512 512, hanya path/shape/gradient — tanpa teks, font,
emoji, atau raster tertanam). PNG 512x512 di
`app/src/main/res/drawable-nodpi/` dirender langsung dari SVG itu dengan
cairosvg; tidak ada upscale dari sumber kecil. Android icon pack tidak
bisa memakai `.svg` mentah, dan VectorDrawable tidak bisa menyatakan
gradient + `<use>` + clip yang dipakai desain ini, jadi PNG nodpi dari
master SVG adalah format keluarannya.

Tambah aplikasi:

1. Tambah entri di `tools/apps.json` (nama, package, dua warna gradasi,
   glyph dari `tools/glyphs.py`, kategori, sumber package).
2. `pip install cairosvg pillow && python3 tools/generate_icons.py`
   — mengenerate SVG master, PNG, `appfilter.xml`, `drawable.xml`,
   daftar preview, dan contact sheet. Jangan edit file hasil generate.
3. `python3 tools/audit_icons.py` — gagal bila ada master non-vektor,
   PNG bukan 512x512, drawable appfilter hilang, atau manifest
   meminta izin.
4. Glyph baru digambar sendiri sebagai path di `tools/glyphs.py`
   (kotak 0..100, stroke tebal seragam). Jangan menyalin logo/artwork
   pack lain.

Sistem desain: canvas 512, tile squircle (superellipse) inset 8px,
glyph putih di kotak tengah 232px, bayangan panjang diagonal dari
salinan vektor glyph yang sama ter-clip tile, highlight atas.
`iconmask` memakai squircle yang sama persis supaya tidak ada
double-crop/double-scale.

## Catatan merek

Semua glyph digambar sendiri secara generik per kategori aplikasi
(telepon, dompet, bank, belanja, ojol, musik, game, dst) — bukan salinan
logo atau artwork icon pack mana pun. Nama aplikasi disebut hanya untuk
pemetaan ikon. Logo dan merek dagang adalah milik pemiliknya
masing-masing; pack ini tidak berafiliasi, tidak didukung, dan tidak
mengklaim hubungan dengan aplikasi mana pun yang terpetakan. Pemilik
merek yang keberatan dapat meminta penghapusan lewat issue di repo ini
dan pemetaan/ikon terkait akan dihapus.

## Lisensi

Kode dan glyph orisinal pack ini: MIT. Nama aplikasi pihak ketiga tetap
milik pemiliknya (lihat catatan merek).
