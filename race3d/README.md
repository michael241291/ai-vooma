# race3d: lomba kelereng 3D untuk video panjang (16:9)

Satu video baru = benih (seed) baru, tetapi JANGAN hanya ganti seed. Tiap video wajib punya ruangan, aturan, monster, atau tema baru (kebijakan YouTube soal konten massal).

1. `npm i three@0.188 @dimforge/rapier3d-compat@0.21 playwright-core sharp flag-icons` (node_modules tidak di-commit), lalu `node flags.mjs` kalau gambar bendera belum ada.
2. Simulasi: `node sim.mjs <seed> 1,2,3,4,5,6,7,8,9,10,11,12,13 <dir>` (±5 detik). Coba 40-80 seed, pilih yang finalnya paling ketat (jarak juara 1 dan 2 di bawah 2, pemimpin sering berganti) dan tidak ada ruangan yang terlalu lama.
3. Susunan, kalimat Pip, tulisan: `node director.mjs <dir>` -> plan.json.
4. Cek gambar: `GW=640 node render.mjs <dir> 0 1 stills:/tmp/st 2,7,12,...` lalu LIHAT semuanya. Wajib cek: kamera di bawah lantai, kepala kucing tertutup benda, layar kosong, balon menutupi tulisan.
5. Render: `GW=1600 node render.mjs <dir> <dari> <sampai> out.mp4`. Satu proses memakai 1 inti, jadi jalankan 2 proses sekaligus. 6,4 menit video = ±65 menit.
6. Suara: `python3 audio.py <dir> out.wav` (musik asli dari kode, ±10 detik).
7. Gambar sampul: `node thumb.mjs out.jpg` (Zernio: field `thumbnail` di media item; channel harus sudah verifikasi nomor HP).
8. Unggah file besar: Zernio `media_get_media_presigned_url` lalu `curl -T` (berhasil dari shell), jadi tidak perlu GitHub dan tidak kena batas 100 MB.

Musuh, ruangan: `rooms.mjs`. Latar: `themes.js`. Kamera dan model kucing: `scene.js`. Papan peringkat, balon: `hud.js`.
