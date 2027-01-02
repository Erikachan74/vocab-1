# Aturan suara audio (vocab-1)

Berlaku mulai 30 November 2026. Suara "Erika" dan "Nabila" TIDAK dipakai lagi (Reza menilainya aneh). Jangan pakai `tts/erika_voice.py`.

## Mandarin: Kokoro v1.1-zh (semua audio Mandarin: Listening, Pelafalan, Review)

- Kokoro v1.0 (`lang="cmn"`, zf_xiaoxiao dll.) terdengar tidak natural untuk Mandarin; jangan dipakai lagi.
- Pakai `tts/suara.py` (cara pasang ada di docstring-nya; model dari rilis GitHub sherpa-onnx `kokoro-multi-lang-v1_1`).
- Suara tetap: narator/guru `ZH_GURU` (sid 5), penutur wanita `ZH_WANITA` (sid 3), penutur pria `ZH_PRIA` (sid 60).
- Speed WAJIB 1,0 (bawaan `zh()`). Speed 0,8 atau 0,9 membuat bunyi tambahan dan nada kabur (teruji dengan ASR). Kesan lambat dibuat dengan jeda lebih panjang, bukan speed.
- Pelafalan Mandarin: tiap kata = kata (dengan titik, mis. `zh("老师。")`), jeda 1 detik, kalimat contoh pendek dari kartu, jeda 2,5 detik, kata lagi, jeda 2 detik. Suku kata tunggal tanpa konteks terdengar tidak jelas, jadi kalimat contoh wajib.
- Latihan nada: pakai kata nyata (妈妈, 麻烦, 马上, 骂人), bukan suku kata ma saja.

## Inggris: Kokoro v1.0 suara bawaan (semua audio Inggris)

- Listening: narator `af_heart`, penutur kedua `am_adam`. Tidak ada lagi selang-seling Nabila.
- Pelafalan/kata tunggal: WAJIB `en_kata(kata)` dari `tts/suara.py` (kata diucapkan dalam kalimat pembawa lalu dipotong). Jangan sintesis kata tunggal langsung: hasilnya terpotong atau ada bunyi tambahan.
- Kalimat: `en_kalimat(teks)`, speed 0,85.

## Format audio Pelafalan

- Inggris: tiap kata = kata, jeda 2 detik, kata lagi, jeda 2 detik. Mandarin: lihat format di atas. File "semua": tiap kata sekali (Mandarin: kata + kalimat contoh) diikuti jeda.
- mp3 mono 24 kHz 48 kbps, dinormalisasi.
- Footer halaman menyebut mesin suara: "Kokoro TTS v1.1-zh (suara bawaan Mandarin)" atau "Kokoro TTS, suara bawaan af_heart".

## Cek otomatis sebelum push (disarankan)

- Jalankan ASR SenseVoice (sherpa-onnx, rilis GitHub `asr-models/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17`) pada kalimat Listening; teksnya harus cocok dengan transkrip. Untuk suku kata Mandarin tunggal ASR tidak bisa diandalkan, jadi cukup cek kalimat.

## Jepang: Listening pakai Kokoro (berlaku mulai 7 Desember 2026)

- Reza menilai VOICEVOX untuk dialog Listening kaku, tanpa ekspresi, seperti dieja. Mulai kelas Jepang berikutnya, SEMUA audio Listening Jepang (cerita dan dialog) pakai Kokoro v1.0 lewat `ja()` di `tts/suara.py`: narator/penutur wanita `jf_alpha`, penutur pria `jm_kumo` (boleh `jf_tebukuro` atau `jf_nezumi` sebagai penutur wanita kedua). Speed 1,0.
- WAJIB lewat `ja()`: teks diubah dulu ke fonem dengan misaki (`pip install --break-system-packages "misaki[ja]"`) lalu `is_phonemes=True`. Teks mentah ke Kokoro dibaca espeak seperti bahasa Inggris dan hasilnya kacau (teruji ASR).
- Tulis teks dengan tanda baca (、。？) supaya jeda natural; kalimat sangat pendek (mis. "はい、またあした。") kadang salah baca, jadi gabungkan dengan kalimat lain atau cek ASR dan perbaiki.
- Cek ASR SenseVoice (bahasa ja) per kalimat seperti biasa; footer menyebut "Kokoro TTS, suara bawaan jf_alpha / jm_kumo". Kredit VOICEVOX tidak perlu di halaman Listening.
- Audio PELAFALAN Jepang (kata tunggal, tabel bunyi) tetap VOICEVOX (kelas ganjil 春日部つむぎ style_id 8, genap 四国めたん style_id 2) dengan kredit "VOICEVOX:<nama karakter>" di footer dan PDF, sampai Reza minta lain. Pasang VOICEVOX seperti di aturan tugas (curl dari rilis GitHub).
- Kelas Jepang yang sudah terbit (Listening 6 dan 10, Review 6) tidak diubah.

