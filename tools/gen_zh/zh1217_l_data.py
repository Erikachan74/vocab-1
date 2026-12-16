"""Data Listening-29 (Mandarin HSK 1, Kamis 17 Des 2026): tema Telepon dan Janji Bertemu. 3 cerita x 5 soal + 5 dialog singkat x 1 soal = 20 soal."""
from zh1217_l_lex import *

zhlib.LEX.update({'星期三': 'xīng qī sān', '星期六': 'xīng qī liù', '星期天': 'xīng qī tiān'})

# ---------- CERITA ----------  (id, judul, kode penutur, deskripsi, [(kalimat dsl, terjemahan)])
STORIES = [
 ('s1', 'Janji nonton film', 'm', 'Xiao Hong menelepon Xiao Ming untuk mengajaknya menonton film bersama.', [
  ('今天 是 星期四 ， 我 想 和 朋友 一起 去 看 电影 。', 'Hari ini hari Kamis, aku ingin pergi menonton film bersama temanku.'),
  ('我 给 小明 打电话 ： “ 喂 ， 小明 ， 你 明天 有 时间 吗 ？ ”', 'Aku menelepon Xiao Ming: “Halo, Xiao Ming, apakah besok kamu punya waktu?”'),
  ('小明 说 ： “ 明天 上午 我 要 工作 ， 下午 有 时间 。 ”', 'Xiao Ming berkata: “Besok pagi aku harus bekerja, sore aku punya waktu.”'),
  ('我 说 ： “ 那 我们 下午 三 点 在 电影院 见 ， 好 吗 ？ ”', 'Aku berkata: “Kalau begitu kita bertemu di bioskop pukul tiga sore, bagaimana?”'),
  ('小明 说 ： “ 好 ！ 明天 见 。 ”', 'Xiao Ming berkata: “Baik! Sampai besok.”'),
  ('我 很 高兴 ， 我 想 早 一点儿 睡觉 。', 'Aku sangat senang, aku ingin tidur lebih awal.'),
 ]),
 ('s2', 'Salah nomor', 'l', 'David menelepon gurunya, tetapi yang menjawab orang lain.', [
  ('我 叫 大卫 ， 我 是 大学生 。', 'Aku bernama David, aku mahasiswa.'),
  ('昨天 上午 ， 我 想 给 李老师 打电话 ， 问 他 明天 的 课 。', 'Kemarin pagi aku ingin menelepon Bu Li untuk menanyakan pelajaran besok.'),
  ('电话 里 有 一 个 女 的 说 ： “ 喂 ， 你 找 谁 ？ ”', 'Di telepon ada seorang perempuan berkata: “Halo, kamu mencari siapa?”'),
  ('我 说 ： “ 我 找 李老师 。 ”', 'Aku berkata: “Aku mencari Bu Li.”'),
  ('她 说 ： “ 对不起 ， 这里 没有 李老师 。 ”', 'Dia berkata: “Maaf, di sini tidak ada Bu Li.”'),
  ('我 说 ： “ 对不起 ！ ” 她 说 ： “ 没关系 。 ”', 'Aku berkata: “Maaf!” Dia berkata: “Tidak apa-apa.”'),
  ('下午 ， 我 问 朋友 ， 朋友 给 我 李老师 的 新 手机 号 。', 'Sorenya aku bertanya pada temanku, temanku memberiku nomor ponsel baru Bu Li.'),
 ]),
 ('s3', 'Mengatur waktu belajar', 'm', 'Xiao Li menelepon teman sekelasnya untuk mengatur waktu belajar bersama.', [
  ('我 叫 小李 ， 我 在 学校 学习 汉语 。', 'Aku bernama Xiao Li, aku belajar bahasa Mandarin di sekolah.'),
  ('星期六 ， 我 想 和 同学 小王 一起 学习 。', 'Hari Sabtu aku ingin belajar bersama teman sekelasku, Xiao Wang.'),
  ('我 给 他 打电话 ： “ 喂 ， 小王 ， 星期六 你 什么 时候 有 时间 ？ ”', 'Aku meneleponnya: “Halo, Xiao Wang, hari Sabtu kapan kamu punya waktu?”'),
  ('小王 说 ： “ 上午 我 要 去 医院 ， 中午 回 家 吃饭 。 ”', 'Xiao Wang berkata: “Pagi aku harus ke rumah sakit, siang pulang ke rumah makan.”'),
  ('我 说 ： “ 那 下午 两 点 ， 你 来 我 家 ， 好 吗 ？ ”', 'Aku berkata: “Kalau begitu pukul dua siang, kamu datang ke rumahku, bagaimana?”'),
  ('小王 说 ： “ 请 等 一下 ， 我 看 一下 手机 。 好 ， 下午 两 点 可以 。 ”', 'Xiao Wang berkata: “Tolong tunggu sebentar, aku lihat ponselku. Baik, pukul dua siang bisa.”'),
  ('我 说 ： “ 好 ， 我 在 家 等 你 。 ”', 'Aku berkata: “Baik, aku menunggumu di rumah.”'),
 ]),
]

