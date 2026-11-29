# Aturan suara audio (vocab-1)

Audio kelas Mandarin dan Inggris memakai suara "Erika" (Kokoro yang disetel), bukan suara Kokoro bawaan.

- Resep suara: `tts/erika_voice.py` (membaca `tts/erika_voice.json`). Pakai: `from erika_voice import erika_voice` lalu `kok.create(teks, voice=erika_voice(kok), lang="cmn" atau "en-us", speed=0.8)`. Kecepatan Listening tetap seperti aturan sebelumnya (0,8 sampai 0,85).
- Mandarin: suara Erika. Inggris: lihat aturan Listening Inggris di bawah. Erika dan Nabila tidak dipakai untuk Jepang.
- Dialog dua penutur: penutur kedua pakai suara Kokoro bawaan yang berbeda (misalnya zm_yunxi untuk Mandarin, am_adam untuk Inggris), supaya terdengar dua orang.
- Jika `erika_voice` gagal dimuat, pakai suara Kokoro bawaan dan sebutkan di laporan akhir.
- Jangan unggah atau salin model suara asli (file `.pth` atau `.index`) ke repo ini. Repo ini publik.

## Listening Inggris: suara Nabila selang-seling dengan Kokoro biasa

- Suara "Nabila" (Kokoro yang disetel mendekati rekaman teman Reza): `from erika_voice import nabila_voice`, lalu `voice=nabila_voice(kok)` dengan `lang="en-us"`.
- Untuk kelas Listening Inggris, pilih suara bergantian: kelas Listening Inggris bernomor ganjil pakai Nabila, bernomor genap pakai Kokoro biasa (af_heart untuk narator). Pakai nomor Listening di nama file. Listening 2 (Inggris) = Kokoro biasa, Listening 3 = Nabila, dan seterusnya.
- Audio Inggris selain Listening (misalnya Pelafalan di Vocab) tetap suara Erika.
- Jika `nabila_voice` gagal, pakai Kokoro biasa dan sebutkan di laporan akhir.

## Jepang: hanya VOICEVOX (menggantikan aturan selang-seling Kokoro/VOICEVOX di tugas)

- Semua audio Jepang pakai VOICEVOX saja, tidak lagi Kokoro. Kelas Jepang bernomor ganjil pakai 春日部つむぎ (style_id 8), bernomor genap pakai 四国めたん (style_id 2, ノーマル). Pasang VOICEVOX seperti di aturan tugas (unduh lewat curl dari rilis resmi di GitHub).
- Cantumkan kredit "VOICEVOX:春日部つむぎ" atau "VOICEVOX:四国めたん" di footer halaman dan di PDF.
- Jika VOICEVOX gagal dipasang, baru pakai Kokoro (jf_alpha) dan sebutkan di laporan akhir.