## Jepang: bacaan selalu tampil di bawah tiap teks (WAJIB, permintaan Reza 7 Desember 2026, berlaku seterusnya)

- Setiap teks Jepang yang tampil di halaman kelas dan PDF (kanji, hiragana, KATAKANA, atau romaji, termasuk kata di opsi soal, pembahasan, kartu kosakata, transkrip, contoh grammar, jawaban model Writing) WAJIB diikuti bacaannya langsung di bawahnya, selalu terlihat. Contoh: 日本 (ruby にほん) lalu baris "nihon"; katakana アメリカ lalu "amerika"; kata yang ditulis romaji "nihon" tetap diberi baris bacaan "nihon" di bawahnya, jangan dibiarkan tanpa bacaan.
- Bacaan = romaji (Hepburn, vokal panjang ditulis ō/ū atau oo konsisten satu kelas). Kanji tetap memakai furigana di atas dan romaji di bawah; katakana dan hiragana memakai romaji di bawah.
- Tombol Kana/Romaji boleh tetap ada, tapi baris bacaan di bawah teks tidak boleh hilang saat toggle dimatikan. Cek sebelum push: tidak ada teks Jepang tanpa baris bacaan di halaman maupun PDF.

- Jangan unggah model suara asli (file `.pth` atau `.index`) ke repo ini. Repo ini publik.

## Level bahasa Inggris: minimal B2 (berlaku mulai 30 November 2026)

- Semua materi Inggris (Listening, Reading, Vocab, Grammar+Writing, Review, evaluasi) minimal level B2 (CEFR). Jangan buat materi A1, A2, atau B1 lagi, dan abaikan rencana "A1 sampai B2 bertahap per minggu" di tugas harian.
- Pakai kosakata, struktur kalimat, dan topik setingkat B2 atau lebih: teks lebih panjang dan padat, idiom dan phrasal verb, grammar seperti conditionals campuran, passive kompleks, reported speech, inversion, dan clause bertingkat. Level C1 boleh.
- Pembahasan soal tetap berbahasa Indonesia dan jelas.

## Mandarin: acuan daftar HSK 3.0 (silabus 2025)

- Sumber acuan: repo `krmanik/HSK-3.0`, folder `New HSK (2025)/`. Ujian HSK 3.0 berlaku mulai 13 Desember 2026 dan memakai silabus 2025, yang menempatkan sekitar 41,5% kosakata di level berbeda dari standar 2021. Jadi level kata mengikuti daftar 2025, bukan ingatan atau daftar 2021.
- Ambil data sebelum membuat materi (GitHub dapat diakses dari sesi cloud):
  `git clone --depth 1 --filter=blob:none --sparse https://github.com/krmanik/HSK-3.0.git /tmp/hsk && cd /tmp/hsk && git sparse-checkout set "New HSK (2025)/HSK Grammar"` (file `hsk_all_words.json` ada di folder yang sama).
- `hsk_all_words.json`: kunci `hsk1` (300 kata), `hsk2` (202), `hsk3` (506), dan seterusnya; isinya hanya hanzi, tanpa pinyin atau arti. Pinyin dan arti tetap ditulis sendiri.
- Target mulai 2 Januari 2027 (permintaan Reza, berlaku seterusnya): HSK 1-3 dicampur. Kata dan kalimat boleh dari `hsk1`, `hsk2`, dan `hsk3`; tiap kelas mencampur level (kata HSK 2 dan 3 yang baru ditandai levelnya di kartu). Cek otomatis dengan skrip kecil sebelum push: semua kata harus ada di `hsk1`-`hsk3` atau sudah diajarkan, dan kata di atas HSK 3 ditandai 'tambahan'. Grammar: ambil butir dari `HSK Grammar/HSK 1.txt`, `HSK 2.txt`, `HSK 3.txt` dan sebut levelnya. Fase 1 (HSK 1 saja, 30 Nov-31 Des 2026) sudah selesai.
- Grammar: `HSK Grammar/HSK 1.txt` (atau `json/HSK 1.json`) memuat butir tata bahasa resmi per level. Pilih butir grammar kelas dari daftar itu dan sebut levelnya.
- Repo itu tidak mencantumkan lisensi data selain tautan ke dokumen resmi Kemendikbud Tiongkok. Pakai sebagai acuan; jangan salin daftar lengkapnya ke repo ini.

## Inggris: pola latihan ala English Exam Coach (B2)

Dipakai sebagai pola, bukan disalin (repo `OleksiiDotsenko/english-exam-coach`, MIT). Soal selalu orisinal.