# ---------- DIALOG ----------  m = wanita (sid 3), l = pria (sid 60)
DIALOGS = [
 ('d1', 'Si dicari sedang tidur', 'Xiao Hong menelepon rumah Xiao Ming.', [
  ('m', '小红', '喂 ， 请问 小明 在 吗 ？', 'Halo, permisi, apakah Xiao Ming ada?'),
  ('l', '小明 的 爸爸', '他 在 睡觉 。 你 有 事 吗 ？', 'Dia sedang tidur. Ada urusan?'),
  ('m', '小红', '没事 ， 我 下午 再 打电话 。', 'Tidak apa-apa, sore nanti aku telepon lagi.'),
 ]),
 ('d2', 'Janji di sekolah', 'Dua teman mengatur jam bertemu.', [
  ('m', '小红', '我们 什么 时候 见 ？', 'Kapan kita bertemu?'),
  ('l', '小王', '明天 上午 十 点 ， 在 学校 。', 'Besok pagi pukul sepuluh, di sekolah.'),
  ('m', '小红', '好 ， 明天 见 。', 'Baik, sampai besok.'),
 ]),
 ('d3', 'Telepon di kendaraan', 'Xiao Wang menelepon Xiao Hong yang sedang di jalan.', [
  ('l', '小王', '喂 ， 你 在 哪儿 ？', 'Halo, kamu di mana?'),
  ('m', '小红', '我 在 车 上 ， 人 很 多 ， 我 没 听见 。 你 说 什么 ？', 'Aku di kendaraan, banyak orang, aku tidak dengar. Kamu bilang apa?'),
  ('l', '小王', '没事 ， 你 到 家 给 我 打电话 吧 。', 'Tidak apa-apa, telepon aku kalau kamu sudah sampai rumah.'),
 ]),
 ('d4', 'Ibu menelepon anak', 'Seorang ibu menelepon anaknya.', [
  ('m', '妈妈', '你 在 做 什么 ？', 'Kamu sedang apa?'),
  ('l', '儿子', '我 在 学校 ， 正在 上课 呢 。', 'Aku di sekolah, sedang belajar di kelas.'),
  ('m', '妈妈', '好 ， 晚上 回 家 吃饭 吧 。', 'Baik, malam pulang ke rumah makan ya.'),
 ]),
 ('d5', 'Tanggal berapa', 'Dua teman memastikan tanggal pertemuan.', [
  ('m', '小红', '明天 是 几 号 ？', 'Besok tanggal berapa?'),
  ('l', '小王', '明天 是 十 二 月 十 八 号 ， 星期五 。', 'Besok tanggal 18 Desember, hari Jumat.'),
  ('m', '小红', '好 ， 那 我们 十 八 号 下午 见 。', 'Baik, kalau begitu kita bertemu tanggal 18 sore.'),
 ]),
]

# ---------- SOAL ----------
Q = []
LET = 'ABCD'


def P(dsl):
    s = S(dsl)
    return '%s (%s)' % (s.hz, s.py.lower())


def q(qd, opts, ans, kind, why, ev, ex2, tips):
    right = '%s Jawaban benar: %s.' % (ev, LET[ans])
    Q.append(dict(q=qd, opts=opts, ans=ans, kind=kind, why=why, right=right, ex2=ex2, tips=tips))


# ===== Cerita 1: Janji nonton film
q('小红 给 谁 打电话 ？', ['小红 的 妈妈', '小明', '李老师', '小红 的 同学'], 1, 'tersurat: orang yang ditelepon',
  [('%s = ibu Xiao Hong. Salah: yang ditelepon Xiao Ming, bukan ibunya.' % P('小红 的 妈妈'), '我 给 妈妈 打电话 。', 'Aku menelepon ibu.'),
   ('Benar. “我给小明打电话” (aku menelepon Xiao Ming).', '我 给 小明 打电话 。', 'Aku menelepon Xiao Ming.'),
   ('%s = Bu Li. Tidak disebut di cerita ini; Bu Li muncul di cerita lain.' % P('李老师'), '李老师 在 学校 工作 。', 'Bu Li bekerja di sekolah.'),
   ('%s = teman sekelas Xiao Hong. Salah: yang ditelepon bernama Xiao Ming.' % P('小红 的 同学'), '我 的 同学 在 学校 。', 'Teman sekelasku ada di sekolah.')],
  'Kalimat kedua: “我给小明打电话” (wǒ gěi xiǎo míng dǎ diàn huà).',
  ('我 给 朋友 打电话 。', 'Aku menelepon temanku.'),
  ['给 + orang + 打电话 = menelepon seseorang: 给小明打电话 = menelepon Xiao Ming. 打电话 = menelepon.', '喂 (wèi) = “halo”, kata pembuka saat menjawab atau memulai telepon.'])
