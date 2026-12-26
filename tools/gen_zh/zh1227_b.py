"""Review-17: bagian 3 Vocab (14 pilihan ganda + 6 isian). Soal baru, kata dari Vocab 32/34/36/38/40 yang belum diuji di review-15."""
from zh1227_lib import *


def vocab():
    qs = []

    def Q(q, opts_hz, correct_note, others, tip, hz=True):
        opts = G(*opts_hz) if hz else opts_hz
        qs.append(mq(q, opts, 0, [correct_note] + others, tip))

    Q('Setelah bekerja seharian, aku sangat senang karena sudah ___. (pulang kerja)', [S('下班'), S('上班'), S('休息'), S('工作')],
      'Benar. 下班 xià bān = pulang kerja (下 = turun/selesai). ' + E('我 晚上 九 点 下班 。', '{我:Aku} {晚上:malam} pukul {九:sembilan} {点:} {下班:pulang kerja}.'),
      ['上班 = masuk kerja; kebalikan dari 下班. ' + E('我 早上 八 点 上班 。', '{我:Aku} {早上:pagi} pukul {八:delapan} {点:} {上班:masuk kerja}.'),
       '休息 = istirahat; kegiatan sesudah pulang, bukan kata untuk “pulang kerja”. ' + E('下班 了 ， 我 想 休息 。', '{下班:Pulang kerja} {了:}, {我:aku} {想:ingin} {休息:istirahat}.'),
       '工作 = bekerja; tidak menyatakan selesainya kerja. ' + E('我 在 公司 工作 。', '{我:Aku} {在:di} {公司:perusahaan} {工作:bekerja}.')],
      '上 = naik/mulai, 下 = turun/selesai: 上班 (mulai kerja), 下班 (selesai kerja).')
    Q('Kata mana yang berarti “huruf Mandarin (aksara Han)”?', [S('汉字'), S('汉语'), S('中国'), S('名字')],
      'Benar. 汉 = Han, 字 = huruf: 汉字 hàn zì. ' + E('我 知道 一些 汉字 。', '{我:Aku} {知道:tahu} {一些:beberapa} {汉字:hanzi}.'),
      ['汉语 = bahasa Mandarin (bahasa lisan dan tulis), bukan hurufnya. ' + E('我 学习 汉语 。', '{我:Aku} {学习:belajar} {汉语:bahasa Mandarin}.'),
       '中国 = Tiongkok (negara). ' + E('明年 我 想 去 中国 。', '{明年:Tahun depan} {我:aku} {想:ingin} {去:pergi ke} {中国:Tiongkok}.'),
       '名字 = nama. ' + E('你 的 名字 是 什么 ？', '{你:Kamu} {的:} {名字:nama} {是:adalah} {什么:apa}?')],
      '字 (huruf) muncul di 汉字, 名字 (nama), 写字 (menulis huruf). 语 (bahasa) muncul di 汉语, 英语.')
    Q('Aku sudah ___ dia selama satu tahun, dia teman baikku. (berkenalan dengan)', [S('认识'), S('知道'), S('觉得'), S('学习')],
      'Benar. 认识 rèn shi = mengenal/berkenalan dengan orang. ' + E('去年 我 认识 了 一 个 中国 朋友 。', '{去年:Tahun lalu} {我:aku} {认识:berkenalan dengan} {了:} {一:seorang} {个:} {中国:Tiongkok} {朋友:teman}.'),
      ['知道 = tahu (informasi). ' + E('我 知道 他 的 名字 。', '{我:Aku} {知道:tahu} {他:dia} {的:} {名字:nama}.'),
       '觉得 = merasa; diikuti pendapat, bukan orang. ' + E('我 觉得 他 很 好 。', '{我:Aku} {觉得:merasa} {他:dia} {很:sangat} {好:baik}.'),
       '学习 = belajar; tidak dipakai untuk “mengenal orang”. ' + E('我 在 学校 学习 。', '{我:Aku} {在:di} {学校:sekolah} {学习:belajar}.')],
      '认识 + orang/huruf (kenal), 知道 + fakta (tahu). “认识他” = kenal dia; “知道他” = tahu tentang dia.')
    Q('Kata mana yang berarti “bakpao”?', [S('包子'), S('饺子'), S('面条儿'), S('米饭')],
      'Benar. 包子 bāo zi: roti kukus berisi, dengan 子 netral. ' + E('我 要 两 个 包子 。', '{我:Aku} {要:mau} {两:dua} {个:buah} {包子:bakpao}.'),
      ['饺子 = pangsit; mirip bunyinya (jiǎo zi) tetapi bentuknya setengah lingkaran dan direbus. ' + E('妈妈 做 了 饺子 。', '{妈妈:Ibu} {做:membuat} {了:} {饺子:pangsit}.'),
       '面条儿 = mi panjang; tradisi saat ulang tahun. ' + E('生日 的 时候 吃 面条儿 。', '{生日:Saat ulang tahun} {的:} {时候:} {吃:makan} {面条儿:mi}.'),
       '米饭 = nasi. ' + E('我 想 吃 米饭 。', '{我:Aku} {想:ingin} {吃:makan} {米饭:nasi}.')],
      '子 (zi, netral) sering menjadi akhiran benda: 包子, 饺子, 杯子. Bedakan huruf depannya: 包 bāo, 饺 jiǎo.')
    Q('Kata mana yang berarti “kopi”?', [S('咖啡'), S('奶茶'), S('绿茶'), S('水')],
      'Benar. 咖啡 kā fēi (serapan kata “coffee”), dua nada 1. ' + E('我 晚上 不 喝 咖啡 。', '{我:Aku} {晚上:malam} {不:tidak} {喝:minum} {咖啡:kopi}.'),
      ['奶茶 = teh susu. ' + E('请 给 我 一 杯 奶茶 。', '{请:Tolong} {给:beri} {我:aku} {一:satu} {杯:gelas} {奶茶:teh susu}.'),
       '绿茶 = teh hijau. ' + E('我 喜欢 喝 绿茶 。', '{我:Aku} {喜欢:suka} {喝:minum} {绿茶:teh hijau}.'),
       '水 = air putih. ' + E('我 想 喝 水 。', '{我:Aku} {想:ingin} {喝:minum} {水:air}.')],
      'Banyak minuman memakai 茶 (teh): 奶茶, 绿茶. 咖啡 tidak punya 茶 karena bukan teh.')
    Q('David tidak makan daging, dia paling suka makan ___. (ikan)', [S('鱼'), S('肉'), S('面'), S('菜')],
      'Benar. 鱼 yú = ikan (ü: bibir bulat). ' + E('大卫 最 喜欢 吃 鱼 。', '{大卫:David} {最:paling} {喜欢:suka} {吃:makan} {鱼:ikan}.'),
      ['肉 ròu = daging; justru yang tidak dimakan David. ' + E('他 不 吃 肉 。', '{他:Dia} {不:tidak} {吃:makan} {肉:daging}.'),
       '面 = mi. ' + E('我 要 一 个 面 。', '{我:Aku} {要:mau} {一:satu} {个:porsi} {面:mi}.'),
       '菜 = hidangan/sayur. ' + E('这 个 菜 很 好吃 。', '{这:Hidangan ini} {个:} {菜:} {很:sangat} {好吃:enak}.')],
      '鱼 yú (ikan) dan 肉 ròu (daging): nada dan huruf awal berbeda. 鱼 ditulis dengan ü (yú), tanpa dua titik karena didahului y.')
    Q('Pelayan bertanya, “请问，几 ___？” (berapa orang, sopan)', [S('位'), S('个'), S('本'), S('件')],
      'Benar. 位 wèi = penggolong orang yang sopan: 几位？ = berapa orang? ' + E('我们 三 位 ， 请 坐 这里 。', '{我们:Kami} {三:tiga} {位:orang}, {请:silakan} {坐:duduk} {这里:sini}.'),
      ['个 = penggolong umum; boleh dipakai, tetapi kurang sopan untuk orang di restoran. ' + E('我 有 两 个 朋友 。', '{我:Aku} {有:punya} {两:dua} {个:orang} {朋友:teman}.'),
       '本 = penggolong buku. ' + E('我 买 了 一 本 书 。', '{我:Aku} {买:membeli} {了:} {一:satu} {本:buah} {书:buku}.'),
       '件 = penggolong baju dan urusan. ' + E('我 买 了 一 件 衣服 。', '{我:Aku} {买:membeli} {了:} {一:satu} {件:potong} {衣服:baju}.')],
      '位 dipakai untuk orang yang dihormati atau tamu: 一位老师, 几位. Untuk benda: 本 (buku), 件 (baju), 杯 (gelas).')
    Q('Apel itu ___ ? (menanyakan harga)', [S('多少 钱'), S('几 钱'), S('什么 钱'), S('哪 钱')],
      'Benar. 多少钱 duō shao qián = berapa harganya. ' + E('这 个 苹果 多少 钱 ？', '{这:Apel ini} {个:} {苹果:} {多少:berapa} {钱:harga}?'),
      ['几 dipakai untuk jumlah kecil (sekitar sepuluh ke bawah) dan tidak dipakai di depan 钱 untuk harga. ' + E('你 几 点 下班 ？', '{你:Kamu} {几:jam berapa} {点:} {下班:pulang kerja}?'),
       '什么 = apa; tidak membentuk pertanyaan harga. ' + E('你 要 什么 ？', '{你:Kamu} {要:mau} {什么:apa}?'),
       '哪 = yang mana / di mana; tidak dipakai untuk harga. ' + E('你 在 哪 工作 ？', '{你:Kamu} {在:di} {哪:mana} {工作:bekerja}?')],
      '多少钱？ = berapa harganya? Jawab dengan angka + 块 (yuan): 五块两个.')
    Q('Aku ___ satu porsi mi, tolong cepat. (memesan)', [S('要'), S('有'), S('是'), S('在')],
      'Benar. 要 yào = mau/memesan: 我要一个面. ' + E('我 要 两 个 包子 。', '{我:Aku} {要:mau} {两:dua} {个:buah} {包子:bakpao}.'),
      ['有 = punya/ada; “我有一个面” = aku punya satu mi, bukan memesan. ' + E('饭馆 里 有 面 。', '{饭馆:Restoran} {里:dalam} {有:ada} {面:mi}.'),
       '是 = adalah; tidak dipakai untuk memesan. ' + E('我 是 学生 。', '{我:Aku} {是:adalah} {学生:pelajar}.'),
       '在 = ada di / sedang; tidak dipakai untuk memesan. ' + E('我 在 饭馆 吃 饭 。', '{我:Aku} {在:di} {饭馆:restoran} {吃:makan} {饭:nasi}.')],
      '要 + benda = ingin/memesan; 请给我 + benda juga sopan. 要 yào (nada 4) dan 有 yǒu (nada 3) mudah tertukar.')
    Q('Di sini tidak ada kopi, ___ minum teh hijau saja. (kalau begitu)', [S('就'), S('也'), S('还'), S('太')],
      'Benar. 就 jiù = kalau begitu / langsung: menunjukkan pilihan sebagai akibat. ' + E('没有 面 ， 我们 就 吃 饭 。', '{没有:Tidak ada} {面:mi}, {我们:kami} {就:kalau begitu} {吃:makan} {饭:nasi}.'),
      ['也 = juga; menambah, bukan menyatakan akibat. ' + E('我 也 喝 绿茶 。', '{我:Aku} {也:juga} {喝:minum} {绿茶:teh hijau}.'),
       '还 = masih / juga; tidak menyatakan “kalau begitu”. ' + E('我 还 想 再 喝 一 杯 。', '{我:Aku} {还:masih} {想:ingin} {再:lagi} {喝:minum} {一:satu} {杯:gelas}.'),
       '太 = terlalu; harus diikuti kata sifat. ' + E('这 个 太 贵 了 。', '{这:Ini} {个:} {太:terlalu} {贵:mahal} {了:}.')],
      '就 jiù (nada 4) dan 九 jiǔ (nada 3, sembilan) berbunyi mirip; bedakan dari konteks dan nada.')
    Q('Aku ingin membeli ___ untuk keluargaku. (barang)', [S('东西'), S('家人'), S('酒店'), S('手机')],
      'Benar. 东西 dōng xi = barang/benda; suku kedua netral. ' + E('我 想 给 家人 买 一些 东西 。', '{我:Aku} {想:ingin} {给:untuk} {家人:keluarga} {买:membeli} {一些:beberapa} {东西:barang}.'),
      ['家人 = anggota keluarga; tidak bisa dibeli. ' + E('我 和 家人 去 旅游 。', '{我:Aku} {和:bersama} {家人:keluarga} {去:pergi} {旅游:berwisata}.'),
       '酒店 = hotel; tidak dibeli sebagai oleh-oleh. ' + E('我们 在 酒店 住 三 天 。', '{我们:Kami} {在:di} {酒店:hotel} {住:menginap} {三:tiga} {天:hari}.'),
       '手机 = ponsel; benda tertentu, bukan kata umum “barang”. ' + E('我 的 手机 很 便宜 。', '{我:Ponselku} {的:} {手机:} {很:sangat} {便宜:murah}.')],
      '东西 netral di suku kedua (dōng xi). 买东西 = berbelanja (membeli barang).')
    Q('Kata mana yang berarti “asyik, seru, menyenangkan”?', [S('好玩儿'), S('好吃'), S('好看'), S('很 好')],
      'Benar. 好玩儿 hǎo wán r = menyenangkan untuk dimainkan atau dikunjungi. ' + E('上海 很 好玩儿 。', '{上海:Shanghai} {很:sangat} {好玩儿:menyenangkan}.'),
      ['好吃 = enak dimakan; hanya untuk makanan. ' + E('这 个 鱼 很 好吃 。', '{这:Ikan ini} {个:} {鱼:} {很:sangat} {好吃:enak}.'),
       '好看 = bagus dilihat/cantik. ' + E('这 件 衣服 很 好看 。', '{这:Baju ini} {件:} {衣服:} {很:sangat} {好看:bagus}.'),
       '很 好 = sangat baik; umum, bukan khusus “seru”. ' + E('今天 天气 很 好 。', '{今天:Hari ini} {天气:cuaca} {很:sangat} {好:baik}.')],
      '好 + kata kerja membentuk sifat: 好吃 (enak dimakan), 好看 (enak dilihat), 好玩儿 (enak dimainkan).')
    Q('Dari rumah ke bandara aku naik ___. (kereta bawah tanah)', [S('地铁'), S('机票'), S('酒店'), S('水果')],
      'Benar. 地铁 dì tiě = kereta bawah tanah (MRT); dipakai dengan 坐. ' + E('我们 坐 地铁 去 机场 。', '{我们:Kami} {坐:naik} {地铁:MRT} {去:pergi ke} {机场:bandara}.'),
      ['机票 = tiket pesawat; bisa dibeli, bukan dinaiki. ' + E('我 买 了 一 个 机票 。', '{我:Aku} {买:membeli} {了:} {一:satu} {个:buah} {机票:tiket pesawat}.'),
       '酒店 = hotel; tempat menginap. ' + E('酒店 离 机场 不 远 。', '{酒店:Hotel} {离:dari} {机场:bandara} {不:tidak} {远:jauh}.'),
       '水果 = buah; tidak dinaiki. ' + E('我 想 买 水果 。', '{我:Aku} {想:ingin} {买:membeli} {水果:buah}.')],
      '坐 + kendaraan: 坐地铁, 坐火车, 坐飞机. Kendaraan didahului 坐 (naik), bukan 做 (membuat) walau bunyinya sama.')
    Q('Kata mana yang berarti “pacar (perempuan)”?', [S('女朋友'), S('男朋友'), S('朋友'), S('女士')],
      'Benar. 女 nǚ = perempuan + 朋友 = teman: 女朋友 nǚ péng you. ' + E('他 有 一 个 女朋友 。', '{他:Dia} {有:punya} {一:seorang} {个:} {女朋友:pacar perempuan}.'),
      ['男朋友 = pacar laki-laki; 男 nán = laki-laki. ' + E('她 有 一 个 男朋友 。', '{她:Dia perempuan} {有:punya} {一:seorang} {个:} {男朋友:pacar laki-laki}.'),
       '朋友 = teman biasa, tanpa arti pacar. ' + E('我 有 很 多 朋友 。', '{我:Aku} {有:punya} {很:sangat} {多:banyak} {朋友:teman}.'),
       '女士 = ibu/nyonya (sapaan sopan), bukan pacar. ' + E('王女士 在 公司 工作 。', '{王女士:Bu Wang} {在:di} {公司:perusahaan} {工作:bekerja}.')],
      '女 (nǚ, ü) = perempuan, 男 (nán) = laki-laki. 朋友 netral di suku kedua (péng you).')
    mcq = dict(t='mcq', title='Pilihan ganda: kosakata minggu ini (soal baru)', instr='Kata dari tema pekerjaan, belajar Mandarin dan Tiongkok, ulang tahun dan hadiah, restoran, serta jalan-jalan. Opsi sudah diacak.', qs=qs)

    def add(q, ans, show, e, hint, tip): return dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip)
    fills = [
        add('请___，洗手间在哪里？ (permisi; hanya karakter kedua)', ['wen', '问'], 'wèn (问)', '请问 = permisi / mau bertanya. ' + E('请问 ， 你 叫 什么 名字 ？', '{请问:Permisi}, {你:kamu} {叫:bernama} {什么:apa} {名字:nama}?'), 'bertanya; hanzi atau pinyin', '问 wèn (nada 4); 请 qǐng (nada 3).'),
        add('你做什么工___？ (pekerjaan; hanya karakter terakhir)', ['zuo', '作'], 'zuò (作)', '工作 = pekerjaan. ' + E('你 做 什么 工作 ？', '{你:Kamu} {做:melakukan} {什么:apa} {工作:pekerjaan}?'), 'kerja; hanzi atau pinyin', '作 zuò (nada 4); ingat 做 zuò dan 坐 zuò juga bunyinya sama.'),
        add('我知道一些汉___。 (huruf; hanya karakter terakhir)', ['zi', '字'], 'zì (字)', '汉字 = huruf Mandarin. ' + E('我 会 写 我 的 名字 ， 也 会 写 一些 汉字 。', '{我:Aku} {会:bisa} {写:menulis} {我:} {的:} {名字:namaku}, {也:juga} {会:bisa} {写:menulis} {一些:beberapa} {汉字:hanzi}.'), 'huruf; hanzi atau pinyin', '字 zì (nada 4), netral hanya di 名字 míng zi.'),
        add('这个酒___不大，房间很好看。 (hotel; hanya karakter pertama)', ['jiu', '酒'], 'jiǔ (酒)', '酒店 = hotel. ' + E('我们 在 酒店 住 了 两 天 。', '{我们:Kami} {在:di} {酒店:hotel} {住:menginap} {了:} {两:dua} {天:hari}.'), 'hotel; hanzi atau pinyin', '酒 jiǔ (nada 3); 酒店 jiǔ diàn.'),
        add('那个___店卖很多水果。 (toko; hanya karakter pertama)', ['shang', '商'], 'shāng (商)', '商店 = toko. ' + E('商店 里 有 很 多 东西 。', '{商店:Toko} {里:dalam} {有:ada} {很:sangat} {多:banyak} {东西:barang}.'), 'toko; hanzi atau pinyin', '商 shāng (nada 1): 商店 shāng diàn.'),
        add('请说___一点儿。 (pelan)', ['man', '慢'], 'màn (慢)', '慢一点儿 = lebih pelan sedikit. ' + E('请 说 慢 一点儿 。', '{请:Tolong} {说:bicara} {慢:pelan} {一点儿:sedikit}.'), 'pelan; hanzi atau pinyin', '慢 màn (nada 4, akhiran -n) berbeda dengan 忙 máng (nada 2, akhiran -ng).'),
    ]
    fill = dict(t='fill', title='Isian: kosakata minggu ini', instr='Ketik hanzi atau pinyin tanpa nada, lalu Periksa.', qs=fills)
    return [mcq, fill]