- Tipe soal B2 (setara Cambridge B2 First) yang dipakai di Reading dan Grammar: multiple-choice cloze, open cloze (satu kata per celah), word formation, key word transformation (tulis ulang kalimat dengan kata yang diberikan, 2-5 kata, nilai 0/1/2), multiple choice teks panjang, gapped text (satu opsi lebih banyak dari jumlah celah), multiple matching, dan True/False/Not Given untuk informasi faktual (Yes/No/Not Given untuk pendapat penulis).
- Panjang teks: cloze 150-200 kata, teks panjang 500-700, gapped text 500-600. Hitung dengan `wc -w`, jangan menaksir; teks buatan hampir selalu terlalu pendek.
- Kunci jawaban disimpan di bagian "Pembahasan" dan semua pilihan dijelaskan, bukan hanya jawaban benar. Untuk soal Not Given, jelaskan apa persisnya yang tidak dikatakan teks.
- Writing: topik B2 berupa isu yang dikenal dengan sikap yang harus diambil; C1 lebih abstrak. Umpan balik (lewat chat, bukan halaman statis) memakai kriteria: content, communicative achievement, organisation, language. Urutan: taksiran sebagai rentang plus level CEFR, 3-5 perbaikan berbentuk "kalimat lu -> kalimat lebih baik", lalu satu paragraf contoh satu level di atasnya. Taksiran hanya perkiraan latihan.
- Katalog kesalahan (evaluasi Sabtu dan Minggu): catat tiap kesalahan Reza dengan tag `kategori/subtipe` (grammar: verb-form, article, preposition, word-order, clause, dst.; lexis: collocation, word-choice, register; discourse: cohesion; task: content-point, length) dan satu "poin" yang bisa diuji ulang dengan soal baru. Uji ulang poin yang sama dengan soal baru, bukan soal yang sama.
- Aturan penutupan: poin dianggap tuntas hanya setelah empat tes bersih berturut-turut. Dua kali bersih belum tuntas. Bila muncul lagi, buka kembali.

## Jepang: topik harus beragam, tidak hanya sekolah (permintaan Reza 7 Desember 2026, berlaku seterusnya)

- Topik kelas Jepang (Listening, Vocab, Grammar+Writing) jangan berkutat di sekolah dan kelas. Pilih situasi hidup sehari-hari yang beragam dan menarik, tetap di cakupan N5: makan di restoran dan konbini, belanja di toko dan pasar, naik kereta dan bus, tanya arah, hotel dan penginapan, cuaca dan musim, hobi (musik, film, olahraga, memasak, anime, game), hewan peliharaan, rumah dan kamar, kesehatan dan ke dokter, telepon dan janji, pesta dan hari libur, liburan dan oleh-oleh, pekerjaan sederhana, kafe dan minuman, festival dan tempat wisata.
- Cek kelas Jepang yang sudah ada di repo supaya topik tidak berulang; tiga cerita Listening dan lima dialog singkat dalam satu kelas juga harus beda tempat dan situasi (mis. restoran, stasiun, toko, rumah, taman), bukan semuanya di sekolah.
- Kosakata dan pola tetap bertahap (hanya kata yang sudah diajarkan atau diberi catatan "tambahan").

## Jepang: acuan data dan pola latihan (JLPT N5)

Dipilih dari topik GitHub `japanese-language`. Hanya sebagai acuan; tidak ada kode atau isi yang disalin.

- Validasi kosakata: `scriptin/jmdict-simplified` (JMdict, Kanjidic, Kradfile dalam JSON, rilis tiap Senin di halaman Releases GitHub). Sebelum push, cek tiap kata kelas: bacaan kana dan arti harus cocok dengan entri JMdict, dan kanji yang dipakai ada di Kanjidic. Kanjidic punya penanda level JLPT lama (skala 4 level; N5 kira-kira level 4), jadi cek dulu isinya sebelum dipakai sebagai batas N5.
- Lisensi: data JMdict/Kanjidic berlisensi CC BY-SA 4.0. Bila daftar atau arti diambil langsung dari data itu, cantumkan kredit "JMdict/Kanjidic (EDRDG), CC BY-SA 4.0" di footer halaman. Bila hanya dipakai untuk memeriksa, kredit tidak wajib.
- Level: tidak ada daftar resmi JLPT N5. Tetap di cakupan N5 yang lazim: hiragana, katakana, sekitar 100 kanji dasar, kosakata sehari-hari, partikel dasar, bentuk ます, kata sifat い/な, dan bentuk te. Tandai kata di luar N5 sebagai "tambahan".
- Pola soal (dari `SethClydesdale/genki-study-resources`, MIT; hanya jenis soalnya): isi partikel, ubah bentuk kata kerja/kata sifat, susun kalimat dari kepingan kata, pilih bacaan kanji, cocokkan kosakata. Soal dan kalimat tetap orisinal, bukan isi buku Genki.
- Partikel: `xinwu-yang/nippon` (catatan dalam bahasa Mandarin, tanpa folder N5) boleh dibaca sebagai bahan banding untuk penjelasan partikel を/に/で/が/は; penjelasan tetap ditulis sendiri dalam bahasa Indonesia.
- Hanya untuk inspirasi, jangan disalin: `lingdojo/kana-dojo` (AGPL-3.0, karena lisensinya menular ke repo ini).