q('小明 明天 什么 时候 有 时间 ？', ['上午', '中午', '下午', '晚上'], 2, 'tersurat: waktu luang Xiao Ming',
  [('%s = pagi. Salah: Xiao Ming bilang pagi ia harus bekerja.' % P('上午'), '我 上午 工作 。', 'Aku bekerja di pagi hari.'),
   ('%s = siang. Tidak disebut; yang disebut pagi (bekerja) dan sore (ada waktu).' % P('中午'), '我们 中午 吃饭 。', 'Kami makan siang.'),
   ('Benar. “下午有时间” (sore punya waktu).', '我 下午 有 时间 。', 'Sore aku punya waktu.'),
   ('%s = malam. Tidak disebut dalam cerita.' % P('晚上'), '我 晚上 睡觉 。', 'Malam aku tidur.')],
  'Kalimat ketiga: “明天上午我要工作，下午有时间” (míng tiān shàng wǔ wǒ yào gōng zuò, xià wǔ yǒu shí jiān).',
  ('你 下午 有 时间 吗 ？', 'Apakah kamu punya waktu sore ini?'),
  ['有时间 (yǒu shí jiān) = punya waktu luang; 什么时候 (shén me shí hou) = kapan.', 'Kata waktu dalam sehari: 上午 (pagi), 中午 (siang), 下午 (sore), 晚上 (malam).'])
q('他们 明天 几 点 在 电影院 见 ？', ['两 点', '三 点', '四 点', '五 点'], 1, 'tersurat: jam bertemu',
  [('%s = pukul dua. Salah: yang disepakati pukul tiga.' % P('两 点'), '我们 两 点 吃饭 。', 'Kami makan pukul dua.'),
   ('Benar. “我们下午三点在电影院见” (kita bertemu di bioskop pukul tiga sore).', '我们 三 点 见 。', 'Kita bertemu pukul tiga.'),
   ('%s = pukul empat. Tidak disebut dalam cerita.' % P('四 点'), '我 四 点 回 家 。', 'Aku pulang pukul empat.'),
   ('%s = pukul lima. Tidak disebut dalam cerita.' % P('五 点'), '我 五 点 下班 。', 'Aku pulang kerja pukul lima.')],
  'Kalimat keempat: “那我们下午三点在电影院见” (nà wǒ men xià wǔ sān diǎn zài diàn yǐng yuàn jiàn).',
  ('我们 下午 三 点 见 。', 'Kita bertemu pukul tiga sore.'),
  ['见 (jiàn) = bertemu; 明天见 = sampai besok. 在 + tempat + 见 = bertemu di tempat itu.', '几点 (jǐ diǎn) = pukul berapa; dengarkan angkanya: 三 (sān) = 3.'])
q('他们 星期 几 去 看 电影 ？', ['星期三', '星期四', '星期五', '星期六'], 2, 'tersirat: hari besok (hari ini Kamis)',
  [('%s = hari Rabu. Salah: hari ini Kamis, jadi besok bukan Rabu.' % P('星期三'), '星期三 我 去 学校 。', 'Hari Rabu aku pergi ke sekolah.'),
   ('%s = hari Kamis. Salah: itu hari ini; mereka menonton besok.' % P('星期四'), '今天 是 星期四 。', 'Hari ini hari Kamis.'),
   ('Benar (tersirat). Hari ini Kamis dan film ditonton 明天 (besok): Kamis + 1 = Jumat. Tidak ada kalimat “hari Jumat”; kamu menghitungnya.', '明天 是 星期五 。', 'Besok hari Jumat.'),
   ('%s = hari Sabtu. Salah: itu dua hari setelah Kamis.' % P('星期六'), '星期六 我 在 家 。', 'Hari Sabtu aku di rumah.')],
  'Hari ini 星期四 (Kamis), film ditonton 明天 (besok) = 星期五 (Jumat).',
  ('今天 星期四 ， 明天 星期五 。', 'Hari ini Kamis, besok Jumat.'),
  ['Urutan hari: 星期三, 星期四, 星期五, 星期六. 明天 (míng tiān) = besok = hari ini + 1.', 'Soal tersirat hari: cari “hari ini” di cerita, lalu tambahkan hari.'])
q('小明 明天 下午 会 去 电影院 吗 ？', ['会 去 ， 他 说 好', '不 会 去 ， 他 很 忙', '不 知道 ， 他 没 说', '不 去 ， 他 在 家 睡觉'], 0, 'tersirat: “好” berarti setuju',
  [('Benar (tersirat). Xiao Ming berkata “好！明天见”: ia setuju dan akan datang. Tidak ada kalimat “aku akan pergi”; kamu menyimpulkannya.', '他 说 好 ， 他 会 去 。', 'Dia bilang baik, dia akan pergi.'),
   ('%s = tidak pergi, ia sibuk. Salah: ia hanya sibuk di pagi hari; sorenya ia punya waktu.' % P('不 会 去 ， 他 很 忙'), '他 上午 很 忙 。', 'Dia sibuk di pagi hari.'),
   ('%s = tidak tahu, ia tidak bilang. Salah: ia sudah menjawab “好”.' % P('不 知道 ， 他 没 说'), '我 不|bù 知道 。', 'Aku tidak tahu.'),
   ('%s = tidak pergi, ia tidur di rumah. Salah: tidak ada yang bilang ia tidur; yang tidur lebih awal adalah Xiao Hong.' % P('不 去 ， 他 在 家 睡觉'), '他 在 家 睡觉 。', 'Dia tidur di rumah.')],
  'Xiao Ming menjawab “好！明天见” (hǎo! míng tiān jiàn): ia setuju dengan jam yang diajukan.',
  ('小明 说 ： “ 好 ！ ”', 'Xiao Ming berkata: “Baik!”'),
  ['好 (hǎo) saat menjawab ajakan = “baik / setuju”. 明天见 = sampai besok, tanda janji sudah pasti.', 'Soal tersirat: jawaban setuju (好) berarti orang itu akan datang.'])

