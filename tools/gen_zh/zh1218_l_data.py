"""Data Listening-31 (Mandarin HSK 1, Jumat 18 Des 2026): tema Di Kelas: Belajar Bersama. 3 cerita x 5 soal + 5 dialog singkat x 1 soal = 20 soal."""
from zh1218_l_lex import *

# ---------- CERITA ----------  (id, judul, kode penutur, deskripsi, [(kalimat dsl, terjemahan)])
STORIES = [
 ('s1', 'Pelajaran bahasa Mandarin pagi ini', 'm', 'Xiao Hong bercerita tentang pelajaran bahasa Mandarin di sekolah.', [
  ('我 叫 小红 ， 今天 上午 我们 有 汉语 课 。', 'Aku bernama Xiao Hong, hari ini pagi kami ada pelajaran bahasa Mandarin.'),
  ('老师 写 了 一|yí 个 字 ： “ 爱 ” 。', 'Guru menulis satu huruf: “爱”.'),
  ('老师 问 大家 ： “ 你们 知道 这 个 字 吗 ？ ”', 'Guru bertanya kepada semuanya: “Apakah kalian tahu huruf ini?”'),
  ('大家 都 不|bù 说话 ， 只|zhǐ 有 我 说 ： “ 我 知道 ， 这 是 爱 。 ”', 'Semua tidak bicara, hanya aku yang berkata: “Aku tahu, ini adalah 爱.”'),
  ('老师 说 ： “ 对 ！ 你 说 对 了 。 大家 再 读 一|yí 下 。 ”', 'Guru berkata: “Benar! Jawabanmu betul. Semuanya baca sekali lagi.”'),
  ('下课 后 ， 我 很 高兴 。', 'Setelah kelas selesai, aku sangat senang.'),
 ]),
 ('s2', 'Di toko buku', 'l', 'David pergi ke toko buku untuk membeli buku bahasa Mandarin.', [
  ('我 叫 大卫 ， 我 想 买 一|yì 本 汉语 书 。', 'Aku bernama David, aku ingin membeli sebuah buku bahasa Mandarin.'),
  ('昨天 下午 ， 我 去 书店 。', 'Kemarin sore aku pergi ke toko buku.'),
  ('书店 里 有 很 多 书 ， 我 不|bù 知道 买 哪 本 。', 'Di toko buku ada banyak buku, aku tidak tahu harus membeli yang mana.'),
  ('我 问 书店 的 女士 ： “ 请问 ， 哪 本 书 好 ？ ”', 'Aku bertanya pada ibu penjaga toko buku: “Permisi, buku yang mana yang bagus?”'),
  ('她 说 ： “ 这 本 汉语 书 很 好 ， 三 十 块 。 ”', 'Dia berkata: “Buku bahasa Mandarin ini sangat bagus, tiga puluh yuan.”'),
  ('我 买 了 这 本 书 ， 我 想 晚上 读 。', 'Aku membeli buku ini, aku ingin membacanya malam hari.'),
 ]),
 ('s3', 'Dua putri belajar menulis di rumah', 'm', 'Seorang ibu menemani kedua putrinya menulis huruf Mandarin di rumah.', [
  ('我 是 妈妈 ， 我 有 两 个 女儿 。', 'Aku seorang ibu, aku punya dua putri.'),
  ('她们 都 是 小学生 ， 一|yí 个 十 岁 ， 一|yí 个 八 岁 。', 'Mereka berdua murid SD, yang satu berumur sepuluh tahun, yang satu delapan tahun.'),
  ('今天 晚上 ， 她们 在 家 写 汉字 。', 'Malam ini mereka menulis huruf Mandarin di rumah.'),
  ('大 女儿 说 ： “ 妈妈 ， 我 有 一|yí 个 问题 。 ”', 'Putri sulung berkata: “Ibu, aku punya satu pertanyaan.”'),
  ('我 问 ： “ 什么 问题 ？ ” 她 说 ： “ 这 个 字 ， 我 不|bú 会 写 。 ”', 'Aku bertanya: “Pertanyaan apa?” Dia berkata: “Huruf ini, aku tidak bisa menulisnya.”'),
  ('我 写 给 她 看 ， 她们 都 很 高兴 。', 'Aku menuliskannya untuk dilihat olehnya, mereka berdua sangat senang.'),
 ]),
]