## Mandarin: rujukan tambahan Mandarin Bean (pinyin, kelas kata, arti)

- Kosakata HSK 1-3 silabus 2025 dengan pinyin, kelas kata, dan arti Inggris: file `HSK_2025_kosakata_L1-L3_MandarinBean.txt` di Google Drive Reza (id `1qVnT7yZQzgqhPZLmqLx099svzVyYpOSM`; cari dengan judulnya bila id gagal). Dibuat dari PDF "New HSK Vocabulary Level 1/2/3" milik Mandarin Bean. Jangan unggah file ini atau isinya ke repo publik ini (hak cipta pihak lain).
- Cocok dengan daftar `krmanik/HSK-3.0`: HSK 1 persis sama (300 kata); HSK 2 dan 3 beda tipis karena kata bermakna ganda dicatat berbeda. Bila keduanya beda, daftar repo `krmanik/HSK-3.0` yang menang untuk level kata, dan file Drive untuk pinyin dan arti.
- Pinyin dan arti kata kelas diambil dari file Drive itu, lalu cek ulang dengan pengetahuan sendiri. Bila ada selisih, tulis catatan di laporan akhir.
- Grammar: halaman indeks `https://mandarinbean.com/new-hsk-grammar/` punya sub-halaman per level (HSK 1: `/new-hsk-1-grammar/`, 33 topik, mis. 会 vs 能, 不 vs 没, 了, 又/还/再, 的/地, 想/要, partikel 吗/呢/吧, pola 有 dan 是, perbandingan, angka, waktu, tanggal). Halaman itu tidak menyebut tahun silabus, jadi urutan "butir resmi" tetap dari `HSK Grammar/HSK 1.txt` di repo, dan topik Mandarin Bean dipakai sebagai ide pembahasan dan perbandingan yang sering membingungkan. Penjelasan dan contoh ditulis sendiri, bukan disalin dari situs.

## Jepang: rujukan level JLPT N5 (okjlpt / torresslol/jlpt-resources)

- Tidak ada daftar resmi JLPT N5 (JLPT berhenti menerbitkannya sejak 2010), jadi pakai rujukan ini sebagai patokan prioritas, bukan batas mutlak.
- `torresslol/jlpt-resources`, file `pdfs/en/JLPT-N5-High-Frequency-Vocab-145.pdf`: 145 kata N5 yang muncul di minimal 3 dari 4 ujian N5 lama (2010-2018), diurutkan menurut seringnya muncul, lengkap dengan bacaan kana, kelas kata, dan arti Inggris. Ambil dengan `git clone --depth 1 https://github.com/torresslol/jlpt-resources.git /tmp/jr`, lalu `pdftotext -layout`.
- Kata-kata di PDF itu didahulukan di kelas Vocab Jepang, sisanya dilengkapi kosakata N5 lazim lain. Daftar lengkap kosakata dan grammar N5 ada di `https://okjlpt.com/en/n5/vocab` dan `https://okjlpt.com/en/n5/grammar` (web; baca saja, jangan disalin).
- PDF itu hasil ekstraksi otomatis dan ada salah: entri `いる` diberi arti "to shoot (arrow)" (homograf 射る), padahal yang dimaksud N5 adalah いる "ada/berada". Selalu cek bacaan dan arti ke JMdict sebelum dipakai.
- Repo itu tidak mencantumkan lisensi. Jangan unggah PDF atau isi daftarnya ke repo publik ini.

## Jepang: daftar N5 Tanos (batas kosakata dan kanji)