# ===== Cerita 2: Salah nomor
q('大卫 昨天 上午 想 做 什么 ？', ['给 李老师 打电话', '去 学校 上课', '在 家 睡觉', '和 朋友 吃饭'], 0, 'tersurat: rencana David',
  [('Benar. “昨天上午，我想给李老师打电话” (kemarin pagi aku ingin menelepon Bu Li).', '我 想 给 老师 打电话 。', 'Aku ingin menelepon guru.'),
   ('%s = pergi ke sekolah untuk belajar. Tidak disebut; David hanya ingin menelepon.' % P('去 学校 上课'), '我 去 学校 上课 。', 'Aku pergi ke sekolah untuk belajar.'),
   ('%s = tidur di rumah. Tidak disebut dalam cerita.' % P('在 家 睡觉'), '他 在 家 睡觉 。', 'Dia tidur di rumah.'),
   ('%s = makan bersama teman. Tidak disebut; temannya baru muncul di sore hari.' % P('和 朋友 吃饭'), '我 和 朋友 吃饭 。', 'Aku makan bersama temanku.')],
  'Kalimat kedua: “昨天上午，我想给李老师打电话” (zuó tiān shàng wǔ, wǒ xiǎng gěi lǐ lǎo shī dǎ diàn huà).',
  ('昨天 我 想 给 他 打电话 。', 'Kemarin aku ingin menelepon dia.'),
  ['昨天 (zuó tiān) = kemarin; 想 + kata kerja = ingin …. 想给李老师打电话 = ingin menelepon Bu Li.', '昨天上午 = kemarin pagi: kata waktu ditaruh sebelum kata kerja.'])
q('大卫 想 问 李老师 什么 ？', ['明天 的 课', '今天 的 饭', '他 的 电话', '他 的 家'], 0, 'tersurat: isi pertanyaan David',
  [('Benar. “问他明天的课” (menanyakan pelajaran besok).', '我 想 问 明天 的 课 。', 'Aku ingin menanyakan pelajaran besok.'),
   ('%s = makanan hari ini. Tidak disebut; David bertanya tentang pelajaran.' % P('今天 的 饭'), '今天 的 饭 很 好吃 。', 'Makanan hari ini enak sekali.'),
   ('%s = telepon dia. Salah: David tidak menanyakan nomor telepon; ia ingin bertanya soal pelajaran.' % P('他 的 电话'), '这 是 他 的 电话 。', 'Ini teleponnya.'),
   ('%s = rumahnya. Tidak disebut dalam cerita.' % P('他 的 家'), '他 的 家 在 学校 里 。', 'Rumahnya ada di dalam sekolah.')],
  'Kalimat kedua: “问他明天的课” (wèn tā míng tiān de kè).',
  ('我 想 问 你 一 个 问题 。', 'Aku ingin bertanya satu pertanyaan padamu.'),
  ['问 (wèn) = bertanya: 问 + orang + hal. 问他明天的课 = menanyakan padanya soal pelajaran besok.', '课 (kè) = pelajaran / kelas.'])
q('电话 里 是 谁 ？', ['李老师', '一 个 女 的', '大卫 的 朋友', '小明'], 1, 'tersurat: orang yang menjawab telepon',
  [('%s = Bu Li. Salah: perempuan itu justru berkata di sini tidak ada Bu Li.' % P('李老师'), '李老师 是 我 的 老师 。', 'Bu Li adalah guruku.'),
   ('Benar. “电话里有一个女的说话” (di telepon ada seorang perempuan berbicara).', '电话 里 有 一 个 女 的 。', 'Di telepon ada seorang perempuan.'),
   ('%s = teman David. Salah: teman David baru muncul sore hari untuk memberi nomor.' % P('大卫 的 朋友'), '大卫 的 朋友 在 家 。', 'Teman David ada di rumah.'),
   ('%s = Xiao Ming. Tidak disebut dalam cerita ini.' % P('小明'), '小明 是 我 的 同学 。', 'Xiao Ming adalah teman sekelasku.')],
  'Kalimat ketiga: “电话里有一个女的说：喂，你找谁？” (diàn huà lǐ yǒu yí ge nǚ de shuō).',
  ('电话 里 有 人 说话 。', 'Di telepon ada orang berbicara.'),
  ['一个女的 (yí ge nǚ de) = seorang perempuan; 女的 = “yang perempuan”, 男的 = “yang laki-laki”.', '你找谁？(nǐ zhǎo shéi) = “kamu mencari siapa?” kalimat standar saat menjawab telepon.'])
