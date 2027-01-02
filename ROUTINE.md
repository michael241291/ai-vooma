# Rutinitas otomatis Tiny Chaos (sumber utama, selalu diperbarui)

> **2 Jan 2027 (PALING BARU, mengalahkan semua catatan di bawah; disetujui user): SERI SOCIAL BATTERY BERHENTI. Kedua slot = video uji "BAHAYA vs BASA-BASI", 5 video setelah hiu.**
> - Alasan: Social Battery mentok ±1.250 views seperti format lain. Isi ditonton berulang (171%), jadi yang diuji adalah DETIK PERTAMA.
> - Contoh wajib dipelajari: `episodes/test-shark/` (anim.py + spec.py) dan `engine/sea.py`. Lihat juga mp4-nya.
> - Pola: (1) frame 0 = bahaya raksasa memenuhi layar + Pip teriak di depannya, gerakan cepat, warna terang dan kontras, TANPA meter, TANPA teks, TANPA balon; (2) detik ±2,2 orang biasa datang mengajak ngobrol, bahaya ikut berhenti dan melongo; (3) 2 pertanyaan basa-basi, Pip melirik orang itu dan bahaya bergantian, muka datar; (4) detik ±7 Pip memilih bahaya dengan tenang; (5) detik ±8,4 orang itu mengajak ngobrol si bahaya, si bahaya panik, menyambung ke frame 0.
> - Akhirnya harus lucu dan aman: Pip selalu terlihat senang dan tidak terluka (melambai, tersenyum). JANGAN ada adegan yang mirip menyakiti diri: tidak ada jatuh tanpa parasut, lompat dari ketinggian, lava, senjata, atau tenggelam.
> - Ide dan urutan: `ideas-danger.md`. Bahaya, set, tokoh pengajak ngobrol, kalimat, dan cara Pip "ikut bahaya" wajib beda tiap video, supaya tidak jadi template.
> - Judul pendek, pola bebas, tanpa kata "Social Battery". Deskripsi 1 pertanyaan.
> - Jebakan: air/latar yang bergerak atau cahaya berkedip butuh box penuh (0,1,0,1), ±14 detik per frame, ±1 jam per video. Tokoh yang masuk ke dalam benda harus disembunyikan begitu tertutup. Cek pupil tokoh besar tidak tertutup kepalanya.
> - Cara render, cek, push, dan jadwal: ikuti langkah 1-6 dan daftar jebakan di blok 29 Des di bawah (cara kerjanya masih berlaku, temanya tidak).
> - Batas: setelah 5 video uji ini jadi, lihat median video uji (termasuk hiu) yang berumur >= 48 jam. >= 2.000: lanjut gaya ini. Di bawah itu: jangan buat video baru, lapor user dengan saran.
> - Video panjang = lomba kelereng negara 3D (`race3d/README.md`, video pertama "40 Countries vs 1 Hungry Cat", 2 Jan 2027). Dikerjakan di chat utama, BUKAN oleh tugas harian.