- Daftar N5 yang paling umum dipakai: Tanos (tanos.co.uk/jlpt/jlpt5, Jonathan Waller, lisensi CC BY). Dipakai lewat konversi `Bluskyo/JLPT_Vocabulary` (MIT): `git clone --depth 1 https://github.com/Bluskyo/JLPT_Vocabulary.git /tmp/tanos`.
- File: `data/vocab/parsedData/n5_vocab_cleaned.csv` (kolom Kanji, Reading; sekitar 700 kata), `data/kanji/parsedData/n5_kanji.csv` (79 kanji, kolom Kanji). Tidak ada arti, jadi arti tetap dari JMdict. Di `JLPT_vocab_ALL.json` dan `JLPT_kanji_ALL.json` level memakai skala lama: 4 = N5.
- Peran: ini batas "N5" untuk kosakata dan kanji kelas Jepang. Kata kelas diprioritaskan dari 145 kata sering muncul (bagian sebelumnya), lalu dilengkapi dari daftar Tanos. Kata di luar Tanos ditandai "tambahan". Kanji di luar 79 kanji N5 ditulis dengan furigana atau kana.
- Beberapa kata punya beberapa bacaan di daftar ini (mis. 年, 生); cek bacaan yang dipakai ke JMdict.
- Kredit: bila daftar atau bagian daftar ditampilkan di halaman, cantumkan "Daftar JLPT: Jonathan Waller, tanos.co.uk (CC BY)" di footer. Bila hanya dipakai untuk memeriksa, kredit tidak wajib.

## Cek markup mentah sebelum push (WAJIB, berlaku mulai 1 Desember 2026)

- Halaman Listening menampilkan teks "Kenapa pilihanmu salah" (`data-why`) lewat `textContent`, jadi isinya WAJIB teks polos: hanzi/kana + pinyin/romaji dalam kurung. Jangan masukkan hasil `glyph()` atau `J()` (HTML) ke `why`. Di halaman Vocab dan Grammar (shell data) `why`, `show`, dan `e` dirender lewat `innerHTML`, jadi HTML boleh di sana.
- Sebelum push, jalankan `python3 tools/cek_markup.py <path-html> ...` pada semua halaman kelas hari itu. Skrip menjawab soal dengan salah, membuka semua pembahasan, lalu gagal (exit 1) bila ada `<span`, `class="`, `&nbsp;`, `&amp;`, atau penanda `{furigana}`/`[pinyin]` yang tampil sebagai teks.
- Tambahan: `pdftotext` PDF dan pastikan tidak ada `<span`, `class=`, atau `&nbsp;`.

## Pelafalan: bacaan dan arti wajib tampil (WAJIB, berlaku mulai 1 Desember 2026)

- Setiap kartu audio di tab Pelafalan (blok `pron`, termasuk pasangan bunyi mirip, hitungan, dan kata pembanding) WAJIB menampilkan, selalu terlihat (tidak bergantung tombol Kana/Romaji/Pinyin), bacaan dan arti tiap kata: Jepang romaji, Mandarin pinyin, Inggris IPA atau respelling. Isi lewat field `rd` pada item: `[[kata, bacaan, arti], ...]`, satu baris per kata (kata pembanding juga). Hanya kartu "Semua kata berurutan" yang boleh tanpa `rd`.
- Isi `rd` teks polos, bukan hasil `glyph()` atau `J()`.

## Pelafalan: tabel "Bunyi dan tekanan" wajib beraudio (WAJIB, berlaku mulai 2 Desember 2026)

- Reza bilang catatan tertulis saja membingungkan; dia butuh contoh cara ngomongnya. Setiap baris tabel "Bunyi dan tekanan yang perlu dijaga" (Inggris), tabel nada/pinyin (Mandarin), dan tabel bunyi/pitch accent (Jepang) WAJIB punya pemutar `<audio>` sendiri di barisnya (file `audio/<kelas>-fitur<N>.mp3`), bukan hanya teks.
- Isi audio tiap baris: narator menyebut fitur singkat (kalimat pendek, bahasa target), contoh kata diucapkan 2 kali dengan jeda 2 detik untuk menirukan, lalu kontras bila ada (mis. they/day, work/walk, wanted/burned). Kata tunggal Inggris lewat `en_kata()`; Mandarin dan Jepang ikuti aturan suara masing-masing.
- Cek ASR pada kalimat narator dan kata contoh seperti audio lain, lalu unggah mp3 ke Drive "Audio Listening" dengan penamaan biasa.

## Listening: 20 soal per kelas (WAJIB, permintaan Reza 4 Desember 2026; berlaku mulai kelas hari kerja Senin 7 Desember 2026)

Berlaku untuk Listening di ketiga bahasa (Mandarin, Inggris, Jepang); menggantikan aturan lama "satu dialog + 5 soal". Level tetap mengikuti aturan bahasanya (HSK 1, B2 ke atas, N5).