q('大卫 打电话 的 问题 是 什么 ？', ['李老师 在 睡觉', '电话 号 不 对', '手机 不 好', '他 不 会 说 汉语'], 1, 'tersirat: nomor yang dihubungi salah',
  [('%s = Bu Li sedang tidur. Salah: perempuan itu bilang tidak ada Bu Li di sana, bukan Bu Li tidur.' % P('李老师 在 睡觉'), '他 在 睡觉 。', 'Dia sedang tidur.'),
   ('Benar (tersirat). Perempuan itu berkata “这里没有李老师” (di sini tidak ada Bu Li), dan baru sore harinya David meminta nomor baru. Tidak ada kalimat “nomornya salah”; kamu menyimpulkannya.', '这 个 号 不 对 。', 'Nomor ini tidak benar.'),
   ('%s = ponsel tidak bagus. Tidak ada petunjuk ponselnya rusak; telepon tersambung dan ada yang menjawab.' % P('手机 不 好'), '我 的 手机 很 好 。', 'Ponselku bagus.'),
   ('%s = tidak bisa bahasa Mandarin. Salah: David bisa berbicara dan dimengerti; ia bahkan mahasiswa yang belajar.' % P('他 不 会 说 汉语'), '我 会 说 汉语 。', 'Aku bisa berbicara bahasa Mandarin.')],
  'Perempuan itu: “这里没有李老师” (zhè lǐ méi yǒu lǐ lǎo shī) dan David lalu meminta nomor baru: ia menelepon nomor yang bukan milik Bu Li.',
  ('号 不 对 ， 我 再 看 一下 。', 'Nomornya tidak benar, aku lihat lagi sebentar.'),
  ['号 (hào) = nomor; 手机号 = nomor ponsel; 不对 = tidak benar. 对 (duì) = benar.', 'Soal tersirat: ucapan “di sini tidak ada X” saat ditelepon berarti nomornya bukan milik X.'])
q('大卫 现在 有 新 号 ， 他 会 做 什么 ？', ['再 给 李老师 打电话', '给 朋友 打电话', '去 学校 找 老师', '在 家 休息'], 0, 'tersirat: ia akan menelepon lagi dengan nomor baru',
  [('Benar (tersirat). Teman memberinya “李老师的新手机号”: tujuan nomor itu agar David bisa menelepon Bu Li lagi. Tidak ada kalimat “aku akan menelepon lagi”; kamu menyimpulkannya.', '我 再 给 他 打电话 。', 'Aku menelepon dia lagi.'),
   ('%s = menelepon teman. Salah: teman hanya memberi nomor; yang ingin David hubungi Bu Li.' % P('给 朋友 打电话'), '我 给 朋友 打电话 。', 'Aku menelepon temanku.'),
   ('%s = pergi ke sekolah menemui guru. Tidak ada petunjuk; nomor baru dipakai untuk telepon.' % P('去 学校 找 老师'), '我 去 学校 找 老师 。', 'Aku pergi ke sekolah menemui guru.'),
   ('%s = istirahat di rumah. Salah: David punya tujuan, yaitu bertanya soal pelajaran.' % P('在 家 休息'), '我 在 家 休息 。', 'Aku beristirahat di rumah.')],
  'Ia ingin bertanya tentang pelajaran besok, dan kini punya 新手机号 Bu Li: ia akan menelepon lagi.',
  ('我 有 新 号 ， 我 给 他 打电话 。', 'Aku punya nomor baru, aku menelepon dia.'),
  ['再 (zài) + kata kerja = melakukan lagi: 再打电话 = menelepon lagi. 新 (xīn) = baru.', '给 + orang + 号 = memberi seseorang nomor: 朋友给我李老师的手机号.'])

# ===== Cerita 3: Mengatur waktu belajar
q('小李 想 和 谁 一起 学习 ？', ['小王', '李老师', '妈妈', '大卫'], 0, 'tersurat: teman belajar',
  [('Benar. “我想和同学小王一起学习” (aku ingin belajar bersama teman sekelas Xiao Wang).', '我 和 小王 一起 学习 。', 'Aku belajar bersama Xiao Wang.'),
   ('%s = Bu Li. Tidak disebut dalam cerita ini.' % P('李老师'), '李老师 在 学校 。', 'Bu Li ada di sekolah.'),
   ('%s = ibu. Tidak disebut sebagai teman belajar.' % P('妈妈'), '妈妈 在 家 做 饭 。', 'Ibu memasak di rumah.'),
   ('%s = David. Tokoh di cerita lain, bukan di cerita ini.' % P('大卫'), '大卫 是 大学生 。', 'David adalah mahasiswa.')],
  'Kalimat kedua: “我想和同学小王一起学习” (wǒ xiǎng hé tóng xué xiǎo wáng yì qǐ xué xí).',
  ('我 想 和 你 一起 去 。', 'Aku ingin pergi bersamamu.'),
  ['和 + orang + 一起 + kata kerja = melakukan sesuatu bersama seseorang. 一起 (yì qǐ) = bersama (kata tambahan HSK 2).', '同学 (tóng xué) = teman sekelas.'])
