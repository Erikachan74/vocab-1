"""Review-11: bagian 3 Vocab (14 pilihan ganda + 6 isian). Soal baru, kata dari Vocab 22/24/26/28/30."""
from zh1219_lib import *


def vocab():
    qs = []

    def Q(q, opts_hz, correct_note, others, tip, hz=True):
        """opts_hz: [benar, salah1, salah2, salah3] sebagai Sent (hz=True) atau teks Indonesia."""
        opts = G(*opts_hz) if hz else opts_hz
        qs.append(mq(q, opts, 0, [correct_note] + others, tip))

    Q('“Dokter” dalam bahasa Mandarin adalah …', [S('医生'), S('老师'), S('同学'), S('学生')],
      'Benar. 医 = pengobatan, 生 = orang/kehidupan. ' + E('医生 说 我 没事 。', '{医生:Dokter} {说:berkata} {我:aku} {没事:tidak apa-apa}.'),
      ['老师 = guru. ' + E('老师 在 教室 里 。', '{老师:Guru} {在:ada di} {教室:ruang kelas} {里:dalam}.'),
       '同学 = teman sekelas. ' + E('他 是 我 的 同学 。', '{他:Dia} {是:adalah} {我:} {的:} {同学:temanku sekelas}.'),
       '学生 = pelajar. ' + E('我们 都 是 学生 。', '{我们:Kami} {都:semua} {是:adalah} {学生:pelajar}.')],
      '医 yī (berobat) muncul di 医院 dan 医生. 生 shēng juga ada di 学生 dan 生病.')
    Q(S('找').glyph() + ' <span lang="id">artinya …</span>', ['mencari', 'menunggu', 'bertanya', 'membeli'],
      'Benar. 找 = mencari (barang) atau menemui (orang). ' + E('我 在 找 我 的 手机 。', '{我:Aku} {在:sedang} {找:mencari} {我:} {的:} {手机:ponselku}.'),
      ['“Menunggu” adalah 等 (tambahan HSK 2). ' + E('请 等 一下 。', '{请:Tolong} {等:tunggu} {一下:sebentar}.'),
       '“Bertanya” adalah 问. ' + E('我 想 问 老师 。', '{我:Aku} {想:ingin} {问:bertanya pada} {老师:guru}.'),
       '“Membeli” adalah 买. ' + E('我 想 买 一|yì 个 杯子 。', '{我:Aku} {想:ingin} {买:membeli} {一:satu} {个:buah} {杯子:gelas}.')],
      '找 zhǎo (nada 3) dan 住 zhù (nada 4) sama-sama berawal zh-; jangan tertukar.', hz=False)
    Q('“Kursi” dalam bahasa Mandarin adalah …', [S('椅子'), S('桌子'), S('杯子'), S('房间')],
      'Benar. 椅子 yǐ zi. ' + E('椅子 在 桌子 前边 。', '{椅子:Kursi} {在:ada di} {桌子:meja} {前边:depan}.'),
      ['桌子 = meja. ' + E('书 在 桌子 上 。', '{书:Buku} {在:ada di} {桌子:meja} {上:atas}.'),
       '杯子 = gelas. ' + E('杯子 里 有 水 。', '{杯子:Gelas} {里:di dalam} {有:ada} {水:air}.'),
       '房间 = kamar. ' + E('我 在 房间 里 。', '{我:Aku} {在:di} {房间:kamar} {里:dalam}.')],
      'Akhiran 子 (zi) menandai benda: 椅子, 桌子, 杯子. 椅 yǐ nada 3, 桌 zhuō nada 1.')
    Q('“Komputer” dalam bahasa Mandarin adalah …', [S('电脑'), S('电视'), S('电话'), S('电影')],
      'Benar. 电 = listrik, 脑 = otak: “otak listrik”. ' + E('我 的 电脑 在 房间 里 。', '{我:Komputerku} {的:} {电脑:} {在:ada di} {房间:kamar} {里:dalam}.'),
      ['电视 = televisi. ' + E('爸爸 在 看 电视 。', '{爸爸:Ayah} {在:sedang} {看:menonton} {电视:televisi}.'),
       '电话 = telepon. ' + E('我 给 朋友 打 电话 。', '{我:Aku} {给:kepada} {朋友:temanku} {打:} {电话:telepon}.'),
       '电影 = film. ' + E('我们 去 看 电影 吧 。', '{我们:Kita} {去:pergi} {看:menonton} {电影:film} {吧:yuk}.')],
      '电 diàn + 脑 nǎo (komputer), + 话 huà (telepon), + 视 shì (TV), + 影 yǐng (film).')
    Q('“Pesawat terbang” dalam bahasa Mandarin adalah …', [S('飞机'), S('火车'), S('出租车'), S('手机')],
      'Benar. 飞 = terbang, 机 = mesin. ' + E('飞机 十 点 开 。', '{飞机:Pesawat} pukul {十:sepuluh} {开:berangkat}.'),
      ['火车 = kereta api. ' + E('火车 三 点 到 。', '{火车:Kereta api} pukul {三:tiga} {到:tiba}.'),
       '出租车 = taksi. ' + E('我们 坐 出租车 去 。', '{我们:Kami} {坐:naik} {出租车:taksi} {去:pergi}.'),
       '手机 = ponsel; 机 yang sama, tetapi 手 = tangan. ' + E('我 的 手机 在 家 。', '{我:Ponselku} {的:} {手机:} {在:ada di} {家:rumah}.')],
      '机 jī muncul di 飞机 dan 手机. 飞 fēi (terbang) dan 手 shǒu (tangan) mudah dibedakan.')
    Q('Perjalanan naik kereta api memakan waktu “tiga jam”: 坐火车要三个 ___ .', [S('小时'), S('分钟'), S('点'), S('时候')],
      'Benar. 小时 = jam sebagai lama waktu (butuh penggolong 个: 三个小时). ' + E('坐 火车 要 三 个 小时 。', '{坐:Naik} {火车:kereta api} {要:memakan} {三:tiga} {个:} {小时:jam}.'),
      ['分钟 = menit; “tiga menit” bukan “tiga jam”. ' + E('我 等 三 分钟 。', '{我:Aku} {等:menunggu} {三:tiga} {分钟:menit}.'),
       '点 = pukul (titik waktu), bukan lama waktu: 三点 = pukul tiga. ' + E('火车 三 点 开 。', '{火车:Kereta api} {三:tiga} {点:pukul} {开:berangkat}.'),
       '时候 = saat/waktu secara umum (什么时候 = kapan). ' + E('你 什么 时候 来 ？', '{你:Kamu} {什么:apa} {时候:waktu} {来:datang}?')],
      '点 = “pukul berapa”; 小时 / 分钟 = “berapa lama”.')
    Q('Saat menjawab telepon, kita mengucapkan …', [S('喂'), S('谢谢'), S('对不起'), S('再见')],
      'Benar. 喂 wèi = halo (hanya di telepon). ' + E('喂 ， 请问 小明 在 吗 ？', '{喂:Halo}, {请问:permisi} {小明:Xiao Ming} {在:ada} {吗:}?'),
      ['谢谢 = terima kasih. ' + E('谢谢 你 ！', '{谢谢:Terima kasih} {你:kamu}!'),
       '对不起 = maaf; dipakai setelah berbuat salah. ' + E('对不起 ， 我 来 晚 了 。', '{对不起:Maaf}, {我:aku} {来:datang} {晚:terlambat} {了:}.'),
       '再见 = sampai jumpa; dipakai di akhir pertemuan atau telepon. ' + E('明天 见 ， 再见 ！', '{明天:Besok} {见:bertemu}, {再见:sampai jumpa}!')],
      '喂 wèi (nada 4). Untuk bertatap muka dipakai 你好, bukan 喂.')
    Q('Jawaban sopan setelah seseorang berkata “对不起” adalah …', [S('没关系'), S('对不起'), S('再见'), S('请坐')],
      'Benar. 没关系 = tidak apa-apa. ' + E('小红 ： 对不起 ！ 小明 ： 没关系 。', '{小红:Xiao Hong}: {对不起:Maaf}! {小明:Xiao Ming}: {没关系:Tidak apa-apa}.'),
      ['Mengulang 对不起 berarti kamu ikut meminta maaf, bukan menerima permintaan maaf. ' + E('对不起 ， 我 没 听见 。', '{对不起:Maaf}, {我:aku} {没:tidak} {听见:mendengar}.'),
       '再见 = sampai jumpa, tidak menjawab permintaan maaf. ' + E('老师 ， 再见 ！', '{老师:Guru}, {再见:sampai jumpa}!'),
       '请坐 = silakan duduk; topik lain. ' + E('请 坐 ， 喝 茶 吧 。', '{请:Silakan} {坐:duduk}, {喝:minum} {茶:teh} {吧:ya}.')],
      'Pasangan: 对不起 → 没关系 atau 没事. 没 méi, 关系 guān xi.')
    Q(S('什么 时候').glyph() + ' <span lang="id">artinya …</span>', ['kapan', 'di mana', 'siapa', 'berapa harganya'],
      'Benar. 什么 (apa) + 时候 (waktu) = kapan. ' + E('你 什么 时候 有 时间 ？', '{你:Kamu} {什么:apa} {时候:waktu} {有:punya} {时间:waktu luang}?'),
      ['“Di mana” adalah 哪里 / 哪儿. ' + E('你 在 哪里 ？', '{你:Kamu} {在:berada} {哪里:di mana}?'),
       '“Siapa” adalah 谁. ' + E('他 是 谁 ？', '{他:Dia} {是:adalah} {谁:siapa}?'),
       '“Berapa harganya” adalah 多少钱. ' + E('这 个 多少 钱 ？', '{这:Ini} {个:buah} {多少:berapa} {钱:uang}?')],
      '什么时候 selalu sebelum kata kerja: 你什么时候来？', hz=False)
    Q('“Kelas selesai” dalam bahasa Mandarin adalah …', [S('下课'), S('上课'), S('下班'), S('起床')],
      'Benar. 下 = selesai/turun, 课 = pelajaran. ' + E('我们 十二 点 下课 。', '{我们:Kami} pukul {十二:dua belas} {下课:kelas selesai}.'),
      ['上课 = masuk kelas (kebalikannya). ' + E('我们 八 点 上课 。', '{我们:Kami} pukul {八:delapan} {上课:masuk kelas}.'),
       '下班 = pulang kerja, bukan sekolah. ' + E('爸爸 五 点 半 下班 。', '{爸爸:Ayah} pukul {五:lima} {半:setengah} {下班:pulang kerja}.'),
       '起床 = bangun tidur. ' + E('我 六 点 起床 。', '{我:Aku} pukul {六:enam} {起床:bangun}.')],
      '上 = mulai (上课, 上班); 下 = selesai (下课, 下班).')
    Q(S('问题').glyph() + ' <span lang="id">artinya …</span>', ['pertanyaan; masalah', 'jawaban', 'pelajaran', 'tugas'],
      'Benar. 问 = bertanya, 题 = soal. ' + E('老师 ， 我 有 一|yí 个 问题 。', '{老师:Guru}, {我:aku} {有:punya} {一:satu} {个:} {问题:pertanyaan}.'),
      ['“Jawaban” tidak diajarkan minggu ini; 问题 justru yang ditanyakan. ' + E('我 想 问 你 一下 。', '{我:Aku} {想:ingin} {问:bertanya pada} {你:kamu} {一下:sebentar}.'),
       '“Pelajaran” adalah 课. ' + E('今天 有 汉语 课 。', '{今天:Hari ini} {有:ada} {汉语:bahasa Mandarin} {课:pelajaran}.'),
       '“Tugas” tidak diajarkan di level ini.'],
      '问题 wèn tí: 问 (nada 4) dan 题 (nada 2). Satu kata dengan dua arti: pertanyaan dan masalah.', hz=False)
    Q('“Membaca dengan suara / membaca” dalam bahasa Mandarin adalah …', [S('读'), S('写'), S('听'), S('说')],
      'Benar. 读 dú = membaca (dengan suara). ' + E('请 大家 读 一下 。', '{请:Mohon} {大家:semuanya} {读:baca} {一下:sebentar}.'),
      ['写 = menulis. ' + E('我 会 写 这 个 汉字 。', '{我:Aku} {会:bisa} {写:menulis} {这:ini} {个:buah} {汉字:hanzi}.'),
       '听 = mendengar. ' + E('我 喜欢 听 歌 。', '{我:Aku} {喜欢:suka} {听:mendengar} {歌:lagu}.'),
       '说 = berbicara. ' + E('请 你 再 说 一|yí 下 。', '{请:Tolong} {你:kamu} {再:lagi} {说:bicara} {一下:sebentar}.')],
      '读 dú dan 写 xiě: dua keterampilan huruf (membaca dan menulis).')
    Q('Mana yang tepat? 我___在学校后边。 (tinggal)', [S('住'), S('找'), S('到'), S('坐')],
      'Benar. 住 + 在 + tempat = tinggal di. ' + E('我 住 在 学校 后边 。', '{我:Aku} {住:tinggal} {在:di} {学校:sekolah} {后边:belakang}.'),
      ['找 = mencari; “aku mencari di belakang sekolah” bukan “tinggal”. ' + E('我 在 找 书 。', '{我:Aku} {在:sedang} {找:mencari} {书:buku}.'),
       '到 = tiba; tidak diikuti 在. ' + E('我 九 点 到 学校 。', '{我:Aku} pukul {九:sembilan} {到:tiba di} {学校:sekolah}.'),
       '坐 = duduk/naik; tidak berarti tinggal. ' + E('我 坐 火车 回 家 。', '{我:Aku} {坐:naik} {火车:kereta api} {回:pulang} {家:rumah}.')],
      '住 zhù + 在 + tempat. Bedakan dari 找 zhǎo (nada 3).')
    Q('“Di mana?” (untuk bertanya tempat) dalam bahasa Mandarin adalah …', [S('哪里'), S('这里'), S('那里'), S('什么')],
      'Benar. 哪 = mana, 里 = dalam/tempat. ' + E('你 的 手机 在 哪里 ？', '{你:Kamu} {的:} {手机:ponsel} {在:ada di} {哪里:mana}?'),
      ['这里 = di sini. ' + E('我 住 在 这里 。', '{我:Aku} {住:tinggal} {在:di} {这里:sini}.'),
       '那里 = di sana. ' + E('那里 有 一|yí 个 杯子 。', '{那里:Di sana} {有:ada} {一:satu} {个:buah} {杯子:gelas}.'),
       '什么 = apa. ' + E('你 想 吃 什么 ？', '{你:Kamu} {想:ingin} {吃:makan} {什么:apa}?')],
      '哪 nǎ (nada 3, tanya) vs 那 nà (nada 4, “itu”).')
    Q('“Taksi” dalam bahasa Mandarin adalah …', [S('出租车'), S('火车'), S('飞机'), S('开车')],
      'Benar. 出租 = disewakan, 车 = kendaraan. ' + E('我 坐 出租车 去 饭店 。', '{我:Aku} {坐:naik} {出租车:taksi} {去:pergi ke} {饭店:restoran}.'),
      ['火车 = kereta api (火 = api). ' + E('我 坐 火车 回 家 。', '{我:Aku} {坐:naik} {火车:kereta api} {回:pulang} {家:rumah}.'),
       '飞机 = pesawat. ' + E('飞机 上午 十 点 开 。', '{飞机:Pesawat} {上午:pagi} pukul {十:sepuluh} {开:berangkat}.'),
       '开车 = mengemudi (kata kerja), bukan nama kendaraan. ' + E('爸爸 开车 去 上班 。', '{爸爸:Ayah} {开车:mengemudi} {去:pergi} {上班:bekerja}.')],
      '车 chē ada di 出租车, 火车, 开车. 坐 + kendaraan; 开车 sendirian = mengemudi.')
    mcq = dict(t='mcq', title='Pilihan ganda: kosakata minggu ini (soal baru)', instr='Kata dari tema kesehatan, rumah dan barang, kendaraan, telepon dan janji, dan kelas. Opsi sudah diacak.', qs=qs)

    def add(q, ans, show, e, hint, tip): return dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip)
    fills = [
        add('我昨天生___了。 (sakit)', ['bing', '病'], 'bìng (病)', '生病 = jatuh sakit. ' + E('他 昨天 生病 了 。', '{他:Dia} {昨天:kemarin} {生病:jatuh sakit} {了:}.'), 'sakit; hanzi atau pinyin', '病 bìng (nada 4), 生 shēng (nada 1).'),
        add('你的手机在___里？ (mana)', ['na', '哪'], 'nǎ (哪)', '哪里 = di mana. ' + E('你 的 书 在 哪里 ？', '{你:Kamu} {的:} {书:bukumu} {在:ada di} {哪里:mana}?'), 'mana; hanzi atau pinyin', '哪 nǎ (nada 3); 那 nà (nada 4) berarti “itu”.'),
        add('火车几点___？ (berangkat)', ['kai', '开'], 'kāi (开)', '开 = berangkat. ' + E('火车 三 点 开 。', '{火车:Kereta api} pukul {三:tiga} {开:berangkat}.'), 'berangkat; hanzi atau pinyin', '开 kāi: berangkat, membuka, menyalakan.'),
        add('现在八点___。 (setengah)', ['ban', '半'], 'bàn (半)', '八点半 = pukul 08.30. ' + E('现在 八 点 半 。', '{现在:Sekarang} pukul {八:delapan} {半:setengah}.'), 'setengah; hanzi atau pinyin', '半 bàn: 点 + 半 = setengah (jam).'),
        add('我想___汉语。 (belajar)', ['xue', '学'], 'xué (学)', '学汉语 = belajar bahasa Mandarin. ' + E('我 想 学 汉语 。', '{我:Aku} {想:ingin} {学:belajar} {汉语:bahasa Mandarin}.'), 'belajar; hanzi atau pinyin', '学 xué (nada 2); bedakan dari 写 xiě (nada 3, menulis).'),
        add('今天是十二月十九___。 (tanggal)', ['hao', '号'], 'hào (号)', '号 = tanggal (bahasa lisan). ' + E('今天 是 十二 月 十九 号 。', '{今天:Hari ini} {是:adalah} {十二:dua belas} {月:bulan} {十九:sembilan belas} {号:tanggal}.'), 'tanggal; hanzi atau pinyin', '月 = bulan, 号 = tanggal: 十二月十九号.'),
    ]
    fill = dict(t='fill', title='Isian: kosakata minggu ini', instr='Ketik hanzi atau pinyin tanpa nada, lalu Periksa.', qs=fills)
    return [mcq, fill]