- **Bagian A, 3 cerita berbeda, 5 soal per cerita (15 soal).** Tiga cerita beda topik, tokoh, dan situasi (bukan tiga potongan satu cerita). Tiap cerita punya audio sendiri (`audio/l<N>-<kode>-s1.mp3`, `-s2`, `-s3`) dan lima soal: kira-kira 3 tersurat (detail disebut langsung) dan 2 tersirat (inferensi/pesan yang tidak diucapkan).
- **Bagian B, 5 dialog singkat, 1 soal per dialog (5 soal).** Tiap dialog 2-4 baris, topik berbeda satu sama lain dan berbeda dari tiga cerita, audio sendiri (`-d1.mp3` sampai `-d5.mp3`). Pesan yang ditanyakan boleh tersurat atau tersirat (minimal 2 dari 5 tersirat dan 2 tersurat); chip "Jenis soal" menyebut mana yang dipakai. Format mengikuti Listening 2 (short conversation).
- Total 20 soal, satu halaman: kartu per audio (Cerita 1, 2, 3, lalu Dialog 1-5), tiap kartu punya `<audio>` dan tautan "Unduh mp3". Skor dihitung per halaman (x dari 20); transkrip, grammar, dan vocabulary (terjemahan Indonesia, highlight Mandarin/Jepang) terbuka sesudah semua soal dijawab dan mencakup semua cerita dan dialog. Struktur HTML/JS template Listening 11 (`.pack`, `.qb`, `.shared`) bisa dipakai apa adanya: taruh semua kartu soal sebelum `.bar`.
- Aturan pembahasan, highlight warna, `data-why` teks polos, cek `cek_markup.py`, ASR SenseVoice per kalimat/dialog, dan PDF (kunci jawaban + pembahasan semua opsi) tetap berlaku untuk ke-20 soal. Pilihan jawaban Mandarin yang dibacakan memakai 一/二/三/四, bukan huruf A-D.
- Drive: tiap audio diunggah ke "Audio Listening" dengan NNN kelasnya, `_Part1` sampai `_Part8` (urutan: cerita 1-3, lalu dialog 1-5).
- Evaluasi Sabtu/Minggu: audio Listening pekan itu dipakai ulang; ambil 5 soal campuran (cerita dan dialog singkat), bukan hanya satu jenis.
- Waktu: kelas Listening jadi jauh lebih besar. Jika perlu, kerjakan bahasa kedua lewat sub-agent (fork) paralel seperti Jumat 4 Desember (generator Mandarin di `tools/gen_zh/`, PDF lewat `tools/buat_pdf.py`), dan tetap utamakan Mandarin, lalu Inggris, lalu Jepang.

## Inggris: Listening 25 soal (WAJIB, permintaan Reza 7 Desember 2026; berlaku untuk Listening Inggris berikutnya)

- Tambahan di atas aturan "20 soal": **Bagian C, 5 klip pendek, 1 soal per klip (5 soal)**, jadi total 25 soal. Tiap klip audionya hanya 10-15 detik (sekitar 28-35 kata; ukur durasinya), satu situasi pendek: pesan suara, pengumuman, iklan radio, instruksi kantor, atau dua baris percakapan. Topik berbeda satu sama lain dan dari cerita/dialog.
- Klip diputar sekali tanpa membacakan pertanyaan (pertanyaan dan pilihan ada di layar). Soal campuran tersurat dan tersirat (minimal 2 tersirat). Pembahasan semua opsi seperti soal lain. File `audio/l<N>-en-c1.mp3` sampai `-c5.mp3`; skor "x dari 25". Drive: lanjutkan `_Part9` sampai `_Part13`. Evaluasi akhir pekan boleh mengambil klip ini juga.
- Contoh: `tools/gen_en/en1207_l14_c.py` dan `en1207_l14_c_audio.py`. Hanya Inggris (Mandarin dan Jepang tidak berubah).

## Inggris: section Email Writing (WAJIB, permintaan Reza 7 Desember 2026; berlaku untuk kelas Inggris berikutnya)

- Tiap kelas Grammar+Writing Inggris punya tab tambahan "Email" (setelah tab Writing): panduan struktur email akademik (subject, salutation, opening, body, closing, sign-off), tangga register satu pesan di level B1/B2/C1/C2, tabel frasa per fungsi (ada kolom sehari-hari), pilihan ganda register/frasa (semua opsi dibahas), dan dua tugas Writing: satu B1-B2 (100-140 kata) dan satu C1-C2 (180-230 kata). Topik bebas, gaya academic English (dosen, pembimbing, konferensi, editor), ganti topik tiap kelas.
- Section ini BOLEH berlevel B1 sampai C2 (permintaan eksplisit Reza). Ini pengecualian dari aturan "minimal B2" hanya untuk section Email; materi Inggris lain tetap B2 ke atas.
- Writing email: cek mandiri (kata, subject, salam, permintaan sopan, penutup, tanpa kontraksi), contoh jawaban model, rubrik, dan tombol salin ke Claude. Cek `end` (diakhiri tanda baca) jangan dipakai, karena email berakhir dengan nama.
- Contoh: `tools/gen_en/en_email.py` (dipakai `en1207_gw_build.py`).