# ---------- DIALOG ----------  m = wanita (sid 3), l = pria (sid 60)
DIALOGS = [
 ('d1', 'Tidak terdengar di kelas', 'Xiao Hong berbicara dengan gurunya di kelas.', [
  ('m', '小红', '老师 ， 我 没 听见 。', 'Guru, aku tidak mendengar.'),
  ('l', '老师', '好 ， 我 再 说 一|yí 下 。 大家 请 听 。', 'Baik, aku bilang sekali lagi. Semuanya tolong dengarkan.'),
  ('m', '小红', '谢谢 老师 。', 'Terima kasih, Guru.'),
 ]),
 ('d2', 'Makan siang di sekolah', 'Dua teman sekelas memilih makan siang.', [
  ('m', '小红', '我们 中午 吃 米饭 ， 可以 吗 ？', 'Siang ini kita makan nasi, boleh?'),
  ('l', '小王', '不|bù 要 ， 我 今天 想 吃 面条儿 。 你 呢 ？', 'Tidak mau, hari ini aku ingin makan mi. Kamu bagaimana?'),
  ('m', '小红', '那 我 也 吃 面条儿 吧 。', 'Kalau begitu aku juga makan mi.'),
 ]),
 ('d3', 'Telepon tentang buku', 'Xiao Wang menelepon temannya untuk meminjam buku.', [
  ('l', '小王', '喂 ， 小红 ， 你 有 汉语 书 吗 ？', 'Halo, Xiao Hong, apakah kamu punya buku bahasa Mandarin?'),
  ('m', '小红', '我 有 。 明天 我 给 你 。', 'Punya. Besok aku berikan kepadamu.'),
  ('l', '小王', '好 ， 谢谢 ！', 'Baik, terima kasih!'),
 ]),
 ('d4', 'Datang terlambat', 'Xiao Ming masuk kelas setelah pelajaran mulai.', [
  ('m', '小明', '对不起 ， 老师 ， 我 来 晚 了 。', 'Maaf, Guru, aku datang terlambat.'),
  ('l', '老师', '没关系 。 请 坐 ， 我们 正在 读书 。', 'Tidak apa-apa. Silakan duduk, kami sedang membaca.'),
 ]),
 ('d5', 'Guru bahasa Mandarin baru', 'Dua teman membicarakan guru bahasa Mandarin.', [
  ('m', '小红', '你 的 汉语 老师 是 哪 个 ？', 'Siapa guru bahasa Mandarinmu?'),
  ('l', '小王', '是 李老师 ， 她 是 中国 人 。', 'Bu Li, dia orang Tiongkok.'),
  ('m', '小红', '李老师 好 吗 ？', 'Apakah Bu Li baik?'),
  ('l', '小王', '很 好 ！ 大家 都 喜欢 她 。', 'Sangat baik! Semua orang suka padanya.'),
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


# ===== Cerita 1: Pelajaran bahasa Mandarin pagi ini
q('小红 今天 上午 有 什么 课 ？', ['电脑 课', '汉语 课', '电影 课', '读书 课'], 1, 'tersurat: mata pelajaran pagi ini',
  [('%s = pelajaran komputer. Salah: pelajaran pagi ini bukan komputer.' % P('电脑 课'), '我 有 一|yí 个 新 电脑 。', 'Aku punya sebuah komputer baru.'),
   ('Benar. “今天上午我们有汉语课” (hari ini pagi kami ada pelajaran bahasa Mandarin).', '我 喜欢 汉语 课 。', 'Aku suka pelajaran bahasa Mandarin.'),
   ('%s = pelajaran film. Tidak disebut; 电影 dipakai untuk menonton film.' % P('电影 课'), '我们 想 看 电影 。', 'Kami ingin menonton film.'),
   ('%s = pelajaran membaca. Tidak disebut; yang disebut adalah 汉语课.' % P('读书 课'), '我 在 家 读书 。', 'Aku membaca di rumah.')],
  'Kalimat pertama: “今天上午我们有汉语课” (jīn tiān shàng wǔ wǒ men yǒu hàn yǔ kè).',
  ('我们 上午 有 汉语 课 。', 'Kami ada pelajaran bahasa Mandarin di pagi hari.'),
  ['课 (kè) = pelajaran / kelas: 汉语课 = pelajaran bahasa Mandarin; 上课 = belajar di kelas.', '有 + benda: 有汉语课 = ada pelajaran bahasa Mandarin (di jadwal).'])
q('老师 写 了 哪 个 字 ？', ['学', '书', '爱', '好'], 2, 'tersurat: huruf yang ditulis guru',
  [('%s = belajar. Salah: huruf yang ditulis guru bukan 学.' % P('学'), '我 在 学校 学 汉语 。', 'Aku belajar bahasa Mandarin di sekolah.'),
   ('%s = buku. Salah: bukan 书 (buku).' % P('书'), '这 是 我 的 书 。', 'Ini adalah bukuku.'),
   ('Benar. “老师写了一个字：爱” (guru menulis satu huruf: 爱).', '我 爱 我 的 妈妈 。', 'Aku mencintai ibuku.'),
   ('%s = baik. Salah: bukan 好.' % P('好'), '你 好 ！', 'Halo!')],
  'Kalimat kedua: “老师写了一个字：爱” (lǎo shī xiě le yí ge zì: ài).',
  ('我 会 写 这 个 字 。', 'Aku bisa menulis huruf ini.'),
  ['哪个 (nǎ ge) = yang mana: 哪个字 = huruf yang mana. 哪 + 个 + benda.', '写 (xiě) = menulis; 字 (zì) = huruf / karakter.'])
q('老师 问 大家 什么 ？', ['你们 想 吃 什么', '你们 知道 这 个 字 吗', '你们 有 书 吗', '你们 几 点 下课'], 1, 'tersurat: pertanyaan guru',
  [('%s = kalian ingin makan apa. Salah: guru tidak membicarakan makanan.' % P('你们 想 吃 什么'), '你们 想 吃 什么 ？', 'Kalian ingin makan apa?'),
   ('Benar. “你们知道这个字吗？” (apakah kalian tahu huruf ini?).', '你们 知道 老师 的 名字 吗 ？', 'Apakah kalian tahu nama guru?'),
   ('%s = apakah kalian punya buku. Tidak ditanyakan.' % P('你们 有 书 吗'), '你们 有 手机 吗 ？', 'Apakah kalian punya ponsel?'),
   ('%s = kalian kelas selesai pukul berapa. Tidak ditanyakan.' % P('你们 几 点 下课'), '你们 几 点 上课 ？', 'Kalian mulai kelas pukul berapa?')],
  'Kalimat ketiga: “老师问大家：你们知道这个字吗？” (lǎo shī wèn dà jiā: nǐ men zhī dào zhè ge zì ma).',
  ('你们 知道 这 个 字 吗 ？', 'Apakah kalian tahu huruf ini?'),
  ['你们 (nǐ men) = kalian; 大家 (dà jiā) = semuanya / semua orang. 老师问大家 = guru bertanya kepada semuanya.', '知道 (zhī dào) = tahu; 吗 di akhir membuat kalimat tanya ya/tidak.'])
q('大家 都 知道 这 个 字 吗 ？', ['都 知道', '只|zhǐ 有 小红 知道', '老师 不 知道', '没有 人 听见'], 1, 'tersirat: “都不说话, 只有我说”',
  [('%s = semua tahu. Salah: kalau semua tahu, pasti ada yang menjawab.' % P('都 知道'), '我们 都 知道 。', 'Kami semua tahu.'),
   ('Benar (tersirat). “大家都不说话” (semua diam) dan “只有我说” (hanya aku yang berbicara): hanya Xiao Hong yang tahu. Tidak ada kalimat “hanya Xiao Hong yang tahu”; kamu menyimpulkannya.', '只|zhǐ 有 他 知道 。', 'Hanya dia yang tahu.'),
   ('%s = guru tidak tahu. Salah: gurulah yang menulis huruf itu.' % P('老师 不 知道'), '老师 不|bù 在 家 。', 'Guru tidak ada di rumah.'),
   ('%s = tidak ada yang mendengar. Tidak ada petunjuk; murid-murid hanya tidak bicara.' % P('没有 人 听见'), '没有 人 在 家 。', 'Tidak ada orang di rumah.')],
  '“大家都不说话，只有我说” (dà jiā dōu bù shuō huà, zhǐ yǒu wǒ shuō): hanya Xiao Hong yang menjawab.',
  ('大家 都 不|bù 说话 。', 'Semua tidak bicara.'),
  ['都 (dōu) = semua; 不说话 = tidak berbicara. 大家都不说话 = semua diam.', '只有 + orang + …: “hanya … yang …”. Soal tersirat: dua kalimat dihubungkan lewat “semua diam, hanya aku yang bicara”.'])
q('老师 觉得 小红 的 汉语 怎么样 ？', ['很 好', '不 好', '很 忙', '太 少'], 0, 'tersirat: guru berkata “对”',
  [('Benar (tersirat). Guru berkata “对！你说对了” (Benar! Jawabanmu betul): ia menilai jawaban Xiao Hong baik. Tidak ada kalimat “汉语很好”; kamu menyimpulkannya.', '你 的 汉语 很 好 。', 'Bahasa Mandarinmu sangat bagus.'),
   ('%s = tidak bagus. Salah: guru membenarkan jawabannya.' % P('不 好'), '我 今天 不|bù 好 。', 'Hari ini aku kurang baik.'),
   ('%s = sangat sibuk. Tidak ada hubungannya dengan penilaian bahasa.' % P('很 忙'), '老师 今天 很 忙 。', 'Hari ini guru sangat sibuk.'),
   ('%s = terlalu sedikit. Tidak masuk akal sebagai penilaian bahasa Mandarin.' % P('太 少'), '这 里 的 人 太 少 。', 'Orang di sini terlalu sedikit.')],
  'Guru berkata “对！你说对了” (duì! nǐ shuō duì le): jawaban benar, jadi nilainya baik.',
  ('老师 说 ： “ 你 说 对 了 。 ”', 'Guru berkata: “Jawabanmu betul.”'),
  ['对 (duì) = benar. 说对了 = menjawab dengan benar. “怎么样” (zěn me yàng) = bagaimana.', 'Soal tersirat penilaian: pujian guru berarti penilaian baik.'])

# ===== Cerita 2: Di toko buku
q('大卫 想 买 什么 ？', ['汉语 书', '电影', '手机', '米饭'], 0, 'tersurat: barang yang ingin dibeli',
  [('Benar. “我想买一本汉语书” (aku ingin membeli sebuah buku bahasa Mandarin).', '我 想 买 一|yì 本 书 。', 'Aku ingin membeli sebuah buku.'),
   ('%s = film. Salah: film tidak dibeli; David ingin membeli buku.' % P('电影'), '我 想 看 电影 。', 'Aku ingin menonton film.'),
   ('%s = ponsel. Tidak disebut dalam cerita.' % P('手机'), '我 有 一|yí 个 手机 。', 'Aku punya sebuah ponsel.'),
   ('%s = nasi. Tidak disebut; ia pergi ke toko buku, bukan restoran.' % P('米饭'), '我 想 吃 米饭 。', 'Aku ingin makan nasi.')],
  'Kalimat pertama: “我想买一本汉语书” (wǒ xiǎng mǎi yì běn hàn yǔ shū).',
  ('我 想 买 一|yì 本 汉语 书 。', 'Aku ingin membeli sebuah buku bahasa Mandarin.'),
  ['想 + kata kerja = ingin …: 想买 = ingin membeli. 本 (běn) = penggolong untuk buku: 一本书.', '买 (mǎi) = membeli; 卖 (mài) = menjual. Nada beda: mǎi turun-naik, mài turun.'])
q('大卫 什么 时候 去 书店 ？', ['昨天 上午', '昨天 下午', '今天 下午', '昨天 晚上'], 1, 'tersurat: waktu ke toko buku',
  [('%s = kemarin pagi. Salah: ia pergi pada sore hari.' % P('昨天 上午'), '昨天 上午 我 在 学校 。', 'Kemarin pagi aku di sekolah.'),
   ('Benar. “昨天下午，我去书店” (kemarin sore aku pergi ke toko buku).', '昨天 下午 我 在 家 。', 'Kemarin sore aku di rumah.'),
   ('%s = hari ini sore. Salah: harinya kemarin, bukan hari ini.' % P('今天 下午'), '今天 下午 我 去 学校 。', 'Hari ini sore aku pergi ke sekolah.'),
   ('%s = kemarin malam. Salah: malam hari hanya waktu ia ingin membaca bukunya.' % P('昨天 晚上'), '昨天 晚上 我 看 电视 。', 'Kemarin malam aku menonton TV.')],
  'Kalimat kedua: “昨天下午，我去书店” (zuó tiān xià wǔ, wǒ qù shū diàn).',
  ('昨天 下午 我 去 书店 。', 'Kemarin sore aku pergi ke toko buku.'),
  ['昨天 (kemarin) + 下午 (sore): kata waktu besar lebih dulu, lalu yang kecil: 昨天下午.', '去 + tempat = pergi ke tempat itu: 去书店. 书店 = toko buku (书 buku + 店 toko).'])
q('这 本 汉语 书 多少 钱 ？', ['二 十 块', '三 十 块', '四 十 块', '五 十 块'], 1, 'tersurat: harga buku',
  [('%s = dua puluh yuan. Salah: harganya tiga puluh.' % P('二 十 块'), '这 个 二 十 块 。', 'Yang ini dua puluh yuan.'),
   ('Benar. “三十块” (tiga puluh yuan).', '这 本 书 三 十 块 。', 'Buku ini tiga puluh yuan.'),
   ('%s = empat puluh yuan. Tidak disebut.' % P('四 十 块'), '那 个 四 十 块 。', 'Yang itu empat puluh yuan.'),
   ('%s = lima puluh yuan. Tidak disebut.' % P('五 十 块'), '这 个 五 十 块 。', 'Yang ini lima puluh yuan.')],
  'Kalimat kelima: “这本汉语书很好，三十块” (zhè běn hàn yǔ shū hěn hǎo, sān shí kuài).',
  ('这 个 三 十 块 。', 'Yang ini tiga puluh yuan.'),
  ['块 (kuài) = yuan (bahasa lisan). 三十 = tiga puluh (sān shí). 多少钱 (duō shao qián) = berapa harganya.', 'Dengarkan angkanya: 三 (sān) dan 四 (sì) mirip, bedanya awalan s- (nada 1) dan s- (nada 4).'])
q('大卫 觉得 这 本 书 怎么样 ？', ['很 好', '太 贵', '不 好', '太 少'], 0, 'tersirat: ia membeli buku itu',
  [('Benar (tersirat). Ia “买了这本书” (membeli buku ini) dan ingin membacanya malam ini: ia menganggapnya bagus. Tidak ada kalimat “aku suka buku ini”; kamu menyimpulkannya.', '这 本 书 很 好 。', 'Buku ini sangat bagus.'),
   ('%s = terlalu mahal. Salah: kalau terlalu mahal, ia tidak akan membelinya.' % P('太 贵'), '这 个 太 贵 了 。', 'Yang ini terlalu mahal.'),
   ('%s = tidak bagus. Salah: orang tidak membeli buku yang ia anggap tidak bagus.' % P('不 好'), '这 个 不|bù 好 。', 'Yang ini tidak bagus.'),
   ('%s = terlalu sedikit. Tidak ada hubungan dengan penilaian buku.' % P('太 少'), '这 里 的 书 太 少 。', 'Buku di sini terlalu sedikit.')],
  'Ia membeli buku itu (“买了这本书”) dan ingin membacanya: tanda ia menilainya bagus.',
  ('我 买 了 这 本 书 。', 'Aku membeli buku ini.'),
  ['买了 (mǎi le) = sudah membeli. 了 menandai tindakan selesai.', 'Soal tersirat: tindakan seseorang (membeli) menunjukkan penilaiannya (bagus).'])
q('大卫 在 做 什么 ？', ['学习 汉语', '在 医院 工作', '做 饭', '在 家 睡觉'], 0, 'tersirat: membeli dan membaca buku bahasa Mandarin',
  [('Benar (tersirat). Ia membeli buku bahasa Mandarin dan ingin membacanya malam hari: ia sedang belajar bahasa Mandarin. Tidak ada kalimat “aku belajar bahasa Mandarin”; kamu menyimpulkannya.', '我 在 学校 学习 汉语 。', 'Aku belajar bahasa Mandarin di sekolah.'),
   ('%s = bekerja di rumah sakit. Tidak ada petunjuk; ia ke toko buku.' % P('在 医院 工作'), '他 在 医院 工作 。', 'Dia bekerja di rumah sakit.'),
   ('%s = memasak. Tidak disebut dalam cerita.' % P('做 饭'), '妈妈 在 家 做 饭 。', 'Ibu memasak di rumah.'),
   ('%s = tidur di rumah. Salah: ia pergi ke toko buku dan ingin membaca.' % P('在 家 睡觉'), '他 在 家 睡觉 。', 'Dia tidur di rumah.')],
  'Ia membeli 汉语书 (buku bahasa Mandarin) dan ingin 读 (membaca) malam hari: ia sedang belajar bahasa Mandarin.',
  ('我 在 家 读书 。', 'Aku membaca di rumah.'),
  ['学习 (xué xí) = belajar; 读书 (dú shū) = membaca / belajar. 读 (dú) = membaca keras / membaca.', 'Soal tersirat kegiatan: lihat barang yang dibeli (buku bahasa Mandarin) dan apa yang akan dilakukan (读).'])

# ===== Cerita 3: Dua putri belajar menulis di rumah
q('妈妈 有 几 个 女儿 ？', ['一 个', '两 个', '三 个', '四 个'], 1, 'tersurat: jumlah putri',
  [('%s = satu. Salah: ibu punya dua putri.' % P('一 个'), '我 有 一|yí 个 女儿 。', 'Aku punya seorang putri.'),
   ('Benar. “我有两个女儿” (aku punya dua putri).', '我 有 两 个 女儿 。', 'Aku punya dua putri.'),
   ('%s = tiga. Tidak disebut.' % P('三 个'), '他 有 三 个 孩子 。', 'Dia punya tiga anak.'),
   ('%s = empat. Tidak disebut.' % P('四 个'), '我们 有 四 个 人 。', 'Kami ada empat orang.')],
  'Kalimat pertama: “我是妈妈，我有两个女儿” (wǒ shì mā ma, wǒ yǒu liǎng ge nǚ ér).',
  ('我 有 两 个 孩子 。', 'Aku punya dua anak.'),
  ['两 (liǎng) dipakai untuk “dua” sebelum penggolong: 两个, bukan 二个. 几个 (jǐ ge) = berapa (jumlah kecil).', '女儿 (nǚ ér) = putri; 儿子 (ér zi) = putra.'])
q('今天 晚上 她们 在 家 做 什么 ？', ['看 电视', '写 汉字', '吃 米饭', '去 医院'], 1, 'tersurat: kegiatan malam ini',
  [('%s = menonton TV. Tidak disebut dalam cerita.' % P('看 电视'), '我们 在 家 看 电视 。', 'Kami menonton TV di rumah.'),
   ('Benar. “她们在家写汉字” (mereka menulis huruf Mandarin di rumah).', '她们 在 家 写 汉字 。', 'Mereka menulis huruf Mandarin di rumah.'),
   ('%s = makan nasi. Tidak disebut dalam cerita.' % P('吃 米饭'), '我们 吃 米饭 。', 'Kami makan nasi.'),
   ('%s = pergi ke rumah sakit. Salah: mereka di rumah, tidak ke mana-mana.' % P('去 医院'), '她 去 医院 看病 。', 'Dia pergi ke rumah sakit untuk berobat.')],
  'Kalimat ketiga: “今天晚上，她们在家写汉字” (jīn tiān wǎn shang, tā men zài jiā xiě hàn zì).',
  ('她们 在 家 写 字 。', 'Mereka menulis huruf di rumah.'),
  ['她们 (tā men) = mereka (perempuan); 他们 = mereka (laki-laki atau campuran). Bunyinya sama, hanya hanzinya beda.', '写 + 汉字 = menulis huruf Mandarin. 在 + tempat + kata kerja: 在家写 = menulis di rumah.'])
q('大 女儿 有 什么 问题 ？', ['不 会 写 这 个 字', '不 知道 妈妈 的 名字', '没有 书', '想 睡觉'], 0, 'tersurat: pertanyaan putri sulung',
  [('Benar. “这个字，我不会写” (huruf ini, aku tidak bisa menulisnya).', '这 个 字 ， 我 不|bú 会 写 。', 'Huruf ini, aku tidak bisa menulisnya.'),
   ('%s = tidak tahu nama ibu. Tidak disebut dalam cerita.' % P('不 知道 妈妈 的 名字'), '我 不|bù 知道 他 的 名字 。', 'Aku tidak tahu namanya.'),
   ('%s = tidak punya buku. Tidak disebut; masalahnya satu huruf.' % P('没有 书'), '我 没有 书 。', 'Aku tidak punya buku.'),
   ('%s = ingin tidur. Tidak disebut dalam cerita.' % P('想 睡觉'), '我 想 睡觉 。', 'Aku ingin tidur.')],
  'Kalimat kelima: “这个字，我不会写” (zhè ge zì, wǒ bú huì xiě).',
  ('这 个 字 我 不|bú 会 写 。', 'Huruf ini aku tidak bisa menulisnya.'),
  ['会 (huì) + kata kerja = bisa (karena sudah belajar): 不会写 = belum bisa menulis. Topik (这个字) boleh di depan kalimat.', '不 (bù) berubah menjadi bú sebelum nada 4: 不会 → bú huì.'])
q('大 女儿 几 岁 ？', ['七 岁', '八 岁', '九 岁', '十 岁'], 3, 'tersirat: “大” = yang lebih tua',
  [('%s = tujuh tahun. Tidak disebut.' % P('七 岁'), '我 的 孩子 七 岁 。', 'Anakku berumur tujuh tahun.'),
   ('%s = delapan tahun. Salah: delapan tahun adalah umur si bungsu (小女儿).' % P('八 岁'), '他 的 女儿 八 岁 。', 'Putrinya berumur delapan tahun.'),
   ('%s = sembilan tahun. Tidak disebut.' % P('九 岁'), '我 弟弟 九 岁 。', 'Adik laki-lakiku berumur sembilan tahun.'),
   ('Benar (tersirat). Ibu berkata umur mereka sepuluh dan delapan tahun, tetapi tidak menyebut siapa yang berumur berapa. 大女儿 = putri sulung = yang lebih tua = sepuluh tahun. Kamu menyimpulkannya.', '大 女儿 十 岁 。', 'Putri sulung berumur sepuluh tahun.')],
  'Umur mereka 十岁 dan 八岁. Putri sulung (大女儿) pasti yang lebih tua: sepuluh tahun.',
  ('我 姐姐 十 岁 ， 我 八 岁 。', 'Kakak perempuanku sepuluh tahun, aku delapan tahun.'),
  ['大 (dà) di depan 女儿 / 儿子 / 姐姐 = yang sulung; 小 (xiǎo) = yang bungsu: 大女儿, 小女儿.', '几岁 (jǐ suì) = umur berapa (untuk anak-anak).'])
q('妈妈 会 不 会 写 这 个 字 ？', ['会', '不 会', '不 知道', '她 没 看'], 0, 'tersirat: ibu menulis untuk anak',
  [('Benar (tersirat). Ibu berkata “我写给她看” (aku menuliskannya untuk dilihat olehnya): ia bisa menulis huruf itu. Tidak ada kalimat “aku bisa menulis”; kamu menyimpulkannya.', '我 会 写 这 个 字 。', 'Aku bisa menulis huruf ini.'),
   ('%s = tidak bisa. Salah: yang tidak bisa adalah putri sulung, bukan ibu.' % P('不 会'), '我 不|bú 会 说 汉语 。', 'Aku tidak bisa berbicara bahasa Mandarin.'),
   ('%s = tidak tahu. Salah: ibu menuliskannya, jadi ia tahu.' % P('不 知道'), '我 不|bù 知道 。', 'Aku tidak tahu.'),
   ('%s = ia tidak melihat. Tidak disebut; justru anak yang melihat ibu menulis.' % P('她 没 看'), '她 没 看 书 。', 'Dia tidak membaca buku.')],
  '“我写给她看” (wǒ xiě gěi tā kàn): ibu menulis huruf itu, jadi ia bisa menulisnya.',
  ('妈妈 写 给 我 看 。', 'Ibu menuliskan untuk kulihat.'),
  ['给 (gěi) + orang = untuk / kepada seseorang: 写给她看 = menuliskan untuknya (supaya ia lihat).', 'Soal tersirat kemampuan: orang yang mengajarkan pasti sudah bisa.'])

# ===== Dialog 1: Tidak terdengar di kelas
q('小红 说 她 没 听见 ， 老师 做 什么 ？', ['再 说 一 下', '给 她 书', '打电话', '请 她 回 家'], 0, 'tersurat: tindakan guru',
  [('Benar. Guru berkata “我再说一下” (aku bilang sekali lagi).', '请 你 再 说 一|yí 下 。', 'Tolong katakan sekali lagi.'),
   ('%s = memberinya buku. Tidak disebut.' % P('给 她 书'), '我 给 她 一|yì 本 书 。', 'Aku memberinya sebuah buku.'),
   ('%s = menelepon. Tidak disebut dalam dialog.' % P('打电话'), '我 给 朋友 打电话 。', 'Aku menelepon temanku.'),
   ('%s = menyuruhnya pulang. Salah: guru justru mengulang penjelasan.' % P('请 她 回 家'), '请 你 回 家 吧 。', 'Silakan pulang ke rumah.')],
  'Guru: “好，我再说一下” (hǎo, wǒ zài shuō yí xià).',
  ('老师 ， 请 再 说 一|yí 下 。', 'Guru, tolong katakan sekali lagi.'),
  ['再 (zài) + kata kerja = melakukan lagi: 再说一下 = mengatakan sekali lagi. 一下 membuat kalimat ringan.', '没听见 (méi tīng jiàn) = tidak terdengar; 请 (qǐng) = silakan / tolong.'])

# ===== Dialog 2: Makan siang di sekolah
q('他们 两 个 人 中午 会 吃 什么 ？', ['米饭', '面条儿', '饺子', '包子'], 1, 'tersirat: “我也吃面条儿”',
  [('%s = nasi. Salah: Xiao Hong mengajak makan nasi, tetapi Xiao Wang menolak.' % P('米饭'), '我 想 吃 米饭 。', 'Aku ingin makan nasi.'),
   ('Benar (tersirat). Xiao Wang memilih mi (“我今天想吃面条儿”), dan Xiao Hong berkata “我也吃面条儿” (aku juga makan mi). Kesimpulan: keduanya makan mi. Tidak ada kalimat “mereka berdua makan mi”.', '我们 都 吃 面条儿 。', 'Kami berdua makan mi.'),
   ('%s = pangsit. Tidak disebut dalam dialog.' % P('饺子'), '我 喜欢 吃 饺子 。', 'Aku suka makan pangsit.'),
   ('%s = bakpao. Tidak disebut dalam dialog.' % P('包子'), '我 早上 吃 包子 。', 'Pagi hari aku makan bakpao.')],
  'Xiao Wang: “我今天想吃面条儿”; Xiao Hong: “那我也吃面条儿吧”. Jadi keduanya makan mi.',
  ('那 我 也 吃 面条儿 吧 。', 'Kalau begitu aku juga makan mi.'),
  ['也 (yě) = juga: 我也吃面条儿 = aku juga makan mi. 也 diletakkan sebelum kata kerja.', '那 (nà) … 吧 = “kalau begitu … saja”: keputusan setelah mendengar pilihan orang lain.'])

# ===== Dialog 3: Telepon tentang buku
q('小红 明天 会 给 小王 什么 ？', ['汉语 书', '电脑', '手机', '米饭'], 0, 'tersurat: barang yang dijanjikan',
  [('Benar. Xiao Wang bertanya “你有汉语书吗？” dan Xiao Hong menjawab “我有。明天我给你” (punya, besok kuberikan padamu).', '明天 我 给 你 书 。', 'Besok aku memberimu buku.'),
   ('%s = komputer. Tidak disebut dalam dialog.' % P('电脑'), '我 的 电脑 在 家 。', 'Komputerku ada di rumah.'),
   ('%s = ponsel. Tidak disebut; hanya sarana mereka berbicara.' % P('手机'), '我 的 手机 在 家 。', 'Ponselku ada di rumah.'),
   ('%s = nasi. Tidak disebut dalam dialog.' % P('米饭'), '我 想 吃 米饭 。', 'Aku ingin makan nasi.')],
  'Kalimat kedua: “我有。明天我给你” (wǒ yǒu. míng tiān wǒ gěi nǐ), setelah ditanya soal 汉语书.',
  ('明天 我 给 你 汉语 书 。', 'Besok aku memberimu buku bahasa Mandarin.'),
  ['给 (gěi) + orang + benda = memberi seseorang sesuatu: 给你书 = memberimu buku.', '喂 (wèi) = halo, pembuka telepon; 有 (yǒu) = punya, jawaban singkat untuk “有……吗？”.'])

# ===== Dialog 4: Datang terlambat
q('小明 现在 会 做 什么 ？', ['回 家', '坐 下 ， 和 大家 读书', '去 医院', '给 老师 打电话'], 1, 'tersirat: “请坐, 我们正在读书”',
  [('%s = pulang. Salah: guru mengatakan “tidak apa-apa”, ia boleh masuk.' % P('回 家'), '我 想 回 家 。', 'Aku ingin pulang.'),
   ('Benar (tersirat). Guru berkata “请坐，我们正在读书” (silakan duduk, kami sedang membaca): Xiao Ming akan duduk lalu ikut membaca. Tidak ada kalimat “ikut membaca”; kamu menyimpulkannya.', '请 坐 ， 我们 都 读书 。', 'Silakan duduk, kita semua membaca.'),
   ('%s = pergi ke rumah sakit. Tidak ada petunjuk dalam dialog.' % P('去 医院'), '我 明天 去 医院 。', 'Besok aku pergi ke rumah sakit.'),
   ('%s = menelepon guru. Salah: ia sudah berhadapan langsung dengan guru.' % P('给 老师 打电话'), '我 给 老师 打电话 。', 'Aku menelepon guru.')],
  'Guru: “没关系。请坐，我们正在读书” (méi guān xi. qǐng zuò, wǒ men zhèng zài dú shū): ia boleh duduk dan ikut membaca.',
  ('对不起 ， 我 来 晚 了 。', 'Maaf, aku datang terlambat.'),
  ['对不起 (duì bu qǐ) = maaf; 没关系 (méi guān xi) = tidak apa-apa. Pasangan jawaban untuk minta maaf.', '正在 (zhèng zài) + kata kerja = sedang …: 正在读书 = sedang membaca.'])

# ===== Dialog 5: Guru bahasa Mandarin baru
q('小王 的 汉语 老师 是 谁 ？', ['王老师', '李老师', '小红', '大卫'], 1, 'tersurat: nama guru',
  [('%s = Bu Wang. Salah: Xiao Wang menyebut Bu Li.' % P('王老师'), '王老师 是 中国 人 。', 'Bu Wang adalah orang Tiongkok.'),
   ('Benar. “是李老师” (Bu Li).', '李老师 是 我 的 老师 。', 'Bu Li adalah guruku.'),
   ('%s = Xiao Hong. Salah: Xiao Hong adalah teman yang bertanya.' % P('小红'), '小红 是 我 的 同学 。', 'Xiao Hong adalah teman sekelasku.'),
   ('%s = David. Tidak disebut dalam dialog.' % P('大卫'), '大卫 是 大学生 。', 'David adalah mahasiswa.')],
  'Xiao Hong: “你的汉语老师是哪个？” Xiao Wang: “是李老师” (shì lǐ lǎo shī).',
  ('我 的 汉语 老师 是 李老师 。', 'Guru bahasa Mandarinku adalah Bu Li.'),
  ['哪个 (nǎ ge) = yang mana; dijawab dengan 是 + nama: 是李老师.', '汉语 老师 = guru bahasa Mandarin: nama mata pelajaran + 老师.'])

assert len(Q) == 20, len(Q)
GROUPS = [('s1', Q[0:5]), ('s2', Q[5:10]), ('s3', Q[10:15])] + [('d%d' % (i + 1), [Q[15 + i]]) for i in range(5)]