q('星期六 上午 小王 要 做 什么 ？', ['去 医院', '在 家 学习', '去 学校', '睡觉'], 0, 'tersurat: kegiatan pagi Xiao Wang',
  [('Benar. “上午我要去医院” (pagi aku harus pergi ke rumah sakit).', '我 上午 要 去 医院 。', 'Pagi aku harus pergi ke rumah sakit.'),
   ('%s = belajar di rumah. Salah: belajar baru nanti sore bersama Xiao Li.' % P('在 家 学习'), '我 在 家 学习 。', 'Aku belajar di rumah.'),
   ('%s = pergi ke sekolah. Tidak disebut; pagi ke rumah sakit.' % P('去 学校'), '我们 去 学校 。', 'Kami pergi ke sekolah.'),
   ('%s = tidur. Tidak disebut dalam cerita.' % P('睡觉'), '我 晚上 十 点 睡觉 。', 'Aku tidur pukul sepuluh malam.')],
  'Kalimat keempat: “上午我要去医院，中午回家吃饭” (shàng wǔ wǒ yào qù yī yuàn).',
  ('他 上午 去 医院 。', 'Dia ke rumah sakit di pagi hari.'),
  ['要 + kata kerja = harus / akan: 要去医院 = harus pergi ke rumah sakit.', '上午 (shàng wǔ) = pagi; 中午 (zhōng wǔ) = siang.'])
q('他们 星期六 几 点 学习 ？', ['上午 十 点', '中午 十 二 点', '下午 两 点', '晚上 七 点'], 2, 'tersurat: jam belajar',
  [('%s = pukul sepuluh pagi. Salah: pagi Xiao Wang ke rumah sakit.' % P('上午 十 点'), '我 上午 十 点 上课 。', 'Aku belajar di kelas pukul sepuluh pagi.'),
   ('%s = pukul dua belas siang. Salah: siang Xiao Wang makan di rumah.' % P('中午 十 二 点'), '我们 中午 十 二 点 吃饭 。', 'Kami makan pukul dua belas siang.'),
   ('Benar. “下午两点可以” (pukul dua siang bisa).', '我们 下午 两 点 学习 。', 'Kami belajar pukul dua siang.'),
   ('%s = pukul tujuh malam. Tidak disebut dalam cerita.' % P('晚上 七 点'), '我 晚上 七 点 看 电视 。', 'Aku menonton TV pukul tujuh malam.')],
  'Xiao Li: “那下午两点” dan Xiao Wang: “下午两点可以” (xià wǔ liǎng diǎn kě yǐ).',
  ('下午 两 点 ， 我 在 家 。', 'Pukul dua siang aku di rumah.'),
  ['两 (liǎng) dipakai untuk “dua” pada jam: 两点, bukan 二点. 可以 (kě yǐ) = bisa / boleh.', '什么时候 (shén me shí hou) = kapan: kata tanya waktu ditaruh sebelum kata kerja.'])
q('星期六 中午 小王 在 哪里 ？', ['在 医院', '在 学校', '在 小李 家', '在 小王 家'], 3, 'tersirat: ia pulang ke rumahnya sendiri',
  [('%s = di rumah sakit. Salah: ke rumah sakit di pagi hari; siangnya ia sudah pulang.' % P('在 医院'), '他 在 医院 看病 。', 'Dia berobat di rumah sakit.'),
   ('%s = di sekolah. Tidak disebut dalam cerita.' % P('在 学校'), '他 在 学校 学习 。', 'Dia belajar di sekolah.'),
   ('%s = di rumah Xiao Li. Salah: ke rumah Xiao Li baru pukul dua siang.' % P('在 小李 家'), '他 下午 来 小李 家 。', 'Dia datang ke rumah Xiao Li pada sore hari.'),
   ('Benar (tersirat). Ia berkata “中午回家吃饭” (siang pulang makan di rumah): rumahnya sendiri. Tidak ada kalimat “aku di rumahku”; kamu menyimpulkannya dari 回家.', '中午 他 在 家 吃饭 。', 'Siang dia makan di rumah.')],
  'Xiao Wang: “中午回家吃饭” (zhōng wǔ huí jiā chī fàn): siang ia pulang, jadi ia ada di rumahnya sendiri.',
  ('我 中午 回 家 吃饭 。', 'Siang aku pulang makan di rumah.'),
  ['回家 (huí jiā) = pulang ke rumah sendiri. Bandingkan 来我家 = datang ke rumahku.', 'Soal tersirat tempat: pikirkan arti kata kerja gerak (回 = pulang ke asal).'])