> **29 Des 2026 (tema sudah diganti 2 Jan 2027; cara kerjanya masih berlaku): kedua slot (07:00 dan 19:00 WIB) = seri "SOCIAL BATTERY".**
> - Alasan: 72 video, median 1.239; baterai sosial yang terkuras di tengah orang = 3 dari 3 tembus (3.616 / 3.393 / 2.241). "Send this to" gagal (54 dan 112), kotak 1-4 dan "Save Pip" mentok ±1.000. Format itu BERHENTI.
> - Pola isi: (1) detik 0 sudah ada ORANG LAIN menempel ke Pip + balon pertanyaan/tuntutan + baterai turun; (2) tekanan naik 3 kali sampai ±1% di detik ±4; (3) Pip kabur ke tempat tenang, baterai naik ke 100%; (4) detik ±8,5 kejutan: orangnya datang lagi, menyambung ke frame 0.
> - WAJIB beda tiap episode: lokasi/set, tokoh lain, kalimat, cara Pip kabur, dan jenis kejutan. Jangan cuma ganti latar: YouTube tidak memonetisasi video massal yang seragam. Kalau tiga episode terakhir akhirnya sama ("mereka datang lagi"), ganti akhirnya.
> - Ide: lihat `ideas-battery.md` (coret yang sudah dipakai, tambah ide baru).
> - Evaluasi setelah 6 episode berumur >= 48 jam: median >= 2.000 lanjut; kalau tidak, STOP seri ini dan lapor user (rencana berikut: uji video yang sama di TikTok).
> - Cara buat (hasil 3D, 10 detik, tanpa narasi, Pip bergumam): contoh lengkap `episodes/battery-newyear/` (anim.py + spec.py) dan `episodes/intro-family/`.
>   1. `pip install --break-system-packages bpy cairocffi pycairo opencv-python-headless numpy pillow` kalau belum ada. Repo harus ada di /home/claude/ai-vooma.
>   2. `RES=30 python3 episodes/<id>/anim.py /home/claude/pr2/<x> --preview 3,55,97,140,192,232`, LIHAT, perbaiki (wajah tidak terpotong, mulut terlihat, tidak ada tangan/hat tembus).
>   3. Hapus prev_*, render penuh (±60-70 menit, 2 core, satu render pada satu waktu). Kerja latar berhenti kalau balasan sudah selesai: tunggu dengan perintah foreground sebelum menutup laporan. Render bisa dilanjutkan (frame yang ada dilewati; hapus PNG 0 byte dulu).
>   4. spec.py, stills (`python3 engine/pip2_post.py <dir> episodes/<id> 0,40,75,...`), LIHAT balon dan meter; lalu video penuh; cek 250 frame, 1080x1920, ada audio.
>   5. Salin mp4 ke episodes/<id>/, commit, push, cek URL raw (commit-pinned) HTTP 200 dan ukuran sama.
>   6. YouTube lewat Zernio `posts_create_post`, Facebook reel lewat Buffer (detail akun ada di catatan 25 dan 29 Nov di bawah). Judul dan deskripsi bahasa Inggris, 1 pertanyaan di deskripsi, tag #shorts #animation #tinychaos.
> - Jebakan yang sudah ketemu: (a) key pose di saat pergantian shot harus mulai 0,02 detik SEBELUM t0 shot (kalau pas t0, satu frame pertama masih pose lama); (b) plate diambil dari frame pertama shot: benda yang saat itu di luar box jadi hantu, perbaiki dengan `PLATE="shot:frame"`; (c) benda keluar box = `EXTRA="shot:l,r,b,t" EXDIR=f2 EXFROM=.. EXTO=..`; (d) lampu yang berkedip butuh box penuh (0,1,0,1).
> - 30 Des: render dalam potongan foreground `timeout 585 python3 episodes/<id>/anim.py <dir>` (diulang sampai 250 frame; nohup ikut mati). Buffer: `upload_asset` (url raw) dulu, lalu `create_post` dengan assets [{video: {id}}]. Contoh terbaru: `episodes/battery-goodbye/`, `episodes/battery-gym/`, set di `engine/pip4_sets.py`.
> - Jangan pernah: menulis key ke repo/log, menyentuh akun Intinya Aje, memakai suara Puck, posting versi 2D, mengirim video belum jadi.
> - Kalau render gagal: jangan posting, tulis di log.json dan laporkan.


> **25 Des 2026 (PALING BARU, mengalahkan 22 Des): introvert = isi, bukan format. Rotasi 4 format, jangan format sama dua kali berturut-turut:**
> 1. "Send this to a friend who ..." (contoh: episodes/send-survived, send-broke). 2. "Save Pip from ..." / penonton menolong (save-smalltalk).
> 3. "Which one are you ...?" 4 kotak + nomor untuk komentar (which-party, post.py sendiri; termurah: 200 frame kecil, ±30 menit).
> 4. Cerita Pip + orang lain yang menekan (intro-family). Hindari Pip sendirian dengan benda.
> - Detik 0 WAJIB: kalimat ajakan (banners) + sesuatu untuk dilakukan (touch) atau konflik yang terbaca. Jangan buka dengan tokoh membelakangi kamera (intro-store cuma 86 views).
> - Alat baru pip2_post.py: `banners`, `touch`, `fmt`/`max` untuk meter uang. pip2.py: snow_street, pastel_room, word_bubble, umbrella, headphones, piggy, pizza_slice.
> - Izin user 25 Des: boleh membuat dan menjadwalkan video yang meningkatkan channel tanpa bertanya dulu.

