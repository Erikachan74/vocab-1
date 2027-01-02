"""Try-out JLPT N3, bagian 文字・語彙 (35 soal): 問題1 cara baca kanji (8), 問題2 penulisan (5), 問題3 konteks (12), 問題4 parafrase (6), 問題5 pemakaian (4)."""
from jt3_lib import *


def TR(t): return '<div class="ir tr" lang="id">%s</div>' % t


def ul(t): return '<span class="ul">%s</span>' % J(t)


def U(before, target, after, tr):
    return '<div lang="ja">%s%s%s</div>%s' % (J(before) if before else '', ul(target), J(after) if after else '', TR(tr))


def B(sent, tr):
    """kalimat dengan celah ＿＿＿."""
    return '<div lang="ja">%s</div>%s' % (J(sent), TR(tr))


def goi():
    blocks = []
    # ------------------------------------------------ 問題1 bacaan kanji
    q = []
    q.append(mq(U('来月、大阪の支店に', '転勤', 'することになった。', 'Bulan depan aku akan dipindahtugaskan ke cabang Osaka.'),
        G('てんきん', 'てんぎん', 'でんきん', 'てんこん'), 0,
        ['Benar. ' + J('転勤') + ' = dipindahtugaskan ke kantor lain. 転 dibaca てん dan 勤 dibaca きん. ' + ex('来年、東京に転勤します。', 'Tahun depan aku pindah tugas ke Tokyo.'),
         '勤 dibaca きん (bukan ぎん), jadi bunyi kedua tidak bersuara. Bandingkan ' + J('出勤') + ' (berangkat kerja). ' + ex('毎朝八時に出勤します。', 'Tiap pagi aku berangkat kerja jam delapan.'),
         '転 dibaca てん, bukan でん; ' + J('でんきん') + ' bukan kata. ' + J('電気') + ' (でんき) adalah lampu atau listrik. ' + ex('電気をつけます。', 'Aku menyalakan lampu.'),
         '勤 bukan こん. Kata ' + J('てんこん') + ' tidak ada. Pasangan yang benar: 勤 = きん (' + J('勤務') + ' きんむ, bekerja).'],
        '勤 = きん: 転勤 てんきん, 出勤 しゅっきん, 勤務 きんむ.'))
    q.append(mq(U('レストランを', '予約', 'しておきました。', 'Aku sudah memesan tempat di restoran.'),
        G('よやく', 'ようやく', 'よあく', 'ゆやく'), 0,
        ['Benar. ' + J('予約') + ' = reservasi, memesan tempat. 予 = よ, 約 = やく. ' + ex('ホテルを予約します。', 'Aku memesan hotel.'),
         J('ようやく') + ' (akhirnya) adalah kata lain dengan bunyi mirip, tetapi ditulis kana atau 漸く. ' + ex('ようやく仕事が終わった。', 'Akhirnya pekerjaan selesai.'),
         '予 dibaca よ, bukan あ; ' + J('よあく') + ' bukan kata.',
         '予 dibaca よ, bukan ゆ; ' + J('ゆやく') + ' bukan kata.'],
        '予約 よやく (tanpa う) ≠ ようやく (akhirnya).'))
    q.append(mq(U('早く寝るのが、私の', '習慣', 'です。', 'Tidur cepat adalah kebiasaanku.'),
        G('しゅうかん', 'しゅかん', 'しゅうがん', 'じゅうかん'), 0,
        ['Benar. ' + J('習慣') + ' = kebiasaan. 習 = しゅう (vokal panjang), 慣 = かん. ' + ex('朝、散歩する習慣があります。', 'Aku punya kebiasaan jalan pagi.'),
         '習 dibaca しゅう (panjang), bukan しゅ. ' + J('しゅかん') + ' bukan kata.',
         '慣 dibaca かん, bukan がん. ' + J('習う') + ' (ならう) dan 習慣 satu kanji 習, tetapi bunyi gandanya tidak berubah.',
         '習 dibaca しゅう, bukan じゅう. Bandingkan ' + J('十') + ' (じゅう, sepuluh). ' + ex('十人います。', 'Ada sepuluh orang.')],
        '習 = しゅう: 習慣 しゅうかん, 練習 れんしゅう, 復習 ふくしゅう.'))
    q.append(mq(U('友達に本を', '届ける', '。', 'Mengantarkan buku kepada temanku.'),
        G('とどける', 'とどめる', 'ととのえる', 'とおける'), 0,
        ['Benar. ' + J('届ける') + ' = mengantarkan atau menyampaikan. ' + ex('荷物を家まで届けます。', 'Aku mengantarkan barang sampai ke rumah.'),
         J('とどめる') + ' (留める) = menahan atau menghentikan, bukan mengantar. ' + ex('車を道に留めます。', 'Aku menghentikan mobil di jalan.'),
         J('ととのえる') + ' (整える) = merapikan atau menyiapkan. ' + ex('部屋を整えます。', 'Aku merapikan kamar.'),
         J('とおける') + ' bukan kata bahasa Jepang.'],
        '届 = とど-: 届ける (mengantar), 届く (sampai).'))
    q.append(mq(U('先生に', '連絡', 'するのを忘れた。', 'Aku lupa menghubungi guru.'),
        G('れんらく', 'れんろく', 'れいらく', 'りんらく'), 0,
        ['Benar. ' + J('連絡') + ' = menghubungi, kontak. 連 = れん, 絡 = らく. ' + ex('あとで連絡します。', 'Nanti aku hubungi.'),
         '絡 dibaca らく, bukan ろく. Bandingkan ' + J('六') + ' (ろく, enam). ' + ex('六時に起きます。', 'Aku bangun jam enam.'),
         '連 dibaca れん, bukan れい. ' + J('れいらく') + ' bukan kata.',
         '連 dibaca れん, bukan りん. Jangan tertukar dengan ' + J('林') + ' (りん).'],
        '連絡 れんらく: 連 (れん) + 絡 (らく).'))
    q.append(mq(U('山の上からの', '景色', 'はすばらしかった。', 'Pemandangan dari atas gunung sangat indah.'),
        G('けしき', 'けいしき', 'げしき', 'けいしょく'), 0,
        ['Benar. ' + J('景色') + ' = pemandangan. Bacaan khusus: 景 = け, 色 = しき. ' + ex('窓から海の景色が見えます。', 'Dari jendela terlihat pemandangan laut.'),
         J('景') + ' di sini dibaca け, bukan けい; bentuk panjang けい ada di ' + J('景気') + ' (けいき, keadaan ekonomi). ' + ex('景気がいいです。', 'Ekonominya bagus.'),
         'Bunyi pertama tidak bersuara: け, bukan げ.',
         '色 dibaca しき di sini, bukan しょく; しょく ada di ' + J('食') + ' atau ' + J('特色') + '.'],
        '景色 けしき termasuk bacaan khusus; hafalkan bersama.'))
    q.append(mq(U('田舎で家族と', '暮らして', 'いる。', 'Aku hidup bersama keluargaku di desa.'),
        G('くらして', 'ぐらして', 'くらべて', 'からして'), 0,
        ['Benar. ' + J('暮らす') + ' = hidup, tinggal. 暮 = く-. ' + ex('東京で一人で暮らしています。', 'Aku hidup sendirian di Tokyo.'),
         'Bunyi pertama tidak bersuara: く, bukan ぐ.',
         J('くらべる') + ' (比べる) = membandingkan. ' + ex('二つを比べます。', 'Aku membandingkan keduanya.'),
         J('からす') + ' (枯らす) = membuat layu; bukan arti “hidup”.'],
        '暮らす くらす: jangan tertukar dengan 比べる くらべる.'))
    q.append(mq(U('今日は', '残業', 'で、帰りが遅くなった。', 'Hari ini ada lembur, jadi pulangnya larut.'),
        G('ざんぎょう', 'さんぎょう', 'ざんごう', 'ざんげょう'), 0,
        ['Benar. ' + J('残業') + ' = lembur. 残 = ざん, 業 = ぎょう. ' + ex('昨日は二時間残業しました。', 'Kemarin aku lembur dua jam.'),
         '残 dibaca ざん (bersuara). ' + J('産業') + ' (さんぎょう) = industri; kanjinya 産, bukan 残. ' + ex('産業が発達した。', 'Industrinya berkembang.'),
         '業 dibaca ぎょう (atau ごう di kata khusus), tetapi pada ' + J('残業') + ' bunyinya ぎょう.',
         J('げょう') + ' tidak ada; bunyi yang benar ぎょう.'],
        '業 = ぎょう: 残業 ざんぎょう, 授業 じゅぎょう, 卒業 そつぎょう.'))
    blocks.append(dict(t='mcq', title='Mondai 1 · Cara baca kanji (8 soal)', instr='Pilih cara baca yang tepat untuk kata yang digarisbawahi.', qs=q))

    # ------------------------------------------------ 問題2 penulisan
    q = []
    q.append(mq(U('海外での', 'けいけん', 'が、今の仕事に役立っている。', 'Pengalaman di luar negeri berguna untuk pekerjaanku sekarang.'),
        [JK(w, 'けいけん') for w in ('経験', '径験', '軽験', '経検')], 0,
        ['Benar. ' + J('経験') + ' = pengalaman. 経 (けい) + 験 (けん). ' + ex('経験を積みます。', 'Aku menambah pengalaman.'),
         '径 (けい) adalah “diameter”; bentuk 径 dan 経 mirip tetapi arti dan ejaan kata berbeda. ' + ex('半径は五センチです。', 'Jari-jarinya lima sentimeter.'),
         '軽 (かるい) artinya “ringan”. ' + ex('この箱は軽いです。', 'Kotak ini ringan.'),
         '検 (けん) ada di ' + J('検査') + ' (pemeriksaan); 経験 memakai 験 (ujian, pengalaman).'],
        '経験 = 経 (melewati) + 験 (mencoba): “pengalaman”.'))
    q.append(mq(U('私の', 'しゅみ', 'は写真をとることです。', 'Hobiku adalah memotret.'),
        [JK(w, 'しゅみ') for w in ('趣味', '起味', '越味', '趣未')], 0,
        ['Benar. ' + J('趣味') + ' = hobi. 趣 (しゅ) + 味 (み). ' + ex('趣味は料理です。', 'Hobiku memasak.'),
         '起 (おきる) artinya “bangun; terjadi”. ' + ex('六時に起きます。', 'Aku bangun jam enam.'),
         '越 (こえる) artinya “melewati”. ' + ex('山を越えます。', 'Aku melewati gunung.'),
         '未 (み) artinya “belum”; 味 (あじ, み) “rasa” memakai 口 di kiri.'],
        '趣 punya bagian 走 di kiri; 味 punya 口 di kiri. Jangan tertukar dengan 未.'))
    q.append(mq(U('台風のため、試合は', 'ちゅうし', 'になった。', 'Karena topan, pertandingan dibatalkan.'),
        [JK(w, 'ちゅうし') for w in ('中止', '中上', '仲止', '中正')], 0,
        ['Benar. ' + J('中止') + ' = pembatalan atau penghentian di tengah jalan. ' + ex('雨で遠足が中止になった。', 'Karena hujan, karyawisata dibatalkan.'),
         '上 (うえ) = atas; bentuk 止 dan 上 mudah tertukar. ' + ex('机の上に本があります。', 'Ada buku di atas meja.'),
         '仲 (なか) = hubungan; ada pada ' + J('仲間') + ' (teman). ' + ex('仲間と遊びます。', 'Aku bermain dengan teman.'),
         '正 (ただしい) = benar; ' + '中正 (ちゅうせい, netral) bukan jawaban di sini.'],
        '止 = とまる / やめる: 中止, 禁止, 止まる.'))
    q.append(mq(U('雨のため、運動会は来週に', 'えんき', 'された。', 'Karena hujan, pertandingan olahraga diundur ke pekan depan.'),
        [JK(w, 'えんき') for w in ('延期', '沿期', '廷期', '延斯')], 0,
        ['Benar. ' + J('延期') + ' = penundaan ke tanggal lain. 延 (えん) + 期 (き). ' + ex('会議が来月に延期された。', 'Rapatnya diundur ke bulan depan.'),
         '沿 (えん) ada pada ' + J('沿線') + ' (sepanjang jalur kereta), bukan penundaan. ' + ex('駅の沿線に住んでいます。', 'Aku tinggal di sepanjang jalur stasiun.'),
         '廷 (てい) ada pada ' + J('法廷') + ' (ruang sidang); bentuknya mirip 延 (えん) tetapi bukan kanji yang sama; 延 dipakai pada ' + J('延期') + '.',
         '斯 bukan kanji untuk 期; 期 (き) = masa.'],
        '延 = のびる / のばす (menunda, memanjangkan): 延期, 延長.'))
    q.append(mq(U('子どもを', 'そだてる', 'のは大変だ。', 'Membesarkan anak itu berat.'),
        [JK(w, 'そだてる') for w in ('育てる', '背てる', '肯てる', '青てる')], 0,
        ['Benar. ' + J('育てる') + ' = membesarkan, mendidik. ' + ex('花を育てています。', 'Aku menanam dan merawat bunga.'),
         '背 (せ) = punggung; ' + J('背中') + ' (せなか). ' + ex('背中が痛い。', 'Punggungku sakit.'),
         '肯 (こう) ada di ' + J('肯定') + ' (pengiyaan), bukan “membesarkan”.',
         '青 (あお) = biru. ' + ex('空が青いです。', 'Langitnya biru.')],
        '育 (いく) bagian bawahnya 月 (つき, bulan); pasangan kata: ' + J('教育') + ' (きょういく, pendidikan).'))
    blocks.append(dict(t='mcq', title='Mondai 2 · Penulisan kanji (5 soal)', instr='Pilih kanji yang tepat untuk kata hiragana yang digarisbawahi.', qs=q))

    # ------------------------------------------------ 問題3 konteks
    q = []
    q.append(mq(B('この電車は朝は＿＿＿で、座ることができない。', 'Kereta ini pada pagi hari penuh sesak, jadi tidak bisa duduk.'),
        G('満員', '満足', '満点', '満開'), 0,
        [J('満員') + ' = penuh (orang). Benar. ' + ex('バスは満員でした。', 'Busnya penuh.'),
         J('満足') + ' = puas. Tidak cocok untuk kereta. ' + ex('この仕事に満足しています。', 'Aku puas dengan pekerjaan ini.'),
         J('満点') + ' = nilai sempurna. ' + ex('テストで満点を取った。', 'Aku dapat nilai sempurna di ujian.'),
         J('満開') + ' = mekar penuh. ' + ex('桜が満開です。', 'Sakura mekar penuh.')],
        '満 + ○: 満員 (penuh orang), 満足 (puas), 満点 (nilai penuh), 満開 (mekar penuh).'))
    q.append(mq(B('体力を＿＿＿ために、毎朝走っている。', 'Supaya punya stamina, aku berlari tiap pagi.'),
        G('つける', 'ためる', 'のばす', 'かさねる'), 0,
        [J('体力をつける') + ' = membangun stamina. Benar. ' + ex('運動して体力をつけます。', 'Aku berolahraga untuk membangun stamina.'),
         J('ためる') + ' = menabung atau menimbun. ' + ex('お金をためています。', 'Aku menabung uang.'),
         J('のばす') + ' = memperpanjang. ' + ex('髪をのばしています。', 'Aku memanjangkan rambut.'),
         J('かさねる') + ' = menumpuk. ' + ex('本をかさねます。', 'Aku menumpuk buku.')],
        'Kolokasi: 体力をつける / 自信をつける / 力をつける.'))
    q.append(mq(B('新しい仕事の＿＿＿が早くて、先輩に驚かれた。', 'Aku cepat menangkap pekerjaan baru, jadi seniorku terkejut.'),
        G('覚え', '習い', '知り', '学び'), 0,
        [J('覚えが早い') + ' = cepat menangkap atau menghafal. Benar. ' + ex('弟は覚えが早いです。', 'Adikku cepat menangkap pelajaran.'),
         J('習い') + ' dipakai sebagai ' + J('習い事') + ' (les). Tidak ada ungkapan 習いが早い.',
         J('知り') + ' adalah bentuk sambung dari 知る; tidak dipakai dalam ungkapan ini.',
         J('学び') + ' = belajar (nomina), tetapi ungkapan yang lazim tetap 覚えが早い.'],
        '覚えが早い / 覚えが悪い: cepat atau lambat menangkap.'))
    q.append(mq(B('レポートの＿＿＿は来週の金曜日です。', 'Batas waktu laporannya hari Jumat pekan depan.'),
        G('締め切り', '出発', '予約', '中止'), 0,
        [J('締め切り') + ' = tenggat waktu. Benar. ' + ex('宿題の締め切りは明日です。', 'Tenggat PR itu besok.'),
         J('出発') + ' = berangkat. ' + ex('七時に出発します。', 'Aku berangkat jam tujuh.'),
         J('予約') + ' = reservasi. ' + ex('席を予約します。', 'Aku memesan kursi.'),
         J('中止') + ' = pembatalan. ' + ex('試合が中止になった。', 'Pertandingan dibatalkan.')],
        '締め切り = batas akhir pengumpulan; 出発 = berangkat.'))
    q.append(mq(B('駅前に新しいスーパーが＿＿＿した。', 'Supermarket baru dibuka di depan stasiun.'),
        G('オープン', 'キャンセル', 'ストップ', 'コピー'), 0,
        [J('オープンする') + ' = dibuka (toko baru). Benar. ' + ex('来月、新しい店がオープンします。', 'Bulan depan toko baru dibuka.'),
         J('キャンセル') + ' = membatalkan. ' + ex('予約をキャンセルした。', 'Aku membatalkan pesanan.'),
         J('ストップ') + ' = berhenti. ' + ex('車がストップした。', 'Mobilnya berhenti.'),
         J('コピー') + ' = menyalin. ' + ex('資料をコピーします。', 'Aku memfotokopi dokumen.')],
        'Katakana + する: オープンする, キャンセルする, コピーする.'))
    q.append(mq(B('病院で血液＿＿＿を受けた。', 'Di rumah sakit aku menjalani pemeriksaan darah.'),
        G('検査', '招待', '案内', '契約'), 0,
        [J('検査') + ' = pemeriksaan. Benar. ' + ex('検査の結果が出ました。', 'Hasil pemeriksaannya keluar.'),
         J('招待') + ' = undangan. ' + ex('友達を家に招待した。', 'Aku mengundang teman ke rumah.'),
         J('案内') + ' = pemandu, informasi. ' + ex('町を案内します。', 'Aku memandu keliling kota.'),
         J('契約') + ' = kontrak. ' + ex('新しい契約を結んだ。', 'Aku menandatangani kontrak baru.')],
        '血液検査 = tes darah; pasangan kata biasanya jelas dari 血液.'))
    q.append(mq(B('台風のため、運動会は来週に＿＿＿された。', 'Karena topan, pertandingan olahraga diundur ke pekan depan.'),
        G('延期', '短縮', '延長', '中断'), 0,
        [J('延期') + ' = penundaan ke tanggal lain. Benar karena “来週に”. ' + ex('旅行が延期された。', 'Perjalanannya ditunda.'),
         J('短縮') + ' = pemendekan. ' + ex('時間を短縮します。', 'Aku mempersingkat waktu.'),
         J('延長') + ' = perpanjangan waktu. Tidak cocok dengan “pindah ke pekan depan”. ' + ex('試合が延長された。', 'Pertandingannya diperpanjang.'),
         J('中断') + ' = terhenti di tengah. ' + ex('雨で工事を中断した。', 'Karena hujan, pekerjaan konstruksi dihentikan.')],
        '延期 = pindah tanggal; 延長 = tambah durasi.'))
    q.append(mq(B('私は彼の意見に＿＿＿です。', 'Aku setuju dengan pendapatnya.'),
        G('賛成', '成功', '完成', '成長'), 0,
        [J('賛成') + ' = setuju. Benar. ' + ex('その案に賛成です。', 'Aku setuju dengan usul itu.'),
         J('成功') + ' = sukses. ' + ex('実験が成功した。', 'Percobaannya berhasil.'),
         J('完成') + ' = selesai dibuat. ' + ex('新しい橋が完成した。', 'Jembatan baru selesai dibuat.'),
         J('成長') + ' = tumbuh, berkembang. ' + ex('子どもが成長した。', 'Anak itu bertumbuh.')],
        '～に賛成です = setuju dengan ～; lawannya 反対 (tidak setuju).'))
    q.append(mq(B('この店は＿＿＿が良いので、いつも客が多い。', 'Toko ini reputasinya bagus, jadi pelanggannya selalu banyak.'),
        G('評判', '判断', '評論', '批判'), 0,
        [J('評判がいい') + ' = reputasinya bagus. Benar. ' + ex('この店は評判がいいです。', 'Toko ini reputasinya bagus.'),
         J('判断') + ' = penilaian atau keputusan. ' + ex('自分で判断します。', 'Aku memutuskan sendiri.'),
         J('評論') + ' = kritik atau ulasan (tulisan). ' + ex('映画の評論を読む。', 'Aku membaca ulasan film.'),
         J('批判') + ' = kritik keras. ' + ex('政府を批判した。', 'Ia mengkritik pemerintah.')],
        '評判が良い / 悪い: reputasi bagus atau buruk.'))
    q.append(mq(B('新しい仕事に＿＿＿慣れてきた。', 'Aku mulai terbiasa dengan pekerjaan baru sedikit demi sedikit.'),
        G('だんだん', 'ぜったい', 'たしか', 'さっそく'), 0,
        [J('だんだん') + ' = sedikit demi sedikit. Benar, cocok dengan 慣れてきた. ' + ex('だんだん寒くなる。', 'Lama-lama jadi dingin.'),
         J('ぜったい') + ' = mutlak. ' + ex('ぜったい行きます。', 'Aku pasti pergi.'),
         J('たしか') + ' = seingatku. ' + ex('たしか月曜日でした。', 'Seingatku hari Senin.'),
         J('さっそく') + ' = segera. ' + ex('さっそく使ってみた。', 'Langsung kucoba pakai.')],
        'だんだん dipakai dengan perubahan yang berlangsung perlahan (〜てくる / 〜ていく).'))
    q.append(mq(B('両親と＿＿＿してから、会社を辞めることにした。', 'Aku memutuskan berhenti kerja setelah berunding dengan orang tuaku.'),
        G('相談', '予想', '解決', '発見'), 0,
        [J('相談する') + ' = berunding. Benar. ' + ex('先生に相談します。', 'Aku berkonsultasi dengan guru.'),
         J('予想') + ' = memperkirakan. ' + ex('結果を予想する。', 'Aku memperkirakan hasilnya.'),
         J('解決') + ' = menyelesaikan masalah. ' + ex('問題が解決した。', 'Masalahnya selesai.'),
         J('発見') + ' = menemukan. ' + ex('新しい星を発見した。', 'Ia menemukan bintang baru.')],
        '人と相談する: berunding dengan seseorang.'))
    q.append(mq(B('私は高いところが＿＿＿で、観覧車には乗れない。', 'Aku takut ketinggian, jadi tidak bisa naik bianglala.'),
        G('苦手', '下手', '未熟', '不満'), 0,
        [J('苦手') + ' = tidak suka atau kurang bisa menghadapi. Benar. ' + ex('数学が苦手です。', 'Aku lemah di matematika.'),
         J('下手') + ' = kurang terampil; dipakai untuk keterampilan, bukan rasa takut tempat tinggi. ' + ex('歌が下手です。', 'Aku kurang pandai menyanyi.'),
         J('未熟') + ' = belum matang. ' + ex('私はまだ未熟です。', 'Aku masih belum matang.'),
         J('不満') + ' = tidak puas. ' + ex('給料に不満があります。', 'Aku tidak puas dengan gaji.')],
        '〜が苦手: kurang suka atau sulit menghadapi ~.'))
    blocks.append(dict(t='mcq', title='Mondai 3 · Kata yang tepat untuk kalimat (12 soal)', instr='Pilih kata yang paling cocok untuk mengisi ＿＿＿.', qs=q))

    # ------------------------------------------------ 問題4 parafrase
    q = []
    q.append(mq(U('彼は毎日', 'こつこつ', '勉強している。', 'Ia belajar setiap hari.'),
        ['sedikit demi sedikit dengan tekun', 'dengan terburu-buru', 'sambil bersenang-senang', 'hanya saat ada waktu'], 0,
        ['Benar. ' + J('こつこつ') + ' = terus menerus dengan tekun, langkah demi langkah. ' + ex('こつこつお金をためた。', 'Aku menabung sedikit demi sedikit dengan tekun.'),
         'Bukan terburu-buru; kebalikannya. ' + ex('急いで歩きます。', 'Aku berjalan cepat.'),
         'Tidak menyebut kesenangan. こつこつ hanya soal ketekunan.',
         'こつこつ justru berarti rutin terus menerus, bukan hanya kalau sempat.'],
        'こつこつ + 〜する: melakukan sesuatu tekun dan berkelanjutan.'))
    q.append(mq(U('', 'やっと', '仕事が終わった。', 'Akhirnya pekerjaan selesai.'),
        ['ようやく (akhirnya, setelah lama)', 'すぐに (segera)', 'ちょうど (tepat)', 'かならず (pasti)'], 0,
        ['Benar. ' + J('やっと') + ' = akhirnya, setelah usaha atau penantian panjang; sinonim ' + J('ようやく') + '. ' + ex('やっと春になった。', 'Akhirnya musim semi tiba.'),
         J('すぐに') + ' = segera; tidak ada nuansa “setelah lama”. ' + ex('すぐに行きます。', 'Aku segera pergi.'),
         J('ちょうど') + ' = tepat. ' + ex('ちょうど三時です。', 'Tepat jam tiga.'),
         J('かならず') + ' = pasti. ' + ex('かならず連絡します。', 'Aku pasti menghubungi.')],
        'やっと = ようやく = akhirnya (setelah lama).'))
    q.append(mq(U('部屋がとても', '散らかって', 'いる。', 'Kamarnya sangat berantakan.'),
        ['barang-barang berserakan tidak rapi', 'tidak pernah dipakai sama sekali', 'luas dan terang', 'dingin dan gelap'], 0,
        ['Benar. ' + J('散らかる') + ' = berserakan, berantakan. ' + ex('部屋が散らかっている。', 'Kamarnya berantakan.'),
         'Tidak berhubungan dengan pemakaian. ' + ex('この部屋は使っていません。', 'Aku tidak memakai kamar ini.'),
         '散らかる tidak menggambarkan luas atau terang.',
         '散らかる tidak menggambarkan suhu atau cahaya.'],
        '散らかる (berantakan) ↔ 片付く (rapi).'))
    q.append(mq(U('', 'ミス', 'をして、先生に注意された。', 'Aku berbuat kesalahan dan ditegur guru.'),
        ['kesalahan', 'keterlambatan', 'pelajaran', 'penjelasan'], 0,
        ['Benar. ' + J('ミス') + ' = kesalahan, sinonim ' + J('間違い') + '. ' + ex('計算でミスをした。', 'Aku salah hitung.'),
         J('遅刻') + ' (ちこく) = terlambat masuk. ' + ex('遅刻しないでください。', 'Jangan terlambat.'),
         J('勉強') + ' (べんきょう) = belajar. ' + ex('毎日勉強します。', 'Aku belajar tiap hari.'),
         J('説明') + ' (せつめい) = penjelasan. ' + ex('先生が説明した。', 'Guru menjelaskan.')],
        'ミス = 間違い / 失敗 (kesalahan).'))
    q.append(mq(U('彼は', 'うっかり', '傘を忘れた。', 'Ia lupa membawa payung.'),
        ['karena kurang perhatian', 'dengan sengaja', 'dengan terburu-buru', 'karena sedih'], 0,
        ['Benar. ' + J('うっかり') + ' = lalai, tidak sengaja karena kurang hati-hati. ' + ex('うっかり鍵を忘れた。', 'Aku lalai dan lupa kunci.'),
         'Kebalikannya: sengaja disebut ' + J('わざと') + '. ' + ex('わざと遅れた。', 'Ia sengaja terlambat.'),
         'うっかり bukan soal terburu-buru.',
         'うっかり tidak berhubungan dengan perasaan sedih.'],
        'うっかり = tanpa sengaja karena lengah; わざと = sengaja.'))
    q.append(mq(U('駅で友達と', 'ばったり', '会った。', 'Aku bertemu temanku di stasiun.'),
        ['tanpa diduga', 'seperti yang dijanjikan', 'hampir setiap hari', 'dengan enggan'], 0,
        ['Benar. ' + J('ばったり') + ' = kebetulan tiba-tiba bertemu. ' + ex('町でばったり先生に会った。', 'Aku tak sengaja bertemu guru di kota.'),
         'Kalau sudah janji, dipakai ' + J('約束して') + ' atau ' + J('待ち合わせ') + '. ' + ex('駅で待ち合わせる。', 'Bertemu di stasiun sesuai janji.'),
         'Frekuensi dinyatakan ' + J('よく') + ' atau ' + J('毎日') + '. ' + ex('毎日会います。', 'Kami bertemu tiap hari.'),
         'ばったり tidak menggambarkan perasaan enggan.'],
        'ばったり会う = bertemu tanpa rencana.'))
    blocks.append(dict(t='mcq', title='Mondai 4 · Kata atau frasa dengan arti terdekat (6 soal)', instr='Pilih arti yang paling dekat dengan kata yang digarisbawahi.', qs=q))

    # ------------------------------------------------ 問題5 pemakaian
    q = []
    q.append(mq('Pakai ' + J('うっかり') + ' dengan tepat: pilih kalimat yang benar.' + TR('Mana kalimat yang memakai うっかり dengan benar?'),
        G('電車の中でうっかり寝てしまって、駅を乗り過ごした。', '彼はうっかり毎日ジョギングを続けている。', 'うっかりな気持ちで結婚を決めた。', '荷物をうっかり丁寧に運んだ。'), 0,
        ['Benar. Tertidur tanpa sengaja lalu melewatkan stasiun: うっかり = lalai. ' + ex('うっかり傘を忘れた。', 'Aku lalai dan lupa payung.'),
         'Salah. うっかり tidak cocok dengan kegiatan yang disengaja dan rutin (毎日続けている). Gunakan ' + J('こつこつ') + ' untuk “rutin dengan tekun”.',
         'Salah. うっかり adalah adverbia (lalai), bukan kata sifat な; tidak bisa jadi うっかりな気持ち.',
         'Salah. 丁寧に (dengan hati-hati) bertentangan dengan うっかり (lalai).'],
        'うっかり + kata kerja tindakan yang dilakukan tanpa sadar: 忘れる, 間違える, 寝てしまう.'))
    q.append(mq('Pakai ' + J('目立つ') + ' dengan tepat: pilih kalimat yang benar.' + TR('Mana kalimat yang memakai 目立つ dengan benar?'),
        G('赤いコートを着ていたので、人ごみの中でもすぐに目立った。', '彼は目立って、宿題を忘れた。', '駅が目立って、道を調べた。', '朝ごはんを目立って食べた。'), 0,
        ['Benar. 目立つ = menonjol, mencolok. Mantel merah mencolok di keramaian. ' + ex('彼は背が高くて目立つ。', 'Ia tinggi jadi mencolok.'),
         'Salah. 目立って tidak menjelaskan sebab lupa PR; maknanya menonjol, bukan “tanpa sengaja”.',
         'Salah. 目立つ tidak dipakai untuk mencari jalan.',
         'Salah. 目立つ tidak dipakai untuk kegiatan makan.'],
        '目立つ = mencolok (subjek: orang atau benda yang terlihat jelas).'))
    q.append(mq('Pakai ' + J('偶然') + ' dengan tepat: pilih kalimat yang benar.' + TR('Mana kalimat yang memakai 偶然 dengan benar?'),
        G('駅で偶然、昔の先生に会った。', '彼は偶然毎日練習している。', '偶然に考えてから決めた。', '毎日、偶然に六時に起きる。'), 0,
        ['Benar. 偶然 = kebetulan. Bertemu guru lama tanpa rencana. ' + ex('偶然、同じ店に入った。', 'Kebetulan kami masuk toko yang sama.'),
         'Salah. Latihan harian tidak “kebetulan”.',
         'Salah. Memutuskan setelah berpikir bukan kebetulan.',
         'Salah. Kebiasaan tetap (毎日) tidak cocok dengan kebetulan.'],
        '偶然 = kebetulan; lawannya 必ず / わざと.'))
    q.append(mq('Pakai ' + J('せっかく') + ' dengan tepat: pilih kalimat yang benar.' + TR('Mana kalimat yang memakai せっかく dengan benar?'),
        G('せっかく京都に来たのだから、有名なお寺を見て帰りたい。', 'せっかく宿題をしなかったので、先生に怒られた。', '雨が降るので、せっかく傘を持っていく。', 'せっかく風邪を引いて、学校を休んだ。'), 0,
        ['Benar. せっかく = “sudah susah payah / kesempatan berharga”; cocok dengan 来たのだから. ' + ex('せっかくの休みだから、出かけよう。', 'Sayang kalau libur yang langka ini disia-siakan, ayo pergi.'),
         'Salah. Tidak mengerjakan PR bukan usaha yang “sudah susah payah”.',
         'Salah. Membawa payung karena hujan adalah hal biasa, bukan kesempatan berharga.',
         'Salah. Masuk angin bukan kesempatan atau usaha yang disayangkan.'],
        'せっかく + 〜のだから / 〜のに: sudah susah payah, sayang kalau tidak dimanfaatkan.'))
    blocks.append(dict(t='mcq', title='Mondai 5 · Cara pemakaian kata (4 soal)', instr='Pilih kalimat yang memakai kata di soal dengan benar.', qs=q))
    return blocks