q('小王 看 手机 ， 他 想 知道 什么 ？', ['他 下午 两 点 有 时间 吗', '现在 几 点', '小李 的 手机 号', '明天 天气 怎么样'], 0, 'tersirat: ia memeriksa jadwalnya',
  [('Benar (tersirat). Setelah Xiao Li mengajak pukul dua, ia meminta “请等一下，我看一下手机”, lalu menjawab “下午两点可以”: ia mengecek jadwalnya. Tidak ada kalimat “aku mengecek jadwal”; kamu menyimpulkannya dari urutannya.', '我 看 一下 手机 ， 下午 有 时间 。', 'Aku lihat ponselku sebentar, sore aku punya waktu.'),
   ('%s = pukul berapa sekarang. Salah: pertanyaannya tentang pukul dua, bukan jam sekarang.' % P('现在 几 点'), '现在 几 点 ？', 'Sekarang pukul berapa?'),
   ('%s = nomor ponsel Xiao Li. Salah: Xiao Li yang menelepon, jadi nomornya sudah ada.' % P('小李 的 手机 号'), '你 的 手机 号 是 多少 ？', 'Berapa nomor ponselmu?'),
   ('%s = cuaca besok. Tidak ada hubungannya dengan janji hari Sabtu.' % P('明天 天气 怎么样'), '明天 天气 怎么样 ？', 'Bagaimana cuaca besok?')],
  'Urutan kalimat: ajakan pukul dua, “请等一下，我看一下手机”, lalu “可以”: ia mengecek dulu apakah ia punya waktu.',
  ('请 等 一下 ， 我 看 一下 。', 'Tolong tunggu sebentar, aku lihat dulu.'),
  ['请 (qǐng) + kata kerja = “tolong …”: 请等一下 = tolong tunggu sebentar. 一下 (yí xià) = sebentar, melunakkan nada.', '等 (děng) = menunggu (kata tambahan HSK 2): 我在家等你 = aku menunggumu di rumah.'])

# ===== Dialog 1: Si dicari sedang tidur
q('小红 现在 能 和 小明 说话 吗 ？', ['能 ， 小明 在 家', '不 能 ， 小明 在 睡觉', '能 ， 小明 在 学校', '不 能 ， 小明 在 医院'], 1, 'tersirat: Xiao Ming sedang tidur',
  [('%s = bisa, ia di rumah. Salah: ia memang di rumah, tetapi sedang tidur sehingga tidak bisa dihubungi.' % P('能 ， 小明 在 家'), '他 在 家 ， 不|bù 在 学校 。', 'Dia di rumah, tidak di sekolah.'),
   ('Benar (tersirat). Ayahnya berkata “他在睡觉”: Xiao Ming sedang tidur, jadi tidak bisa bicara sekarang. Xiao Hong lalu berkata akan menelepon lagi sore nanti.', '他 在 睡觉 ， 不 能 说话 。', 'Dia sedang tidur, tidak bisa bicara.'),
   ('%s = bisa, ia di sekolah. Salah: dialog tidak menyebut sekolah.' % P('能 ， 小明 在 学校'), '他 在 学校 上课 。', 'Dia di sekolah sedang belajar.'),
   ('%s = tidak bisa, ia di rumah sakit. Salah: dialog tidak menyebut rumah sakit.' % P('不 能 ， 小明 在 医院'), '他 在 医院 工作 。', 'Dia bekerja di rumah sakit.')],
  'Ayah Xiao Ming: “他在睡觉” (tā zài shuì jiào); Xiao Hong: “我下午再打电话” (akan menelepon lagi sore): ia tidak bisa bicara sekarang.',
  ('他 在 睡觉 ， 我 下午 再 打电话 。', 'Dia sedang tidur, sore nanti aku telepon lagi.'),
  ['在 + kata kerja = sedang …: 他在睡觉 = dia sedang tidur. 请问 … 在 吗？ = permisi, apakah … ada?', '没事 (méi shì) = tidak apa-apa / tidak ada urusan penting.'])

# ===== Dialog 2: Janji di sekolah
q('他们 明天 几 点 见 ？', ['九 点', '十 点', '十 二 点', '两 点'], 1, 'tersurat: jam bertemu',
  [('%s = pukul sembilan. Tidak disebut dalam dialog.' % P('九 点'), '我 九 点 起床 。', 'Aku bangun pukul sembilan.'),
   ('Benar. Xiao Wang berkata “明天上午十点，在学校” (besok pagi pukul sepuluh, di sekolah).', '我们 十 点 在 学校 见 。', 'Kita bertemu pukul sepuluh di sekolah.'),
   ('%s = pukul dua belas. Salah: itu jam makan siang, tidak disebut.' % P('十 二 点'), '中午 十 二 点 ， 我们 吃饭 。', 'Pukul dua belas siang, kami makan.'),
   ('%s = pukul dua. Salah: mereka bertemu pagi, bukan siang.' % P('两 点'), '下午 两 点 ， 我 在 家 。', 'Pukul dua siang aku di rumah.')],
  'Xiao Wang: “明天上午十点，在学校” (míng tiān shàng wǔ shí diǎn, zài xué xiào).',
  ('我们 上午 十 点 见 。', 'Kita bertemu pukul sepuluh pagi.'),
  ['什么时候 (shén me shí hou) = kapan; jawabannya waktu: 明天上午十点.', '十 (shí) = 10; jangan tertukar dengan 四 (sì) = 4.'])

