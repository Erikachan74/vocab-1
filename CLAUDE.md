# Aturan suara audio (vocab-1)

Audio kelas Mandarin dan Inggris memakai suara "Erika" (Kokoro yang disetel), bukan suara Kokoro bawaan.

- Resep suara: `tts/erika_voice.py` (membaca `tts/erika_voice.json`). Pakai: `from erika_voice import erika_voice` lalu `kok.create(teks, voice=erika_voice(kok), lang="cmn" atau "en-us", speed=0.8)`. Kecepatan Listening tetap seperti aturan sebelumnya (0,8 sampai 0,85).
- Berlaku untuk Mandarin dan Inggris saja. Jepang tetap seperti aturan di tugas (selang-seling Kokoro dan VOICEVOX).
- Dialog dua penutur: penutur kedua pakai suara Kokoro bawaan yang berbeda (misalnya zm_yunxi untuk Mandarin, am_adam untuk Inggris), supaya terdengar dua orang.
- Jika `erika_voice` gagal dimuat, pakai suara Kokoro bawaan dan sebutkan di laporan akhir.
- Jangan unggah atau salin model suara asli (file `.pth` atau `.index`) ke repo ini. Repo ini publik.