## Writing: 5 soal "Buat kalimat dari vocab hari ini" (WAJIB, permintaan Reza 8 Desember 2026; berlaku untuk kelas Grammar+Writing berikutnya di ketiga bahasa)

- Tiap kelas Grammar+Writing (Mandarin, Inggris, Jepang) menambahkan di tab Writing (atau tab sendiri "Kalimat Vocab" setelah Writing) bagian **5 soal membuat kalimat dari vocab yang sedang dipelajari**: ambil 5 kata dari kelas Vocab hari itu (bahasa dan tema yang sama), satu kata per soal. Kata yang dipilih beragam (kata kerja, kata benda, kata sifat/ungkapan) dan bukan kata yang sudah dipakai sebagai contoh di soal lain.
- Tiap soal: tampilkan kata target (Mandarin hanzi + pinyin + arti; Jepang kanji/kana dengan furigana + romaji di bawah + arti; Inggris kata + IPA/kelas kata + arti) dan konteks singkat dalam bahasa Indonesia (mis. "Ceritakan kamu sedang di restoran"). Reza menulis SATU kalimat dalam bahasa target yang memakai kata itu, dan boleh juga memakai pola grammar hari itu.
- Cek mandiri deterministik per soal: kata target muncul di kalimat, jumlah kata/karakter minimum (Inggris minimal 10 kata dan level B2+; Mandarin dan Jepang kalimat lengkap, HSK 1 / N5 sederhana), diakhiri tanda baca, hanya memakai kata yang sudah diajarkan (Mandarin: ada di daftar hsk1; Jepang: bila ada kata asing beri peringatan lembut), tanpa spasi/romaji kosong. Hasil cek ditampilkan sebagai centang per kriteria, bukan "benar/salah" mutlak, karena kalimat bebas.
- Setiap soal punya: contoh kalimat model (Mandarin dengan pinyin dan highlight warna; Jepang dengan furigana + romaji di bawah dan highlight; Inggris B2+), terjemahan Indonesia, catatan satu atau dua kalimat tentang pemakaian kata (kolokasi/posisi/partikel), dan satu kesalahan umum.
- Tombol "Salin untuk dikoreksi Claude": satu teks siap tempel berisi level, 5 kata target dan konteksnya, kalimat Reza, dan permintaan koreksi per kalimat (kesalahan + alasan, versi perbaikan, skor per kriteria, 3 catatan prioritas). Skor kelas tidak dihitung dari soal ini (tidak ada auto-grade jawaban bebas). Di PDF: 5 soal + garis tulis kosong + contoh kalimat model.
- Berlaku di samping tugas Writing yang sudah ada (paragraf pendek / email), bukan menggantikannya. Kelas yang sudah terbit tidak diubah kecuali Reza minta.
- Aturan lain tetap berlaku: highlight warna Mandarin/Jepang, romaji selalu di bawah teks Jepang, `data-why` teks polos, cek `cek_markup.py`, PDF.

## Backup Google Drive: pindah ke akun Drive baru (WAJIB, permintaan Reza 8 Desember 2026; berlaku untuk unggahan berikutnya)

- Repo ini publik: alamat email akun TIDAK ditulis di sini. Akun Drive tujuan yang baru dicatat di memori pribadi Reza (`/areas/kelas-pribadi.md`, baris tentang backup Drive; akun kerjanya, domain labivf). Akun lama (yang dipakai sampai kelas Selasa 8 Desember 2026, nomor terakhir 055) TIDAK dipakai lagi. Kelas yang sudah terunggah di akun lama tidak dipindah.
- Semua id folder di prompt tugas harian (folder utama, `2026-11`, `2026-12`, `Audio Listening`) milik akun LAMA: jangan dipakai. Di akun baru cari folder "Bahasa with Claude" dengan nama (search_files); bila belum ada, buat "Bahasa with Claude", lalu subfolder "YYYY-MM" dan "Audio Listening" di dalamnya. Penamaan NNN_YYYY-MM-DD_<Bahasa>_<Jenis>-<N> dan _PartN tetap; NNN dilanjutkan dari angka tertinggi di akun baru, atau dari 056 bila akun baru kosong.
- WAJIB cek akun yang terhubung sebelum mengunggah: `owner` pada hasil search_files/create_file (atau `includeRichMetadata`) harus akun baru dari memori. Bila pemiliknya akun lama (konektor Google Drive belum disambung ulang), atau memori tidak menyebut akun baru, JANGAN unggah. Lewati backup Drive, lanjutkan kelas lainnya, dan tulis di pesan akhir dan notifikasi: "Konektor Google Drive masih tersambung ke akun lama; hubungkan ulang dengan akun baru (Pengaturan > Konektor), lalu backup susulan."
- Jangan taruh isi sensitif pekerjaan Reza di file atau folder kelas; yang diunggah hanya file kelas yang sama dengan yang sudah publik di repo.

