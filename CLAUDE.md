# Aturan suara audio (vocab-1)

Berlaku mulai 30 November 2026. Suara "Erika" dan "Nabila" TIDAK dipakai lagi (Reza menilainya aneh). Jangan pakai `tts/erika_voice.py`.

## Mandarin: Kokoro v1.1-zh (semua audio Mandarin: Listening, Pelafalan, Review)

- Kokoro v1.0 (`lang="cmn"`, zf_xiaoxiao dll.) terdengar tidak natural untuk Mandarin; jangan dipakai lagi.
- Pakai `tts/suara.py` (cara pasang ada di docstring-nya; model dari rilis GitHub sherpa-onnx `kokoro-multi-lang-v1_1`).
- Suara tetap: narator/guru `ZH_GURU` (sid 50), penutur wanita `ZH_WANITA` (sid 3), penutur pria `ZH_PRIA` (sid 60). Speed 0,8.
- Kata tunggal: tulis dengan titik di akhir, mis. `zh("老师。")`.

## Inggris: Kokoro v1.0 suara bawaan (semua audio Inggris)

- Listening: narator `af_heart`, penutur kedua `am_adam`. Tidak ada lagi selang-seling Nabila.
- Pelafalan/kata tunggal: WAJIB `en_kata(kata)` dari `tts/suara.py` (kata diucapkan dalam kalimat pembawa lalu dipotong). Jangan sintesis kata tunggal langsung: hasilnya terpotong atau ada bunyi tambahan.
- Kalimat: `en_kalimat(teks)`, speed 0,85.

## Format audio Pelafalan

- Tiap kata: kata, jeda 2 detik, kata lagi, jeda 2 detik. File "semua": tiap kata sekali diikuti jeda 2,2 detik.
- mp3 mono 24 kHz 48 kbps, dinormalisasi.
- Footer halaman menyebut mesin suara: "Kokoro TTS v1.1-zh (suara bawaan Mandarin)" atau "Kokoro TTS, suara bawaan af_heart".

## Cek otomatis sebelum push (disarankan)

- Jalankan ASR SenseVoice (sherpa-onnx, rilis GitHub `asr-models/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17`) pada kalimat Listening; teksnya harus cocok dengan transkrip. Untuk suku kata Mandarin tunggal ASR tidak bisa diandalkan, jadi cukup cek kalimat.

## Jepang: hanya VOICEVOX (tidak berubah)

- Semua audio Jepang pakai VOICEVOX saja. Kelas Jepang bernomor ganjil pakai 春日部つむぎ (style_id 8), bernomor genap pakai 四国めたん (style_id 2, ノーマル). Pasang VOICEVOX seperti di aturan tugas (unduh lewat curl dari rilis resmi di GitHub).
- Cantumkan kredit "VOICEVOX:春日部つむぎ" atau "VOICEVOX:四国めたん" di footer halaman dan di PDF.
- Jika VOICEVOX gagal dipasang, baru pakai Kokoro (jf_alpha) dan sebutkan di laporan akhir.

- Jangan unggah model suara asli (file `.pth` atau `.index`) ke repo ini. Repo ini publik.

## Level bahasa Inggris: minimal B2 (berlaku mulai 30 November 2026)

- Semua materi Inggris (Listening, Reading, Vocab, Grammar+Writing, Review, evaluasi) minimal level B2 (CEFR). Jangan buat materi A1, A2, atau B1 lagi, dan abaikan rencana "A1 sampai B2 bertahap per minggu" di tugas harian.
- Pakai kosakata, struktur kalimat, dan topik setingkat B2 atau lebih: teks lebih panjang dan padat, idiom dan phrasal verb, grammar seperti conditionals campuran, passive kompleks, reported speech, inversion, dan clause bertingkat. Level C1 boleh.
- Pembahasan soal tetap berbahasa Indonesia dan jelas.