# ===== Dialog 3: Telepon di kendaraan
q('小王 什么 时候 会 和 小红 说话 ？', ['小红 到 家 的 时候', '现在', '明天 上午', '晚上 十 二 点'], 0, 'tersirat: setelah Xiao Hong sampai rumah',
  [('Benar (tersirat). Xiao Wang berkata “你到家给我打电话吧” (telepon aku kalau kamu sudah sampai rumah): mereka akan berbicara setelah Xiao Hong sampai di rumah. 的时候 (de shí hou) = pada saat.', '到 家 的 时候 ， 我 给 你 打电话 。', 'Saat sampai di rumah, aku menelepon kamu.'),
   ('%s = sekarang. Salah: Xiao Hong tidak mendengar dan tidak bisa bicara sekarang.' % P('现在'), '现在 我 在 车 上 。', 'Sekarang aku di dalam kendaraan.'),
   ('%s = besok pagi. Tidak disebut; yang disebut “sampai di rumah”.' % P('明天 上午'), '明天 上午 我 工作 。', 'Besok pagi aku bekerja.'),
   ('%s = pukul dua belas malam. Tidak disebut dalam dialog.' % P('晚上 十 二 点'), '晚上 十 二 点 ， 我 睡觉 。', 'Pukul dua belas malam aku tidur.')],
  'Xiao Hong tidak mendengar karena di kendaraan; Xiao Wang menyuruhnya menelepon setelah “到家” (sampai di rumah).',
  ('你 到 家 给 我 打电话 。', 'Setelah sampai di rumah telepon aku.'),
  ['没 + 听见 (méi tīng jiàn) = tidak mendengar (belum/tidak terdengar). 你说什么？ = kamu bilang apa?', '到家 (dào jiā) = sampai di rumah; 的时候 = pada saat.'])

# ===== Dialog 4: Ibu menelepon anak
q('儿子 现在 在 做 什么 ？', ['在 吃饭', '在 上课', '在 睡觉', '在 看 电影'], 1, 'tersurat: kegiatan anak',
  [('%s = sedang makan. Salah: makan malam baru disebut sebagai ajakan nanti.' % P('在 吃饭'), '我们 在 吃饭 。', 'Kami sedang makan.'),
   ('Benar. Anak berkata “我在学校，正在上课呢” (aku di sekolah, sedang belajar di kelas).', '他 正在 上课 呢 。', 'Dia sedang belajar di kelas.'),
   ('%s = sedang tidur. Tidak disebut dalam dialog.' % P('在 睡觉'), '他 在 睡觉 呢 。', 'Dia sedang tidur.'),
   ('%s = sedang menonton film. Tidak disebut dalam dialog.' % P('在 看 电影'), '我们 在 看 电影 。', 'Kami sedang menonton film.')],
  'Anak: “我在学校，正在上课呢” (wǒ zài xué xiào, zhèng zài shàng kè ne).',
  ('我 正在 上课 呢 。', 'Aku sedang belajar di kelas.'),
  ['正在 / 在 + kata kerja + 呢 = sedang melakukan sesuatu: 正在上课呢 = sedang di kelas.', '你在做什么？ = kamu sedang apa? Pertanyaan umum saat menelepon.'])

# ===== Dialog 5: Tanggal berapa
q('今天 是 几 号 ？', ['十 二 月 十 六 号', '十 二 月 十 七 号', '十 二 月 十 八 号', '十 二 月 十 九 号'], 1, 'tersirat: tanggal hari ini (tanggal besok dikurangi 1)',
  [('%s = 16 Desember. Salah: tanggal besok adalah 18, jadi hari ini 17, bukan 16.' % P('十 二 月 十 六 号'), '今天 是 十 二 月 十 六 号 。', 'Hari ini 16 Desember.'),
   ('Benar (tersirat). Besok 十二月十八号 (18 Desember), jadi hari ini 18 - 1 = 17 Desember. Tidak ada kalimat “hari ini tanggal 17”; kamu menghitungnya.', '今天 是 十 二 月 十 七 号 。', 'Hari ini 17 Desember.'),
   ('%s = 18 Desember. Salah: itu tanggal besok, bukan hari ini.' % P('十 二 月 十 八 号'), '明天 是 十 二 月 十 八 号 。', 'Besok 18 Desember.'),
   ('%s = 19 Desember. Salah: itu lusa.' % P('十 二 月 十 九 号'), '十 二 月 十 九 号 是 星期六 。', '19 Desember adalah hari Sabtu.')],
  'Besok 十二月十八号 (shí èr yuè shí bā hào): hari ini satu hari sebelumnya = 十二月十七号.',
  ('明天 是 十 八 号 ， 今天 是 十 七 号 。', 'Besok tanggal 18, hari ini tanggal 17.'),
  ['Tanggal: bulan + 月 + hari + 号: 十二月十八号 = 18 Desember. 几号 (jǐ hào) = tanggal berapa.', 'Soal tersirat: hari ini = tanggal besok dikurangi 1.'])

assert len(Q) == 20, len(Q)
GROUPS = [('s1', Q[0:5]), ('s2', Q[5:10]), ('s3', Q[10:15])] + [('d%d' % (i + 1), [Q[15 + i]]) for i in range(5)]
