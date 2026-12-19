"""Review-13: bagian 3 Vocab (14 pilihan ganda + 6 isian). Soal baru, kata dari Vocab 22/24/26/28/30 (kata berbeda dari Review 11)."""
from zh1220_lib import *


def vocab():
    qs = []

    def Q(q, opts_hz, correct_note, others, tip, hz=True):
        opts = G(*opts_hz) if hz else opts_hz
        qs.append(mq(q, opts, 0, [correct_note] + others, tip))

    Q('“Rumah sakit” dalam bahasa Mandarin adalah …', [S('医院'), S('学校'), S('饭店'), S('书店')],
      'Benar. 医 = pengobatan, 院 = gedung/lembaga. ' + E('我 想 去 医院 看病 。', '{我:Aku} {想:ingin} {去:pergi ke} {医院:rumah sakit} {看病:berobat}.'),
      ['学校 = sekolah. ' + E('我 在 学校 上课 。', '{我:Aku} {在:di} {学校:sekolah} {上课:masuk kelas}.'),
       '饭店 = restoran/hotel. ' + E('我们 在 饭店 吃饭 。', '{我们:Kami} {在:di} {饭店:restoran} {吃饭:makan}.'),
       '书店 = toko buku. ' + E('书店 里 有 很 多 书 。', '{书店:Toko buku} {里:dalam} {有:ada} {很:sangat} {多:banyak} {书:buku}.')],
      '院 yuàn muncul di 医院; 店 diàn di 饭店 dan 书店.')
    Q('Aku lelah, ingin ___ sebentar. (beristirahat)', [S('休息'), S('睡觉'), S('上课'), S('看病')],
      'Benar. 休息 xiū xi = beristirahat (tanpa harus tidur). ' + E('你 太 忙 了 ， 休息 一下 吧 。', '{你:Kamu} {太:terlalu} {忙:sibuk} {了:}, {休息:istirahat} {一下:sebentar} {吧:ya}.'),
      ['睡觉 = tidur; bisa, tetapi artinya lebih spesifik daripada “beristirahat”. ' + E('我 十 点 睡觉 。', '{我:Aku} pukul {十:sepuluh} {睡觉:tidur}.'),
       '上课 = masuk kelas; bukan istirahat. ' + E('我们 八 点 上课 。', '{我们:Kami} pukul {八:delapan} {上课:masuk kelas}.'),
       '看病 = berobat; bukan istirahat. ' + E('他 去 医院 看病 。', '{他:Dia} {去:pergi ke} {医院:rumah sakit} {看病:berobat}.')],
      '休息 xiū xi: suku kedua netral (tanpa nada). 休息一下 = istirahat sebentar.')
    Q('“Tidur” dalam bahasa Mandarin adalah …', [S('睡觉'), S('做饭'), S('吃饭'), S('起床')],
      'Benar. 睡觉 shuì jiào (睡觉 adalah kata kerja terpisah: 睡了一个觉 juga mungkin). ' + E('晚上 我 十 一|yī 点 睡觉 。', '{晚上:Malam} {我:aku} pukul {十一:sebelas} {睡觉:tidur}.'),
      ['做饭 = memasak. ' + E('妈妈 在 家 做饭 。', '{妈妈:Ibu} {在:di} {家:rumah} {做饭:memasak}.'),
       '吃饭 = makan. ' + E('中午 我 在 饭店 吃饭 。', '{中午:Siang} {我:aku} {在:di} {饭店:restoran} {吃饭:makan}.'),
       '起床 = bangun tidur (kebalikan tidur). ' + E('我 六 点 起床 。', '{我:Aku} pukul {六:enam} {起床:bangun}.')],
      '睡 shuì (tidur) berbeda dari 水 shuǐ (air): nadanya 4 vs 3.')
    Q('“Kamar” dalam bahasa Mandarin adalah …', [S('房间'), S('教室'), S('电影院'), S('医院')],
      'Benar. 房间 fáng jiān. ' + E('我 的 房间 里 有 桌子 。', '{我:Kamarku} {的:} {房间:} {里:dalam} {有:ada} {桌子:meja}.'),
      ['教室 = ruang kelas. ' + E('老师 在 教室 里 。', '{老师:Guru} {在:ada di} {教室:ruang kelas} {里:dalam}.'),
       '电影院 = bioskop. ' + E('我们 去 电影院 看 电影 。', '{我们:Kami} {去:pergi ke} {电影院:bioskop} {看:menonton} {电影:film}.'),
       '医院 = rumah sakit. ' + E('医院 在 学校 后边 。', '{医院:Rumah sakit} {在:ada di} {学校:sekolah} {后边:belakang}.')],
      '房间 (di rumah) vs 教室 (di sekolah). 间 jiān juga muncul di 时间.')
    Q('“Ponsel” dalam bahasa Mandarin adalah …', [S('手机'), S('电话'), S('电视'), S('电脑')],
      'Benar. 手 = tangan, 机 = mesin: “mesin genggam”. ' + E('我 的 手机 在 桌子 上 。', '{我:Ponselku} {的:} {手机:} {在:ada di} {桌子:meja} {上:atas}.'),
      ['电话 = telepon (sebagai sistem atau nomor). ' + E('你 的 电话 是 多少 ？', '{你:Kamu} {的:} {电话:telepon} {是:adalah} {多少:berapa}?'),
       '电视 = televisi. ' + E('爸爸 在 看 电视 。', '{爸爸:Ayah} {在:sedang} {看:menonton} {电视:TV}.'),
       '电脑 = komputer. ' + E('我 在 电脑 上 写 汉字 。', '{我:Aku} {在:di} {电脑:komputer} {上:atas} {写:menulis} {汉字:hanzi}.')],
      '手机 shǒu jī: 机 jī juga ada di 飞机. 电 diàn + 话/视/脑 menghasilkan kata yang berbeda.')
    Q('Hari ini cuacanya ___, aku mau minum es. (panas)', [S('热'), S('冷'), S('忙'), S('高兴')],
      'Benar. 热 rè = panas. ' + E('今天 天气 很 热 ， 我 想 喝 水 。', '{今天:Hari ini} {天气:cuaca} {很:sangat} {热:panas}, {我:aku} {想:ingin} {喝:minum} {水:air}.'),
      ['冷 = dingin; kebalikan 热. ' + E('外边 很 冷 ， 我 想 回 家 。', '{外边:Di luar} {很:sangat} {冷:dingin}, {我:aku} {想:ingin} {回:pulang} {家:rumah}.'),
       '忙 = sibuk, bukan soal suhu. ' + E('我 今天 很 忙 。', '{我:Aku} {今天:hari ini} {很:sangat} {忙:sibuk}.'),
       '高兴 = senang, bukan soal cuaca. ' + E('我 很 高兴 。', '{我:Aku} {很:sangat} {高兴:senang}.')],
      '热 rè (panas) dan 冷 lěng (dingin) sama-sama kata sifat; bisa langsung memakai 很 tanpa 是.')
    Q('Naik taksi ke bioskop memakan waktu dua puluh ___.', [S('分钟'), S('小时'), S('点'), S('号')],
      'Benar. 分钟 = menit (lama waktu singkat). ' + E('坐 出租车 要 二十 分钟 。', '{坐:Naik} {出租车:taksi} {要:memakan} {二十:dua puluh} {分钟:menit}.'),
      ['小时 = jam (lama); “dua puluh jam” tidak masuk akal untuk taksi. ' + E('坐 飞机 要 四 个 小时 。', '{坐:Naik} {飞机:pesawat} {要:memakan} {四:empat} {个:} {小时:jam}.'),
       '点 = pukul (titik waktu). ' + E('电影 八 点 开 。', '{电影:Film} pukul {八:delapan} {点:} {开:mulai}.'),
       '号 = tanggal. ' + E('今天 十 号 。', '{今天:Hari ini} {十:sepuluh} {号:tanggal}.')],
      '分钟 fēn zhōng (menit) dan 小时 xiǎo shí (jam) dipakai setelah 要 untuk lama waktu.')
    Q('“Bioskop” dalam bahasa Mandarin adalah …', [S('电影院'), S('医院'), S('书店'), S('教室')],
      'Benar. 电影 = film, 院 = gedung. ' + E('我们 明天 去 电影院 。', '{我们:Kita} {明天:besok} {去:pergi ke} {电影院:bioskop}.'),
      ['医院 = rumah sakit; 院 yang sama, tetapi 医 = pengobatan. ' + E('他 在 医院 。', '{他:Dia} {在:di} {医院:rumah sakit}.'),
       '书店 = toko buku. ' + E('我 去 书店 买 书 。', '{我:Aku} {去:pergi ke} {书店:toko buku} {买:membeli} {书:buku}.'),
       '教室 = ruang kelas. ' + E('我们 在 教室 里 。', '{我们:Kami} {在:ada di} {教室:ruang kelas} {里:dalam}.')],
      '院 yuàn: 医院 dan 电影院. 影 yǐng (bayangan, film) nada 3.')
    Q('“Berapa harganya?” dalam bahasa Mandarin adalah …', [S('多少 钱'), S('什么 时候'), S('几 点'), S('怎么 去')],
      'Benar. 多少 (berapa) + 钱 (uang). ' + E('这 个 杯子 多少 钱 ？', '{这:Ini} {个:buah} {杯子:gelas} {多少:berapa} {钱:uang}?'),
      ['什么时候 = kapan. ' + E('你 什么 时候 来 ？', '{你:Kamu} {什么:apa} {时候:waktu} {来:datang}?'),
       '几点 = pukul berapa. ' + E('现在 几 点 ？', '{现在:Sekarang} {几:berapa} {点:pukul}?'),
       '怎么去 = pergi dengan cara apa. ' + E('你 怎么 去 学校 ？', '{你:Kamu} {怎么:bagaimana} {去:pergi ke} {学校:sekolah}?')],
      'Pertanyaan Mandarin selalu memakai kata tanya yang berbeda: 多少钱 (harga), 什么时候 (waktu), 几点 (jam), 怎么 (cara).')
    Q('“Teman” dalam bahasa Mandarin adalah …', [S('朋友'), S('同学'), S('老师'), S('先生')],
      'Benar. 朋友 péng you (suku kedua netral). ' + E('他 是 我 的 朋友 。', '{他:Dia} {是:adalah} {我:} {的:} {朋友:temanku}.'),
      ['同学 = teman sekelas (hanya di sekolah). ' + E('我们 是 同学 。', '{我们:Kami} {是:adalah} {同学:teman sekelas}.'),
       '老师 = guru. ' + E('老师 好 ！', '{老师:Guru} {好:selamat}!'),
       '先生 = tuan, suami. ' + E('我 先生 在 家 。', '{我:Suamiku} {先生:} {在:ada di} {家:rumah}.')],
      '朋友 (teman umum) vs 同学 (teman sekelas). 朋友 péng you: you netral.')
    Q('Kata mana yang berarti “besok”?', [S('明天'), S('昨天'), S('今天'), S('现在')],
      'Benar. 明天 míng tiān. ' + E('明天 是 星期六 。', '{明天:Besok} {是:adalah} {星期六:Sabtu}.'),
      ['昨天 = kemarin. ' + E('昨天 我 去 医院 了 。', '{昨天:Kemarin} {我:aku} {去:pergi ke} {医院:rumah sakit} {了:}.'),
       '今天 = hari ini. ' + E('今天 十二 月 二十 号 。', '{今天:Hari ini} {十二:dua belas} {月:bulan} {二十:dua puluh} {号:tanggal}.'),
       '现在 = sekarang. ' + E('现在 十 点 。', '{现在:Sekarang} pukul {十:sepuluh}.')],
      '昨 zuó (kemarin, nada 2), 今 jīn (nada 1), 明 míng (nada 2).')
    Q('Hari Sabtu aku tidak punya ___ . (waktu luang)', [S('时间'), S('时候'), S('小时'), S('点')],
      'Benar. 有时间 / 没有时间 = punya / tidak punya waktu luang. ' + E('星期六 我 没有 时间 。', '{星期六:Hari Sabtu} {我:aku} {没有:tidak punya} {时间:waktu luang}.'),
      ['时候 = saat; dipakai dalam 什么时候, bukan setelah 没有. ' + E('你 什么 时候 来 ？', '{你:Kamu} {什么:apa} {时候:waktu} {来:datang}?'),
       '小时 = jam (lama). ' + E('坐 火车 要 两 个 小时 。', '{坐:Naik} {火车:kereta api} {要:memakan} {两:dua} {个:} {小时:jam}.'),
       '点 = pukul; tidak berarti waktu luang. ' + E('我们 三 点 见 。', '{我们:Kita} pukul {三:tiga} {点:} {见:bertemu}.')],
      '时间 shí jiān (waktu luang, durasi) vs 时候 shí hou (saat tertentu).')
    Q('“Huruf Mandarin” dalam bahasa Mandarin adalah …', [S('汉字'), S('汉语'), S('中国'), S('问题')],
      'Benar. 汉 = Han, 字 = huruf. ' + E('这 个 汉字 我 不 会 写 。', '{这:Ini} {个:buah} {汉字:hanzi} {我:aku} {不:tidak} {会:bisa} {写:menulis}.'),
      ['汉语 = bahasa Mandarin (bahasanya, bukan hurufnya). ' + E('我 在 学 汉语 。', '{我:Aku} {在:sedang} {学:belajar} {汉语:bahasa Mandarin}.'),
       '中国 = Tiongkok (negara). ' + E('他 在 中国 工作 。', '{他:Dia} {在:di} {中国:Tiongkok} {工作:bekerja}.'),
       '问题 = pertanyaan/masalah. ' + E('我 有 一|yí 个 问题 。', '{我:Aku} {有:punya} {一:satu} {个:buah} {问题:pertanyaan}.')],
      '汉字 hàn zì (huruf) dan 汉语 hàn yǔ (bahasa): 字 zì nada 4, 语 yǔ nada 3.')
    Q('“Ruang kelas” dalam bahasa Mandarin adalah …', [S('教室'), S('房间'), S('饭店'), S('学校')],
      'Benar. 教 = mengajar, 室 = ruangan. ' + E('我们 在 教室 里 上课 。', '{我们:Kami} {在:di} {教室:ruang kelas} {里:dalam} {上课:masuk kelas}.'),
      ['房间 = kamar (di rumah). ' + E('我 在 房间 里 睡觉 。', '{我:Aku} {在:di} {房间:kamar} {里:dalam} {睡觉:tidur}.'),
       '饭店 = restoran. ' + E('饭店 里 人 很 多 。', '{饭店:Restoran} {里:dalam} {人:orang} {很:sangat} {多:banyak}.'),
       '学校 = sekolah (seluruh bangunan). ' + E('学校 在 医院 前边 。', '{学校:Sekolah} {在:ada di} {医院:rumah sakit} {前边:depan}.')],
      '教室 jiào shì: 教 nada 4, 室 shì nada 4 (dua nada 4 berurutan, tidak ada perubahan).')
    mcq = dict(t='mcq', title='Pilihan ganda: kosakata minggu ini (soal baru)', instr='Kata dari tema kesehatan, rumah dan barang, kendaraan, telepon dan janji, dan kelas. Opsi sudah diacak.', qs=qs)

    def add(q, ans, show, e, hint, tip): return dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip)
    fills = [
        add('我想去医___。 (rumah sakit; hanya karakter terakhir)', ['yuan', '院'], 'yuàn (院)', '医院 = rumah sakit. ' + E('我 去 医院 看病 。', '{我:Aku} {去:pergi ke} {医院:rumah sakit} {看病:berobat}.'), 'gedung; hanzi atau pinyin', '院 yuàn (nada 4); 医 yī (nada 1).'),
        add('请你给我打电___。 (telepon)', ['hua', '话'], 'huà (话)', '打电话 = menelepon. ' + E('我 给 朋友 打电话 。', '{我:Aku} {给:kepada} {朋友:temanku} {打电话:menelepon}.'), 'bicara; hanzi atau pinyin', '话 huà (nada 4): 电话, 说话.'),
        add('这个杯子多少___？ (uang)', ['qian', '钱'], 'qián (钱)', '多少钱 = berapa harganya. ' + E('这 个 多少 钱 ？', '{这:Ini} {个:buah} {多少:berapa} {钱:uang}?'), 'uang; hanzi atau pinyin', '钱 qián (nada 2).'),
        add('今天很___，我想喝水。 (panas)', ['re', '热'], 'rè (热)', '热 = panas. ' + E('今天 很 热 。', '{今天:Hari ini} {很:sangat} {热:panas}.'), 'panas; hanzi atau pinyin', '热 rè (nada 4); lawannya 冷 lěng.'),
        add('他是我的朋___。 (teman; hanya karakter terakhir)', ['you', '友'], 'yǒu (友)', '朋友 = teman. ' + E('他 是 我 的 朋友 。', '{他:Dia} {是:adalah} {我:} {的:} {朋友:temanku}.'), 'teman; hanzi atau pinyin', '友 yǒu (nada 3) dibaca netral di 朋友: péng you.'),
        add('我昨___去医院了。 (hari; hanya karakter terakhir)', ['tian', '天'], 'tiān (天)', '昨天 = kemarin. ' + E('昨天 我 去 医院 了 。', '{昨天:Kemarin} {我:aku} {去:pergi ke} {医院:rumah sakit} {了:}.'), 'hari; hanzi atau pinyin', '天 tiān (nada 1): 今天, 明天, 昨天.'),
    ]
    fill = dict(t='fill', title='Isian: kosakata minggu ini', instr='Ketik hanzi atau pinyin tanpa nada, lalu Periksa.', qs=fills)
    return [mcq, fill]