> **22 Des 2026 (PALING BARU, mengalahkan catatan format di bawah): kedua slot (07:00 dan 19:00 WIB) = seri "Introvert Pip".**
> - Alasan: dua video bertema introvert/social battery dapat 2.241 dan 3.616; explainer DAN gag sehari-hari lain (pintu, kulkas, jam 3, kue Santa, kaus kaki nenek) sama-sama ~900-1.150. Ini taruhan dari sampel kecil: evaluasi setelah 4 episode. Durasi 10 detik, meter besar sejak frame 0, tanpa narasi (Pip hanya bergumam),
>   satu pembalikan di tengah dan satu di detik 8-9, akhir menyambung ke frame 0. Tiap episode: set, tokoh, label meter, dan alur berbeda.
> - Cara: `episodes/<id>/anim.py` (pakai engine/pip2.py) lalu `python3 anim.py <dir> --preview 4,60,...` (RES=30), LIHAT, render penuh (~45-60 menit, bisa dilanjutkan),
>   tulis `spec.py` (meter, bubbles, shake, zoom, AUDIO), `python3 engine/pip2_post.py <dir> episodes/<id>`; stills: tambah argumen `0,60,120`.
> - QC wajib: lembar kontak per 12 frame; cek seam di tepi box, daun/tangan terpotong, meter menutupi wajah, balon menunjuk mulut yang benar, balon pertama sudah terbuka di frame 0.
> - Bandingkan stayed-to-watch dan retensi lewat Zernio 48 jam setelah tayang; target stayed >= 55%.
> - Dua render bersamaan = dua kali lebih lama. Jalankan satu per satu.

> **STATUS 14 Nov 2026: channel aktif = Tiny Chaos (@tinychaosland), Buffer channel id 6af7ee0462b70b94b027acfe.**
> AIVOOMA (6ae078d92f1f5ed648e86690) dijeda dan sudah dilepas dari Buffer: jangan disentuh. Konsep, pilar dan target
> channel ada di `NEW-CHANNEL.md` (wajib dibaca tiap run). Nama "AIVOOMA" di bawah ini = channel aktif (Tiny Chaos).

> **22 Nov 2026: TURUN KE 1 VIDEO/HARI, slot 07:00 WIB saja.** Error "daily posting limit" terjadi 2x (19 Nov 19:00 dan 21 Nov 19:00),
> sesuai aturan BAGIAN 1 no. 4. Semua draf memakai 07:00. Aturan "per 6 slot" di bawah sekarang dibaca "per 3 hari".
> Batch baru dibuat kalau draf < 4 ATAU antrean 07:00 tinggal ≤ 4 hari. Kembali ke 2/hari hanya setelah ±2 minggu tanpa error + lapor user.
> Setiap puzzle/sim/race wajib ditutup pilihan bernomor yang ditebak SEBELUM jawaban (pelajaran keys-cup-shuffle).

> **15 Nov 2026 (keputusan user, DIGANTI 22 Nov): 2 video per hari, slot 07:00 dan 19:00 WIB.** Jadwalkan draf ke slot kosong terdekat
> (07:00 atau 19:00), maksimal 3 scheduled. Batch baru (BAGIAN 2) dibuat kalau draf < 4 (cukup 2 hari), tidak menunggu Minggu.
> Draf musiman berkunci tanggal: turkey-protest tetap 23 Nov 07:00, thanksgiving-stomach tetap 24 Nov 07:00 (jangan dimajukan).
> Jangan dua video berjenis sama (sim/puzzle/skit) berurutan.