## Lembar tulis huruf (WAJIB, permintaan Reza 17 Desember 2026; berlaku mulai kelas Vocab Jumat 18 Desember 2026, Mandarin dan Jepang)

- Tiap kelas Vocab Mandarin dan Jepang menghasilkan satu PDF tambahan "lembar tulis" (latihan urutan goresan) berisi SEMUA huruf dari kosakata yang dipelajari hari itu (inti + pendukung/tambahan), satu halaman per huruf, urut kemunculan, tanpa duplikat dalam satu hari.
  - Mandarin: tiap hanzi dalam kata kelas itu (kata dua huruf, mis. 电话, jadi dua halaman: 电 dan 话).
  - Jepang: tiap kanji dalam kata kelas itu, ditambah karakter katakana pada kata katakana baru (mis. シャツ, レジ). Hiragana tidak dibuat per huruf kecuali kelas itu memang mengajarkan kana baru.
- Generator: `python3 tools/buat_lembar_tulis.py zh|ja <huruf...> -o <pdf> --meta <json>`; contoh pemakaian dari data Vocab: `tools/gen_zh/zh1217_tulis.py` dan `tools/gen_ja/ja1217_tulis.py` (salin dan ganti angka tanggal). Meta per huruf: `arti`, `contoh` (kata kelas hari itu; Jepang dengan romaji), Mandarin `pinyin` (dari kata, mis. 一 yì), Jepang `baca` (On/Kun romaji), `kategori`, `bushu` (otomatis dari KanjiVG bila kosong).
- Data: goresan Mandarin dari npm `hanzi-writer-data` dan `makemeahanzi` (Arphic Public License), nama goresan dari npm `cnchar` + `cnchar-order` (MIT; dicocokkan dengan 248 hanzi HSK 1, jumlah goresan sama semua); goresan Jepang dari KanjiVG (CC BY-SA 3.0, kredit di footer tiap halaman). Pasang dengan npm lewat skrip (otomatis, cache `LEMBAR_CACHE`). Jangan menyalin desain atau branding situs lain.
- Bacaan Jepang On/Kun ditulis sendiri lalu dicek ke JMdict/Kanjidic bila dapat diunduh (rilis `scriptin/jmdict-simplified`); bila tidak, catat di laporan akhir. Teks Jepang tetap diberi bacaan romaji (aturan bacaan di atas).
- Nama file: `vocab-<N>/<YYYY-MM>/vocab-<N>_<hari>_<tgl>_<bln>_<thn>_tulis.pdf` (build_index.py menautkannya sebagai "Lembar tulis"). Jangan commit file .html perantara. Pastikan PDF diraster dan diperiksa (tidak ada kotak kosong, jumlah halaman = jumlah huruf).
- Drive: unggah ke folder bulan dengan NNN yang sama dengan kelas Vocab itu: `NNN_YYYY-MM-DD_<Bahasa>_Vocab-<N>_Tulis.pdf`. Satu lembar per kelas, bukan per huruf. Tidak menambah skor atau soal.

## Jepang: latihan soal N5 sampai N3 (permintaan Reza 2 Januari 2027, berlaku seterusnya)

- Mulai 2 Januari 2027 kelas Jepang KHUSUS latihan soal ala JLPT (bukan kelas Listening/Vocab/Grammar biasa lagi), naik bertahap N5, lalu N4, lalu N3. Jenis folder: `tryout-N` (Try-out 1 N5, 2 N4, 3 N3 sudah terbit 2 Januari 2027). Latihan berikutnya memakai jenis `latihan-N`, satu set per hari Jepang, level bergilir N5, N4, N3 (bahasa Indonesia untuk pembahasan, soal orisinal).
- Bagian soal: 文字・語彙, 文法, 読解, dan 聴解 (Kokoro ja(), jf_alpha / jm_kumo / jf_tebukuro; ASR SenseVoice per kalimat). Semua aturan Jepang di atas tetap berlaku: romaji di bawah setiap teks, furigana, highlight warna per kata, pembahasan semua opsi, `cek_markup.py`, PDF.
- Level dan daftar kosakata: Tanos per level (`n5`, `n4`, `n3` di `Bluskyo/JLPT_Vocabulary`); kata di luar daftar ditandai 'tambahan'. JMdict tidak bisa diunduh dari sesi cloud (403), jadi bacaan dicek dengan pyopenjtalk dan catat di laporan.
- Jenis soal kanji (membaca/menulis) diganti soal arti kata karena furigana dan romaji selalu tampil.
