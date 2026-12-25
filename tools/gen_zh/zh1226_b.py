"""Review-15: bagian 3 Vocab (14 pilihan ganda + 6 isian). Soal baru, kata dari Vocab 32/34/36/38/40 (kata HSK 2 yang diajarkan minggu ini ditandai)."""
from zh1226_lib import *


def vocab():
    qs = []

    def Q(q, opts_hz, correct_note, others, tip, hz=True):
        opts = G(*opts_hz) if hz else opts_hz
        qs.append(mq(q, opts, 0, [correct_note] + others, tip))

    Q('“Dokter” dalam bahasa Mandarin adalah …', [S('医生'), S('先生'), S('学生'), S('老师')],
      'Benar. 医 = pengobatan, 生 = orang yang menekuninya: 医生 yī shēng. ' + E('我 在 医院 工作 ， 我 是 医生 。', '{我:Aku} {在:di} {医院:rumah sakit} {工作:bekerja}, {我:aku} {是:adalah} {医生:dokter}.'),
      ['先生 = tuan/bapak (sapaan pria) atau suami; bunyinya mirip tetapi suku pertama xiān. ' + E('王先生 在 公司 。', '{王先生:Tuan Wang} {在:ada di} {公司:perusahaan}.'),
       '学生 = pelajar; xué sheng. ' + E('我 是 学生 。', '{我:Aku} {是:adalah} {学生:pelajar}.'),
       '老师 = guru. ' + E('老师 在 学校 工作 。', '{老师:Guru} {在:di} {学校:sekolah} {工作:bekerja}.')],
      '医生 yī shēng (dokter), 先生 xiān sheng (tuan), 学生 xué sheng (pelajar): akhiran 生 sama, awalan membedakan arti.')
    Q('Hari ini perusahaan sangat ___. (sibuk)', [S('忙'), S('慢'), S('少'), S('远')],
      'Benar. 忙 máng = sibuk; kata sifat, tanpa 是. ' + E('我 今天 很 忙 。', '{我:Aku} {今天:hari ini} {很:sangat} {忙:sibuk}.'),
      ['慢 màn = pelan/lambat; bunyi mirip 忙 tetapi berakhir -n dan nada 4 (kata baru HSK 2 minggu ini). ' + E('请 说 慢 一点儿 。', '{请:Tolong} {说:bicara} {慢:pelan} {一点儿:sedikit}.'),
       '少 shǎo = sedikit; tidak cocok untuk “perusahaan sibuk”. ' + E('今天 人 很 少 。', '{今天:Hari ini} {人:orang} {很:sangat} {少:sedikit}.'),
       '远 yuǎn = jauh (kata baru HSK 2); bukan keadaan sibuk. ' + E('学校 离 我 家 很 远 。', '{学校:Sekolah} {离:dari} {我:rumahku} {家:} {很:sangat} {远:jauh}.')],
      '忙 máng (sibuk, nada 2, -ng) dan 慢 màn (pelan, nada 4, -n): dua perbedaan sekaligus, nada dan akhiran.')
    Q('Setelah pulang kerja, aku mau ___ sebentar di rumah. (beristirahat)', [S('休息'), S('上班'), S('学习'), S('写')],
      'Benar. 休息 xiū xi = beristirahat; 休息一下 = istirahat sebentar. ' + E('下班 了 ， 我 想 在 家 休息 一下 。', '{下班:Pulang kerja} {了:}, {我:aku} {想:ingin} {在:di} {家:rumah} {休息:istirahat} {一下:sebentar}.'),
      ['上班 = masuk kerja; kebalikan dari pulang kerja. ' + E('我 八 点 上班 。', '{我:Aku} pukul {八:delapan} {上班:masuk kerja}.'),
       '学习 = belajar; kegiatan, bukan istirahat. ' + E('我 在 家 学习 汉语 。', '{我:Aku} {在:di} {家:rumah} {学习:belajar} {汉语:bahasa Mandarin}.'),
       '写 = menulis; juga kegiatan. ' + E('我 想 写 汉字 。', '{我:Aku} {想:ingin} {写:menulis} {汉字:hanzi}.')],
      '休息 xiū xi: suku kedua netral. Kebalikan: 上班/工作 (bekerja). 下班 = pulang kerja, lalu 休息.')
    Q('“Tahun depan” dalam bahasa Mandarin adalah …', [S('明年'), S('去年'), S('今年'), S('明天')],
      'Benar. 明 = esok/berikutnya, 年 = tahun: 明年 míng nián. ' + E('明年 我 想 去 中国 。', '{明年:Tahun depan} {我:aku} {想:ingin} {去:pergi ke} {中国:Tiongkok}.'),
      ['去年 = tahun lalu. ' + E('去年 我 在 北京 。', '{去年:Tahun lalu} {我:aku} {在:di} {北京:Beijing}.'),
       '今年 = tahun ini. ' + E('今年 我 二十 岁 。', '{今年:Tahun ini} {我:aku} {二十:dua puluh} {岁:tahun}.'),
       '明天 = besok (hari), bukan tahun. ' + E('明天 我 休息 。', '{明天:Besok} {我:aku} {休息:libur}.')],
      '去 = lalu, 今 = ini, 明 = depan, lalu tambahkan 年 (tahun) atau 天 (hari): 去年/今年/明年, 昨天/今天/明天.')
    Q('Aku ___ huruf Mandarin sangat menarik. (merasa / menurutku)', [S('觉得'), S('知道'), S('看见'), S('认识')],
      'Benar. 觉得 jué de = merasa/menurutku, diikuti kalimat penuh. ' + E('我 觉得 汉字 非常 好玩儿 。', '{我:Aku} {觉得:merasa} {汉字:hanzi} {非常:sangat} {好玩儿:menarik}.'),
      ['知道 = tahu (fakta); tidak menyatakan pendapat. ' + E('我 知道 他 的 名字 。', '{我:Aku} {知道:tahu} {他:dia} {的:} {名字:nama}.'),
       '看见 = melihat; tidak dipakai untuk pendapat. ' + E('我 看见 小红 了 。', '{我:Aku} {看见:melihat} {小红:Xiao Hong} {了:}.'),
       '认识 = mengenal/berkenalan dengan orang atau huruf. ' + E('我 认识 这 个 字 。', '{我:Aku} {认识:mengenal} {这:huruf ini} {个:} {字:}.')],
      '觉得 = opini (menurutku), 知道 = fakta (tahu), 认识 = kenal, 看见 = melihat.')
    Q('Kamu ___ ponselku? (melihat, dan sudah terlihat)', [S('看见'), S('听见'), S('知道'), S('学习')],
      'Benar. 看见 kàn jiàn = melihat dan hasilnya sudah terlihat. ' + E('你 看见 我 的 手机 了 吗 ？', '{你:Kamu} {看见:melihat} {我:ponselku} {的:} {手机:} {了:} {吗:}?'),
      ['听见 = mendengar; bukan untuk benda yang dicari mata. ' + E('我 听见 他 说话 了 。', '{我:Aku} {听见:mendengar} {他:dia} {说话:bicara} {了:}.'),
       '知道 = tahu; “apakah kamu tahu ponselku” mengubah arti. ' + E('你 知道 他 在 哪儿 吗 ？', '{你:Kamu} {知道:tahu} {他:dia} {在:ada di} {哪儿:mana} {吗:}?'),
       '学习 = belajar; tidak cocok. ' + E('我 在 学习 汉字 。', '{我:Aku} {在:sedang} {学习:belajar} {汉字:hanzi}.')],
      '看见 / 听见: 见 menandai hasil (sudah terlihat / sudah terdengar). 看 saja hanya kegiatan melihat.')
    Q('“Selamat ulang tahun!” dalam bahasa Mandarin adalah …', [S('生日 快乐'), S('不客气'), S('再见'), S('对不起')],
      'Benar. 生日 (ulang tahun, kata baru HSK 2) + 快乐 (bahagia): 生日快乐! ' + E('小红 ， 生日 快乐 ！', '{小红:Xiao Hong}, {生日:ulang tahun} {快乐:selamat}!'),
      ['不客气 = sama-sama (membalas terima kasih). ' + E('谢谢 ！ 不客气 。', '{谢谢:Terima kasih}! {不客气:Sama-sama}.'),
       '再见 = sampai jumpa. ' + E('明天 见 ， 再见 ！', '{明天:Besok} {见:bertemu}, {再见:sampai jumpa}!'),
       '对不起 = maaf. ' + E('对不起 ， 我 来 晚 了 。', '{对不起:Maaf}, {我:aku} {来:datang} {晚:terlambat} {了:}.')],
      '快乐 kuài lè dipakai juga di 新年快乐 (selamat tahun baru). Jawaban balasan 谢谢 adalah 不客气.')
    Q('Aku ingin ___ ibuku sebuah buku sebagai hadiah. (memberi hadiah)', [S('送'), S('说'), S('买'), S('卖')],
      'Benar. 送 sòng (kata baru HSK 2) + penerima + benda. ' + E('我 想 送 妈妈 一 本 书 。', '{我:Aku} {想:ingin} {送:memberi} {妈妈:ibu} {一:satu} {本:buah} {书:buku}.'),
      ['说 shuō = berkata; bunyi mirip 送 tetapi s- vs sh-. ' + E('妈妈 说 ： “ 谢谢 ！ ”', '{妈妈:Ibu} {说:berkata}: “{谢谢:Terima kasih}!”'),
       '买 = membeli; harus 给 + penerima + 买 (给妈妈买一本书), bukan 买妈妈一本书. ' + E('我 想 给 妈妈 买 一 本 书 。', '{我:Aku} {想:ingin} {给:untuk} {妈妈:ibu} {买:membeli} {一:satu} {本:buah} {书:buku}.'),
       '卖 = menjual; arahnya terbalik dari 买. ' + E('商店 卖 水果 。', '{商店:Toko} {卖:menjual} {水果:buah}.')],
      '送 + orang + benda (langsung), tetapi 买 butuh 给: 送我一本书 / 给我买一本书.')
    Q('“Teh hijau” dalam bahasa Mandarin adalah …', [S('绿茶'), S('奶茶'), S('咖啡'), S('面条儿')],
      'Benar. 绿 lǜ = hijau, 茶 chá = teh (kata baru HSK 2). ' + E('我 想 喝 一 杯 绿茶 。', '{我:Aku} {想:ingin} {喝:minum} {一:satu} {杯:gelas} {绿茶:teh hijau}.'),
      ['奶茶 = teh susu; 奶 nǎi = susu. ' + E('请 给 我 两 杯 奶茶 。', '{请:Tolong} {给:beri} {我:aku} {两:dua} {杯:gelas} {奶茶:teh susu}.'),
       '咖啡 = kopi. ' + E('我 晚上 不 喝 咖啡 。', '{我:Aku} {晚上:malam} {不:tidak} {喝:minum} {咖啡:kopi}.'),
       '面条儿 = mi panjang; makanan, bukan minuman. ' + E('生日 的 时候 吃 面条儿 。', '{生日:Saat ulang tahun} {的:} {时候:} {吃:makan} {面条儿:mi}.')],
      '绿 lǜ (hijau) memakai ü. Pola nama minuman: warna/bahan + 茶: 绿茶, 奶茶.')
    Q('Memanggil pelayan dengan sopan: “___, 请问 洗手间 在 哪里？”', [S('不好意思'), S('对不起'), S('谢谢'), S('没关系')],
      'Benar. 不好意思 bù hǎo yì si = permisi / maaf (ringan), cocok untuk menarik perhatian orang. ' + E('不好意思 ， 我 想 问 一下 。', '{不好意思:Permisi}, {我:aku} {想:ingin} {问:bertanya} {一下:sebentar}.'),
      ['对不起 = maaf untuk kesalahan yang lebih serius. ' + E('对不起 ， 我 来 晚 了 。', '{对不起:Maaf}, {我:aku} {来:datang} {晚:terlambat} {了:}.'),
       '谢谢 = terima kasih; belum ada yang perlu disyukuri. ' + E('谢谢 你 ， 再见 。', '{谢谢:Terima kasih} {你:kamu}, {再见:sampai jumpa}.'),
       '没关系 = tidak apa-apa; jawaban terhadap maaf. ' + E('对不起 ！ 没关系 。', '{对不起:Maaf}! {没关系:Tidak apa-apa}.')],
      '不好意思 (kata baru HSK 2): suku 不 tetap bù karena sesudahnya nada 3 (好 hǎo).')
    Q('Di antara semua hidangan, ikan ___ enak. (paling)', [S('最'), S('很'), S('太'), S('就')],
      'Benar. 最 zuì (kata baru HSK 2) = paling, sebelum kata sifat: 最好吃. ' + E('这 个 鱼 最 好吃 。', '{这:Ikan ini} {个:} {鱼:} {最:paling} {好吃:enak}.'),
      ['很 = sangat; tidak membandingkan dengan hidangan lain. ' + E('这 个 鱼 很 好吃 。', '{这:Ikan ini} {个:} {鱼:} {很:sangat} {好吃:enak}.'),
       '太 = terlalu/sekali; biasanya berpasangan dengan 了. ' + E('这 个 鱼 太 好吃 了 ！', '{这:Ikan ini} {个:} {鱼:} {太:sekali} {好吃:enak} {了:}!'),
       '就 = kalau begitu / langsung; bukan tingkat perbandingan. ' + E('没有 面 ， 我 就 吃 饭 。', '{没有:Tidak ada} {面:mi}, {我:aku} {就:kalau begitu} {吃:makan} {饭:nasi}.')],
      '最 = tingkat paling tinggi: 最好吃 (paling enak), 最喜欢 (paling suka). Letaknya sebelum kata sifat atau kata kerja perasaan.')
    Q('“Bandara” dalam bahasa Mandarin adalah …', [S('机场'), S('机票'), S('酒店'), S('商店')],
      'Benar. 机 = pesawat, 场 = lapangan: 机场 jī chǎng (kata baru HSK 2). ' + E('我们 坐 地铁 去 机场 。', '{我们:Kami} {坐:naik} {地铁:MRT} {去:pergi ke} {机场:bandara}.'),
      ['机票 = tiket pesawat; 票 = tiket. ' + E('我 在 手机 上 买 机票 。', '{我:Aku} {在:di} {手机:ponsel} {上:atas} {买:membeli} {机票:tiket pesawat}.'),
       '酒店 = hotel. ' + E('我 在 酒店 住 三 天 。', '{我:Aku} {在:di} {酒店:hotel} {住:tinggal} {三:tiga} {天:hari}.'),
       '商店 = toko. ' + E('商店 里 有 水果 。', '{商店:Toko} {里:dalam} {有:ada} {水果:buah}.')],
      '机 (pesawat) + 场 (tempat) = bandara; 机 + 票 (tiket) = tiket pesawat. Kata dasarnya sama, belakangnya yang membedakan.')
    Q('Apel di toko ini ___: hanya tiga yuan dua buah. (murah)', [S('便宜'), S('贵'), S('远'), S('慢')],
      'Benar. 便宜 pián yi = murah (suku kedua netral). ' + E('这里 的 水果 很 便宜 。', '{这里:Di sini} {的:} {水果:buah} {很:sangat} {便宜:murah}.'),
      ['贵 = mahal; kebalikan dari murah. ' + E('机场 的 水果 很 贵 。', '{机场:Di bandara} {的:} {水果:buah} {很:sangat} {贵:mahal}.'),
       '远 = jauh (jarak), bukan harga. ' + E('酒店 离 机场 很 远 。', '{酒店:Hotel} {离:dari} {机场:bandara} {很:sangat} {远:jauh}.'),
       '慢 = pelan; bukan soal harga. ' + E('地铁 很 慢 。', '{地铁:MRT} {很:sangat} {慢:pelan}.')],
      '便宜 pián yi (murah) ↔ 贵 guì (mahal). Pasangan antonim membantu mengingat keduanya sekaligus.')
    Q('Toko oleh-oleh itu ___ banyak buah. (menjual)', [S('卖'), S('买'), S('给'), S('送')],
      'Benar. 卖 mài (nada 4) = menjual; subjeknya penjual (toko). ' + E('这 个 商店 卖 很 多 水果 。', '{这:Toko ini} {个:} {商店:} {卖:menjual} {很:sangat} {多:banyak} {水果:buah}.'),
      ['买 mǎi (nada 3) = membeli; subjeknya pembeli, bukan toko. ' + E('我 想 买 水果 。', '{我:Aku} {想:ingin} {买:membeli} {水果:buah}.'),
       '给 = memberi/untuk; tidak berarti menjual. ' + E('我 给 妈妈 买 茶 。', '{我:Aku} {给:untuk} {妈妈:ibu} {买:membeli} {茶:teh}.'),
       '送 = memberi sebagai hadiah (gratis). ' + E('朋友 送 我 一 本 书 。', '{朋友:Teman} {送:memberi} {我:aku} {一:satu} {本:buah} {书:buku}.')],
      '买 mǎi (nada 3, beli) dan 卖 mài (nada 4, jual): kebalikan arti, hanya beda nada. Ingat: 卖 tampak lebih “banyak” (ada 十) seperti penjual yang punya banyak barang.')
    mcq = dict(t='mcq', title='Pilihan ganda: kosakata minggu ini (soal baru)', instr='Kata dari tema pekerjaan, belajar Mandarin dan Tiongkok, ulang tahun dan hadiah, restoran, serta jalan-jalan. Beberapa kata baru HSK 2 yang diajarkan minggu ini ikut diuji dan ditandai di pembahasan. Opsi sudah diacak.', qs=qs)

    def add(q, ans, show, e, hint, tip): return dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip)
    fills = [
        add('我在公___工作。 (perusahaan; hanya karakter terakhir)', ['si', '司'], 'sī (司)', '公司 = perusahaan. ' + E('我 在 公司 工作 。', '{我:Aku} {在:di} {公司:perusahaan} {工作:bekerja}.'), 'perusahaan; hanzi atau pinyin', '司 sī (nada 1); 公 gōng (nada 1): dua nada 1 berurutan.'),
        add('我___汉字非常好玩儿。 (merasa; hanya karakter pertama)', ['jue', '觉'], 'jué (觉)', '觉得 = merasa. ' + E('我 觉得 汉语 很 好玩儿 。', '{我:Aku} {觉得:merasa} {汉语:bahasa Mandarin} {很:sangat} {好玩儿:menarik}.'), 'merasa; hanzi atau pinyin', '觉 jué (nada 2) dalam 觉得; dalam 睡觉 dibaca jiào.'),
        add('生日快___！ (bahagia; hanya karakter terakhir)', ['le', '乐'], 'lè (乐)', '快乐 = bahagia/selamat. ' + E('生日 快乐 ！', '{生日:Ulang tahun} {快乐:selamat}!'), 'bahagia; hanzi atau pinyin', '乐 lè (nada 4) dalam 快乐; dalam 音乐 dibaca yuè.'),
        add('请问，洗手___在哪里？ (kamar kecil; hanya karakter terakhir)', ['jian', '间'], 'jiān (间)', '洗手间 = toilet. ' + E('不好意思 ， 洗手间 在 哪里 ？', '{不好意思:Permisi}, {洗手间:toilet} {在:ada di} {哪里:mana}?'), 'ruang; hanzi atau pinyin', '间 jiān (nada 1): 房间, 洗手间, 时间.'),
        add('我在手机上买了机___。 (tiket; hanya karakter terakhir)', ['piao', '票'], 'piào (票)', '机票 = tiket pesawat. ' + E('我 买 了 一 个 机票 。', '{我:Aku} {买:membeli} {了:} {一:satu} {个:buah} {机票:tiket pesawat}.'), 'tiket; hanzi atau pinyin', '票 piào (nada 4): 机票, 车票, 电影票.'),
        add('酒店离地铁不___，走路十分钟。 (jauh)', ['yuan', '远'], 'yuǎn (远)', '不远 = tidak jauh. ' + E('酒店 离 机场 不 远 。', '{酒店:Hotel} {离:dari} {机场:bandara} {不:tidak} {远:jauh}.'), 'jauh; hanzi atau pinyin', '远 yuǎn (nada 3); kebalikannya 近 jìn (dekat, belum diajarkan).'),
    ]
    fill = dict(t='fill', title='Isian: kosakata minggu ini', instr='Ketik hanzi atau pinyin tanpa nada, lalu Periksa.', qs=fills)
    return [mcq, fill]