> **29 Nov 2026 (keputusan user): SETIAP video diposting ke 2 platform di jam yang sama.**
> - YouTube lewat Zernio (akun 6b04799558c0732b0b11069a), seperti sebelumnya.
> - Facebook Page "Tiny Chaos" lewat **Buffer** (org 6acfacf801a85ecc6480964d, channel **6b0b5b018541f09ecbda8205**):
>   create_post schedulingType automatic, mode customScheduled, dueAt sama dengan YouTube (+07:00),
>   metadata.facebook.type = "reel", assets [{video: {url: raw GitHub mp4}}], text = caption pendek + 3-4 hashtag (tanpa #shorts).
> - Buffer gratis: batas posting terjadwal dihitung SE-ORGANISASI (Intinya Aje juga memakai org ini). Jangan pernah menyentuh
>   post Intinya Aje; kalau penuh, jadwalkan FB Tiny Chaos sebanyak yang muat dan sisanya di run berikutnya.

> **28 Nov 2026 (data YouTube Studio): penonton inti = orang dewasa AS 25–44 tahun (60,7%), bukan 18–24 (7,2%).** Topik dan
> narasi diarahkan ke hidup orang 25–44: kerja/bos, sewa/cicilan, tagihan & harga, pasangan, anak, belanja (Costco/Target/Amazon),
> mobil. Visual jangan terlalu kekanak-kanakan (13–17 sudah 19%). Suara narator boleh lebih dewasa (akhir 20-an/30-an).

> **27 Nov 2026 (keputusan user): arah baru = video BERSUARA (narasi Gemini 3.1 Flash TTS) + format yang memancing debat/komentar.**
> - Data 27 Nov: video 3D tanpa suara tidak lebih baik dari 2D (cincin 3D 1.6k vs cangkir kunci 2D 4.3k); semua video mentok di
>   jatah tes 1.2-1.6k. Yang menembus 3k+ = interaktif + komentar. Jadi: narasi + "comment A/B/1-2-3" + topik hidup orang AS
>   (uang/gaji/sewa/tip, kerja, kencan, keluarga, makanan), durasi 20-30 detik, momen paling menarik di 2 detik pertama.
> - Narasi: `engine/tts_gemini.py` dengan env GEMINI_KEY (key HANYA di scheduled task, jangan di repo). Paket gratis = **10
>   permintaan/hari** untuk model ini → buat SELURUH naskah satu video dalam SATU permintaan:
>   `GEMINI_KEY=... python3 engine/tts_gemini.py episodes/<id>/vo.json episodes/<id>/vo --one-request` (dipotong otomatis per
>   baris lewat jeda; cek durations.json). Suara: Puck (cowok muda AS, playful); style prompt di vo.json. Kalau 429/kuota habis:
>   video hari itu ditunda, JANGAN pakai suara lain dan jangan posting tanpa narasi.
> - Compositor: `audio.voice = [[t, wav], ...]` di comp.json (musik otomatis di-duck), teks layar = isi narasi (85% nonton tanpa suara).
> - Format baru: engine/penny3d.py (would-you-rather uang: $1M vs penny dobel 30 hari), shell3d prize 'keys'. Lanjutkan ide:
>   would-you-rather lain, "rate my $5 vs $500", "guess the price" barang AS, game cangkir/odd-one-out/memori DENGAN narasi.

> **25 Nov 2026 siang (keputusan user, MENGGANTIKAN semua aturan Buffer di bawah):**
> 1. **Semua posting YouTube Tiny Chaos sekarang lewat ZERNIO, bukan Buffer.** Akun Zernio YouTube tinychaosland =
>    `6b04799558c0732b0b11069a` (JANGAN pakai akun intinyaaje 6b047980e42dda7fdfc7eec0). Buat posting dengan Zernio
>    `call_tool` → `posts_create_post`: media_items [{type: video, url: raw GitHub mp4}], platforms [{platform: youtube,
>    accountId: 6b04799558c0732b0b11069a, platformSpecificData: {title, visibility: public, categoryId: "23",
>    madeForKids: false, containsSyntheticMedia: false}}], scheduled_for "YYYY-MM-DDT07:00:00+07:00", tags [...],
>    external_id = id episode. Data performa channel sendiri: Zernio `analytics_get_analytics` (account_id Tiny Chaos)
>    dan `posts_list`. Buffer tidak dipakai lagi untuk Tiny Chaos (draf lama di Buffer hanya arsip: ambil teks/judul/URL-nya
>    kalau mau dipakai, lalu jadwalkan di Zernio). Jangan pernah menjadwalkan video yang sama di dua tempat.
> 2. **SEMUA video baru dibuat 3D** (Blender, lihat poin 25 Nov di bawah), tanpa batas porsi. **Kalau render 3D gagal, JANGAN
>    buat versi 2D dan jangan posting apa pun untuk hari itu** (keputusan user). Draf 2D lama di Buffer tidak dipakai lagi.
>    Engine 3D yang ada: engine/shell3d.py (cup game), engine/odd3d.py (cari yang beda, grid objek 3D), engine/marble3d.py
>    (balapan kelereng, fisika rigid body: pakai collision CONVEX_HULL, BOX di objek miring bikin bola tembus/macet).
> 3. **Durasi 12–14 detik: tambah 1–2 detik ketegangan sebelum reveal** (hold + "REVEAL IN 3-2-1" + tick), supaya penonton
>    penasaran dan menonton sampai akhir. Contoh: episodes/ring-shuffle-3d/comp-v2.json (v2 = 12.5 s).
> 4. **2 video/hari: 07:00 dan 19:00 WIB** (keputusan user 25 Nov). Jangan format sama berurutan; selalu stok minimal 3 hari
>    (6 video) terjadwal di Zernio. Kalau YouTube/Zernio menolak karena batas harian, jadwalkan ulang ke slot berikutnya dan laporkan.

> **25 Nov 2026 (keputusan user): arah visual baru = lebih 3D + gambar/VIDEO Pixabay.** Mulai batch berikutnya:
> - Minimal 3 dari 7 video dibuat 3D sungguhan dengan Blender: `pip install --break-system-packages bpy` (wheel ~430 MB, Python 3.13),
>   lalu `python3 engine/shell3d.py episodes/<id>/shell.json` (contoh: episodes/ring-shuffle-3d). Render CPU ±7 s/frame
>   (11 s video ≈ 30 menit): jalankan di background, render `--preview 0,100,262` dulu dan LIHAT hasilnya.
>   Komposit: `python3 engine/compose3d.py episodes/<id>/comp.json` (latar video Pixabay + teks Luckiest Guy + audio).
> - Video lain tetap boleh pakai engine 2D, tapi latarnya pakai foto/video Pixabay (bukan latar kartun polos).
> - Pixabay video bisa diunduh (API `/api/videos/`, curl dengan User-Agent curl). Simpan potongan kecil (crop 9:16, 720x1280,
>   ≤12 s) di folder episode + metadata `.json` (id, pageURL, user). Jangan pakai musik Pixabay. Key hanya dari env PIXABAY_KEY.
> - Buffer create_post YouTube sekarang WAJIB `metadata.youtube.type: "short"`.
> - Format 3D berikutnya yang disiapkan: cup game varian lain (bukan cincin lagi), marble run/plinko 3D, domino/stacking fail,
>   "which box is heavier" fisika, hidden object 3D di atas video Pixabay. Format sama tetap maksimal 1x per 3 hari.

> **19 Nov 2026 (permintaan user, berlaku permanen): "jangan terlalu monoton".** Selain aturan README no. 5–10 dan 15–19, cek
> antrean 6 slot ke depan (bukan cuma video sebelahnya) sebelum menjadwalkan atau membuat batch:
> - Satu format (mis. translator, odd-one-out, plinko) maksimal 1x per 6 slot (3 hari) dan maksimal 2x per batch 7 video.
> - Nugget/kucing maksimal 3 dari 7 video. Sisanya karakter/objek/manusia lain (user tidak mau terpaku kucing).
> - Tiap batch minimal 2 format yang BELUM PERNAH tayang di channel (format baru di engine, bukan topik baru di format lama),
>   termasuk minimal 1 video berlatar foto Pixabay.
> - Gaya visual, mood musik, posisi teks dan pola judul: maksimal 2x per 6 slot.
> - Kalau antrean melanggar, geser urutan draf dulu. Kalau tetap melanggar, buat video pengganti di batch berikutnya.

> **16 Nov 2026 (keputusan user): cek data channel sendiri hanya lewat Buffer, jangan lewat Apify.** Apify khusus riset channel lain/tren.

Dokumen ini dibaca setiap kali rutinitas jalan. **Setiap run wajib memperbarui file ini dan `learnings.md`** kalau menemukan
cara kerja yang lebih baik, kesalahan baru, atau pelajaran dari data. Skill `aivooma-weekly` hanya menunjuk ke sini,
jadi perbaikan di sini langsung berlaku tanpa perlu mengubah skill.

## Keputusan user yang terkunci
- Channel YouTube AIVOOMA, penonton luar negeri (AS). Bahasa video, judul, deskripsi: Inggris.
- Channel Tiny Chaos = "life's little chaos, animated": 3 jenis video bergiliran (simulasi fisika berlabel relatable,
  puzzle/kuis visual, skit kartun) + pilar topik di NEW-CHANNEL.md. Semua dibuat 100% oleh Claude (keputusan user 13 Nov).
- Karakter kartun (Nugget dkk.) TIDAK terkunci (permintaan user 27 Okt: "jangan terpaku
  sama kucing nugget, harus update jika ada yang baru"). Ikuti aturan evolusi README.md no. 11–14: tiap batch minimal
  2 dari 7 video eksperimen baru (format/karakter/gaya/tren baru dari riset terbaru); data yang menentukan porsi.
  Semua desain orisinal, jangan meniru karakter channel lain.
- Tanpa dialog/narasi. Musik orisinal + efek suara + teks pendek.
- Video tidak boleh berulang (aturan inauthentic content YouTube). Aturan anti-ulang di README.md wajib.
- Semua otomatis. Buffer paket gratis (tidak upgrade).
- Jam tayang: 07:00 WIB (malam hari di AS), 1 video per hari.
- Konten untuk remaja/dewasa (meme, relatable), **madeForKids: false**.
- Kalau user memberi masukan baru, catat di file ini + learnings.md + dokumen project `claude/aivooma-riset-format.md`.

## ID penting
- Buffer org 6acfacf801a85ecc6480964d. Channel YouTube aktif Tiny Chaos (@tinychaosland): 6af7ee0462b70b94b027acfe.
- Metadata YouTube per posting: title (≤60 karakter), categoryId "23" (Comedy), privacy public, madeForKids false,
  isAiGenerated false (kartun 2D, bukan realistis), notifySubscribers true. `text` = deskripsi.
- Repo: michael241291/ai-vooma (publik). Video: https://raw.githubusercontent.com/michael241291/ai-vooma/main/episodes/<id>/<id>-v<ver>.mp4
- Dokumen project: claude/aivooma-riset-format.md.

## Batas Buffer (khusus AIVOOMA)
- Rutinitas ini hanya mengurus channel AIVOOMA (Tiny Chaos 6af7ee0462b70b94b027acfe). Selalu filter `channelIds` ke channel ini;
  jangan membaca, menghitung, mengubah, atau menghapus posting channel lain di org.
- AIVOOMA maksimal **3** posting scheduled (3 hari ke depan). Sisanya disimpan sebagai draf. Draf tidak dihitung Buffer.
- Paket gratis membatasi jumlah posting scheduled per org. Kalau penjadwalan ditolak karena batas, biarkan sebagai draf,
  jangan coba lagi hari itu, dan laporkan.

## BAGIAN 1 — Harian
1. `list_posts` org dengan `channelIds` = [AIVOOMA], status scheduled + draft + error.
2. Hitung scheduled AIVOOMA (A). Slot = 3 − A.
3. Ambil draf AIVOOMA urut dueAt. Jadwalkan (`edit_post` mode customScheduled, dueAt 07:00+07:00, saveToDraft false) sebanyak slot.
   `edit_post` memvalidasi ulang seluruh posting: WAJIB kirim juga text, assets [{video:{url}}] dan metadata.youtube lengkap
   (title, categoryId "23", privacy, madeForKids, isAiGenerated, notifySubscribers) dari `get_post`, kalau tidak ditolak.
  
   1 video per hari, hari kosong terdekat mulai besok. Kalau dueAt draf sudah lewat, geser ke hari kosong berikutnya.
4. Posting AIVOOMA berstatus error: laporkan alasannya. Error "daily posting limit for this channel has been reached"
   (pertama 19 Nov 19:00): pindahkan ke draf (edit_post saveToDraft true + customScheduled + dueAt baru, payload lengkap) di slot
   kosong yang tidak melanggar aturan 6 slot; jangan diunggah ulang hari itu. Kalau terjadi lagi, turunkan ke 1 video/hari (07:00)
   dan laporkan ke user.
5. Kalau draf AIVOOMA tersisa < 3: jalankan BAGIAN 2. Kalau hari ini Minggu (WIB): jalankan BAGIAN 2 hanya jika batch terakhir
   (commit "Batch N" di git log) berumur ≥4 hari; kalau lebih baru, cukup evaluasi + catat di learnings.md (batch tanpa data baru
   hanya memperpanjang antrean dan menunda keputusan berbasis data).
6. Laporan singkat (SendUserMessage): yang dijadwalkan, antrean draf, error.

## Cadangan kalau Apify kena batas bulanan ("Monthly usage hard limit exceeded")
- Jangan berhenti. Evaluasi pakai Buffer `list_posts` includeMetrics (catatan: metrik Buffer bisa basi, lihat metricsUpdatedAt)
  dan screenshot YouTube Studio dari user kalau ada. Riset tren pakai WebSearch/WebFetch (judul + views Shorts animasi bulan ini).
- Laporkan ke user bahwa kuota Apify habis dan kapan reset.
- Apify Free plan = $5 per siklus bulanan, siklus tanggal 12 → 11 (cek `https://api.apify.com/v2/users/me/limits` via ReadMcpResource server apify, field monthlyUsageCycle.endAt). Jangan coba lebih dari 1x per run kalau sudah ditolak.
- Jangan pernah upload ulang Short yang macet di 0 views (bisa dianggap spam); perbaiki di video berikutnya.

## Data views yang benar
- Buffer `views` = jumlah views (cepat terbarui), tanpa data viewed-vs-swiped/retensi. Kalau Windsor.ai punya akun YouTube
  AIVOOMA (get_connectors youtube, cari channel_title AIVOOMA), pakai get_data fields video, video_title, views,
  engaged_views, average_view_percentage, likes, shares, traffic_source. Analytics Windsor telat ±2 hari: video umur <48 jam
  bisa tampil 0, pakai video_view_count. Akun Windsor youtube lain (Intinya Aje) JANGAN dibaca.

## Analisis performa (WAJIB tiap run, dari Buffer saja)
- Cek `metricsUpdatedAt`: kalau metrik belum diperbarui sejak run sebelumnya, tulis "data basi" dan jangan ubah porsi berdasarkan angka lama.
- Tabel semua video Tiny Chaos yang sudah tayang: umur (jam), views, likes, like rate = likes/views, komentar.
- Bandingkan per JENIS (sim / puzzle / skit / format baru) memakai median like rate dan views pada umur ≥24 jam.
- Video "tembus" = > 3.000 views atau masih naik >20% dalam 24 jam setelah 48 jam. Catat apa yang beda (hook detik 0,
  topik, judul, durasi) di learnings.md.
- Porsi batch berikutnya mengikuti data: jenis dengan like rate tertinggi dapat 3 dari 7 slot, terendah maksimal 1,
  sisanya eksperimen. Video yang tembus dibuat lanjutannya sebagai SERI ("part 2"), bukan diulang mentah.
- Laporan harian ke user (Bahasa Indonesia, sekali) berisi tabel singkat + 1 kesimpulan + apa yang diubah.

## BAGIAN 2 — Mingguan (batch 7 video)
### Persiapan
- add_repo michael241291/ai-vooma (access push), clone ke /home/claude/ai-vooma. Baca README.md, engine/README.md,
  learnings.md, log.json, ideas.json.
- Pasang pycairo/numpy/pillow + font Luckiest Guy sesuai engine/README.md.

### 1. Evaluasi
- Kalau metrik Buffer masih 0 untuk video yang sudah tayang ≥3 hari, minta user screenshot YouTube Studio di laporan .
- Bandingkan eksperimen (log.json `experiment: true`, mis. Gravy si kalkun, format guess_choice) dengan median channel.
- Buffer `list_posts` channel AIVOOMA dengan includeMetrics (views, likes, comments) untuk video yang sudah tayang.
- **Data channel sendiri HANYA dari Buffer** (`list_posts` channelIds=[Tiny Chaos], includeMetrics). JANGAN scrape channel sendiri lewat Apify (keputusan user 16 Nov). Apify hanya untuk riset channel/tren orang lain.
- Isi `results` di log.json. Bandingkan per format, jenis twist, durasi, mood musik. Format dengan median views
  tertinggi dapat porsi lebih besar (tetap ≥3 format per minggu). Tulis pelajaran di learnings.md (paling baru di atas).

### 2. Riset tren (Apify)
- `streamers/youtube-scraper` searchQueries mis. "cat animation funny", "cute cat cartoon animation", "interactive animation cat",
  "relatable cat animation", "2d animation shorts", plus tema yang sedang ramai (musim/hari besar AS). maxResultsShorts 12,
  sortingOrder views, dateFilter month. Kalau hasil kosong, ulangi tanpa sortingOrder.
- Untuk 3–5 pemenang baru: aiVideoDescription true (murah) untuk membedah struktur per detik.
- Catat pola baru ke learnings.md dan tambah ide baru ke ideas.json (ubah ancaman/latar/twist, jangan menyalin persis).
- Riset juga di luar kucing: cari format/karakter/niche Shorts animasi yang sedang naik (bulan ini) dan belum dipakai channel.
  Hasilnya jadi minimal 2 video eksperimen per batch (aturan README no. 11). Kalau perlu karakter/gaya baru, buat di engine.

### 3. Rencana 7 video
- Pilih dari ideas.json. Aturan anti-ulang: situasi/ancaman/twist tidak pernah dipakai lagi; ≥3 format per 7 video,
  maksimal 3 per format; dua video berurutan beda format.
- Aturan anti-monoton (README.md no. 5–10, wajib dicek terhadap 7 video terakhir di log.json): dua video berurutan tidak
  boleh sama latar, mood musik pembuka, atau pola judul; satu latar/pola judul maksimal 2x per 7 video; hook, durasi,
  dan warna bervariasi; tiap batch minimal 1 hal baru di engine (latar/prop/efek/karakter sampingan/mood musik).
- Setiap video: hook di detik 0 (teks + situasi langsung terlihat), satu kejadian lucu, twist di akhir, ending yang bisa di-loop.
  Durasi 12–18 detik.

### 4. Produksi
- Tiny Chaos: sim → `engine/sims.py` (ring_drain) atau `engine/sims2.py` (plinko/duel/grow); bar race → `engine/race.py`; chat "X to different people" → `engine/chat.py`; puzzle → `engine/puzzle.py` (grid) atau `engine/games.py` (cup shuffle); skit → `engine/render.py` via make.py. Simpan config di `episodes/<id>/sim.json|puzzle.json|game.json`. Video sim/puzzle selalu punya punchline berlabel relatable, bukan bola generik.
- Cara tercepat: tulis `episodes/<id>/make.py` memakai `engine/build.py` (lihat contoh batch 2, mis. episodes/hide-gravy/make.py),
  jalankan untuk menghasilkan episode.json. Bisa juga menulis episode.json langsung (spesifikasi di engine/README.md). Boleh menambah prop/efek/latar baru di engine
  kalau cerita butuh, lalu catat di engine/README.md.
- Ikuti Creative v2 (README no. 15–20): frame 0 sudah puncak aksi, subjek besar, kamera bergerak/cut tiap 2–3 detik,
  bukan template judul-atas + kucing diam di tengah, 7–12 detik + loop, ada alasan komentar. Render `--frames 0 0.5 1.5 ...`
  dan tolak video yang frame 0–0.5 detiknya diam.
- Kamera: `fx/fy` hanya titik pusat zoom (tidak menggeser). Untuk menggeser pandangan pakai `px/py`.
- Split screen / spot-the-difference: pakai `panels` (engine/README.md batch 3).
- `--frames` dulu, LIHAT sheet.png: subjek terbaca, tidak terpotong, teks tidak menutupi aksi, urutan gambar benar.
- Render penuh, cek durasi dan level audio (tidak ada bagian sunyi > 1 detik kecuali disengaja).
- Efek suara baru hanya kalau benar-benar perlu (ElevenLabs sfx ±17 kredit/biji, generations_count 1); simpan ke assets/sfx
  dan daftar di engine/README.md. Jangan regenerate yang sudah ada.

### 5. Publish ke Buffer
- Update log.json (id, format, situation, twist, title, made, status) dan tandai ide terpakai di ideas.json.
- Hapus kf_*.png/sheet.png sebelum commit (sudah di .gitignore). git add, commit, push. Cek URL raw video → 200.
- Buffer `create_post` per video: channel AIVOOMA, schedulingType automatic, saveToDraft true, dueAt 07:00 WIB hari tayangnya,
  assets video URL raw, metadata youtube seperti di atas, text = deskripsi. BAGIAN 1 yang menjadwalkan.

### 6. Belajar
- Perbarui learnings.md, file ini (kalau prosedur berubah), dan claude/aivooma-riset-format.md (project).
- Laporan (SendUserMessage): 7 judul + tanggal tayang, hasil minggu lalu, pelajaran utama, kredit ElevenLabs terpakai, kendala.
