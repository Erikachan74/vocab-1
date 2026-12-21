"""Data Listening-35 (Mandarin HSK 1, Selasa 22 Des 2026): tema Belajar Mandarin dan Mengenal Tiongkok. 3 cerita x 5 soal + 5 dialog singkat x 1 soal = 20 soal."""
from zh1222_l_lex import *

# ---------- CERITA ----------  (id, judul, kode penutur, deskripsi, [(kalimat dsl, terjemahan)])
STORIES = [
 ('s1', 'Mahasiswa yang belajar bahasa Mandarin', 'l', 'David bercerita tentang teman Tiongkoknya dan caranya belajar bahasa Mandarin.', [
  ('我 叫 大卫 ， 我 是 一 个 大学生 。', 'Aku bernama David, aku seorang mahasiswa.'),
  ('去年 我 认识 了 一 个 中国 朋友 ， 她 叫 小红 。', 'Tahun lalu aku berkenalan dengan seorang teman Tiongkok, namanya Xiao Hong.'),
  ('小红 问 我 ： “ 你 想 学习 汉语 吗 ？ ” 我 说 ： “ 很 想 ！ ”', 'Xiao Hong bertanya padaku: “Maukah kamu belajar bahasa Mandarin?” Aku menjawab: “Sangat mau!”'),
  ('今年 我 星期一 、 星期三 和 星期五 学习 汉语 。', 'Tahun ini aku belajar bahasa Mandarin pada hari Senin, Rabu, dan Jumat.'),
  ('我 知道 一些 汉字 ， 也 会 写 我 的 名字 。', 'Aku tahu beberapa aksara Han, dan juga bisa menulis namaku.'),
  ('我 觉得 汉语 非常 好玩儿 ， 明年 我 想 学习 更 ✗', ''),
 ]),
]
STORIES[0][4][-1] = ('我 觉得 汉语 非常 好玩儿 ， 明年 我 还 想 学习 汉字 。', 'Aku merasa bahasa Mandarin sangat menyenangkan, tahun depan aku masih ingin belajar aksara Han.')
STORIES += [
 ('s2', 'Ayah yang belajar bahasa Mandarin', 'm', 'Xiao Li bercerita tentang ayahnya yang belajar bahasa Mandarin di usia lima puluh tahun.', [
  ('我 叫 小李 ， 我 爸爸 今年 五 十 岁 。', 'Aku bernama Xiao Li, ayahku tahun ini berusia lima puluh tahun.'),
  ('去年 爸爸 说 ： “ 我 想 学习 中文 。 ”', 'Tahun lalu ayah berkata: “Aku ingin belajar bahasa Mandarin.”'),
  ('他 买 了 一些 书 ， 星期六 和 星期天 在 家 读书 。', 'Dia membeli beberapa buku, hari Sabtu dan Minggu dia belajar membaca di rumah.'),
  ('爸爸 写 的 汉字 不 太 好看 ， 我 觉得 很 好玩儿 。', 'Aksara Han yang ayah tulis tidak terlalu bagus, aku merasa itu lucu.'),
  ('今年 爸爸 认识 了 一 个 中国 朋友 ， 他们 在 电话 里 说 中文 。', 'Tahun ini ayah berkenalan dengan seorang teman Tiongkok, mereka berbicara bahasa Mandarin lewat telepon.'),
  ('爸爸 说 ： “ 明年 我 想 去 中国 看 他 ！ ” 我 非常 高兴 。', 'Ayah berkata: “Tahun depan aku ingin pergi ke Tiongkok menemuinya!” Aku sangat senang.'),
 ]),
 ('s3', 'Seorang pelajar di toko buku', 'l', 'Tuan Li bercerita tentang pelajar yang datang ke toko buku tempat ia bekerja.', [
  ('我 是 李先生 ， 我 在 一 家 书店 工作 。', 'Aku adalah Tuan Li, aku bekerja di sebuah toko buku.'),
  ('今年 来 书店 买 汉语 书 的 人 非常 多 。', 'Tahun ini orang yang datang ke toko buku untuk membeli buku bahasa Mandarin sangat banyak.'),
  ('昨天 一 个 学生 来 了 ， 他 想 买 一 本 汉语 书 。', 'Kemarin seorang pelajar datang, dia ingin membeli sebuah buku bahasa Mandarin.'),
  ('我 问 他 ： “ 你 学习 汉语 一 年 了 吗 ？ ”', 'Aku bertanya padanya: “Apakah kamu sudah belajar bahasa Mandarin satu tahun?”'),
  ('他 说 ： “ 没有 ， 我 今年 学习 ， 我 只 知道 一些 字 。 ”', 'Dia menjawab: “Belum, aku belajar tahun ini, aku hanya tahu beberapa huruf.”'),
  ('我 觉得 他 非常 好 ， 给 了 他 一 本 便宜 的 书 。', 'Aku merasa dia sangat baik, jadi aku memberinya sebuah buku yang murah.'),
 ]),
]

# ---------- DIALOG ----------  m = wanita (sid 3), l = pria (sid 60)
DIALOGS = [
 ('d1', 'Bertanya cara membaca huruf', 'Xiao Ming bertanya kepada Bu Li cara membaca sebuah huruf.', [
  ('m', '小明', '李老师 ， 这 个 字 怎么 读 ？', 'Bu Li, huruf ini dibaca bagaimana?'),
  ('l', '李老师', '它 是 “ 国 ” ， 是 中国 的 国 。', 'Ini adalah “国”, dari 中国 (Tiongkok).'),
  ('m', '小明', '谢谢 ， 我 知道 了 。', 'Terima kasih, aku sudah tahu.'),
 ]),
 ('d2', 'Menanyakan umur', 'Dua teman membicarakan umur mereka tahun ini dan tahun depan.', [
  ('m', '小红', '小明 ， 你 今年 多 大 ？', 'Xiao Ming, tahun ini kamu berumur berapa?'),
  ('l', '小明', '我 今年 二 十 岁 ， 明年 二 十 一 岁 。', 'Tahun ini aku dua puluh tahun, tahun depan dua puluh satu tahun.'),
  ('m', '小红', '我 也 是 二 十 岁 。', 'Aku juga dua puluh tahun.'),
 ]),
 ('d3', 'Mencari ponsel', 'Xiao Hong menanyakan ponselnya kepada Xiao Wang.', [
  ('m', '小红', '小王 ， 你 看见 我 的 手机 了 吗 ？', 'Xiao Wang, apakah kamu melihat ponselku?'),
  ('l', '小王', '看见 了 ， 它 在 桌子 上 。', 'Lihat, ada di atas meja.'),
  ('m', '小红', '对 ， 在 这儿 ！ 谢谢 你 。', 'Benar, di sini! Terima kasih.'),
 ]),
 ('d4', 'Rencana belajar besok', 'Dua teman membicarakan rencana besok.', [
  ('m', '小红', '小李 ， 你 明天 做 什么 ？', 'Xiao Li, besok kamu mau apa?'),
  ('l', '小李', '明天 我 去 学校 学习 汉语 。', 'Besok aku pergi ke sekolah belajar bahasa Mandarin.'),
  ('m', '小红', '我 也 想 学习 ， 我 和 你 去 吧 。', 'Aku juga ingin belajar, aku pergi bersamamu saja.'),
 ]),
 ('d5', 'Rencana ke Tiongkok', 'Xiao Hong menanyakan kapan Xiao Ming pergi ke Tiongkok.', [
  ('m', '小红', '小明 ， 你 明年 去 中国 吗 ？', 'Xiao Ming, apakah tahun depan kamu pergi ke Tiongkok?'),
  ('l', '小明', '不 去 ， 我 今年 去 。 明年 我 在 家 。', 'Tidak, aku pergi tahun ini. Tahun depan aku di rumah.'),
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


# ===== Cerita 1: Mahasiswa yang belajar bahasa Mandarin
q('大卫 去年 认识 了 谁 ？', ['一 个 中国 朋友', '一 个 中国 老师', '一 个 医生', '一 个 同学'], 0, 'tersurat: orang yang dikenal tahun lalu',
  [('Benar. “去年我认识了一个中国朋友” (tahun lalu aku berkenalan dengan seorang teman Tiongkok).', '我 有 一 个 中国 朋友 。', 'Aku punya seorang teman Tiongkok.'),
   ('%s = seorang guru Tiongkok. Salah: Xiao Hong adalah teman, bukan guru.' % P('一 个 中国 老师'), '我们 的 老师 是 中国 人 。', 'Guru kami orang Tiongkok.'),
   ('%s = seorang dokter. Tidak disebut dalam cerita.' % P('一 个 医生'), '医生 在 医院 工作 。', 'Dokter bekerja di rumah sakit.'),
   ('%s = seorang teman sekelas. Salah: ia berkata “朋友” (teman), bukan teman sekelas.' % P('一 个 同学'), '他 是 我 的 同学 。', 'Dia teman sekelasku.')],
  'Kalimat kedua: “去年我认识了一个中国朋友，她叫小红” (qù nián wǒ rèn shi le yí ge zhōng guó péng you).',
  ('去年 我 认识 了 小红 。', 'Tahun lalu aku berkenalan dengan Xiao Hong.'),
  ['去年 (qù nián) = tahun lalu; 今年 (jīn nián) = tahun ini; 明年 (míng nián) = tahun depan. Ketiganya ditaruh sebelum kata kerja.', '认识 (rèn shi) = mengenal / berkenalan; 了 menandai sudah terjadi. Soal tersurat: cari kata kunci “去年” di kalimat kedua.'])
q('大卫 哪 几 天 学习 汉语 ？', ['星期一 、 星期三 和 星期五', '星期二 和 星期四', '星期六 和 星期天', '星期一 、 星期二 和 星期三'], 0, 'tersurat: hari belajar',
  [('Benar. “今年我星期一、星期三和星期五学习汉语” (tahun ini aku belajar hari Senin, Rabu, dan Jumat).', '我 星期一 上课 。', 'Hari Senin aku ada kelas.'),
   ('%s = Selasa dan Kamis. Salah: hari yang disebut adalah Senin, Rabu, Jumat.' % P('星期二 和 星期四'), '我 星期二 和 星期四 上班 。', 'Hari Selasa dan Kamis aku masuk kerja.'),
   ('%s = Sabtu dan Minggu. Salah: akhir pekan tidak disebut untuk belajar.' % P('星期六 和 星期天'), '星期六 和 星期天 我 休息 。', 'Hari Sabtu dan Minggu aku libur.'),
   ('%s = Senin, Selasa, Rabu. Salah: Selasa tidak disebut; yang disebut Senin, Rabu, Jumat.' % P('星期一 、 星期二 和 星期三'), '星期一 、 星期二 和 星期三 我 都 在 家 。', 'Hari Senin, Selasa, dan Rabu aku semuanya di rumah.')],
  'Kalimat keempat: “今年我星期一、星期三和星期五学习汉语” (jīn nián wǒ xīng qī yī, xīng qī sān hé xīng qī wǔ xué xí hàn yǔ).',
  ('今年 我 星期五 学习 汉语 。', 'Tahun ini aku belajar bahasa Mandarin hari Jumat.'),
  ['、 (tanda jeda) memisahkan beberapa hal sejenis; 和 dipakai sebelum yang terakhir: 星期一、星期三和星期五.', '学习 (xué xí) = belajar. Dengarkan hanya hari yang disebut; hati-hati dengan hari yang mirip (星期三 sān dan 星期四 sì).'])
q('大卫 会 写 什么 ？', ['他 的 名字', '小红 的 名字', '很 多 汉字', '中国 的 书'], 0, 'tersurat: yang bisa ia tulis',
  [('Benar. “也会写我的名字” (juga bisa menulis namaku).', '我 会 写 我 的 名字 。', 'Aku bisa menulis namaku.'),
   ('%s = nama Xiao Hong. Salah: yang ia tulis adalah namanya sendiri (我的名字).' % P('小红 的 名字'), '小红 的 名字 很 好看 。', 'Nama Xiao Hong sangat bagus.'),
   ('%s = banyak aksara Han. Salah: ia hanya “知道一些汉字” (tahu beberapa), bukan menulis banyak.' % P('很 多 汉字'), '我 知道 很 多 汉字 。', 'Aku tahu banyak aksara Han.'),
   ('%s = buku dari Tiongkok. Tidak disebut dalam cerita.' % P('中国 的 书'), '这 是 一 本 中国 的 书 。', 'Ini sebuah buku dari Tiongkok.')],
  'Kalimat kelima: “我知道一些汉字，也会写我的名字” (wǒ zhī dao yì xiē hàn zì, yě huì xiě wǒ de míng zi).',
  ('我 会 写 汉字 。', 'Aku bisa menulis aksara Han.'),
  ['会 (huì) + kata kerja = bisa karena sudah belajar: 会写 = bisa menulis. 知道 (zhī dao) = tahu.', '一些 (yì xiē) = beberapa / sedikit; bukan “banyak”. Perhatikan jumlahnya.'])
q('大卫 是 中国 人 吗 ？', ['不 是 ， 他 现在 学习 汉语', '是 ， 他 的 家 在 中国', '是 ， 他 去年 学习 汉语', '是 ， 他 的 朋友 是 小红'], 0, 'tersirat: ia berkenalan dengan “teman Tiongkok” dan baru belajar',
  [('Benar (tersirat). Ia “认识了一个中国朋友” dan baru “学习汉语”, jadi ia bukan orang Tiongkok. Tidak ada kalimat “aku bukan orang Tiongkok”; kamu menyimpulkannya.', '我 不 是 中国 人 。', 'Aku bukan orang Tiongkok.'),
   ('%s = ya, rumahnya di Tiongkok. Salah: orang Tiongkok tidak perlu bertanya “apakah kamu mau belajar bahasa Mandarin?”' % P('是 ， 他 的 家 在 中国'), '我 的 家 在 中国 。', 'Rumahku di Tiongkok.'),
   ('%s = ya, ia belajar tahun lalu. Salah: tahun lalu ia baru berkenalan dengan Xiao Hong; belajar baru tahun ini.' % P('是 ， 他 去年 学习 汉语'), '去年 我 在 学校 学习 。', 'Tahun lalu aku belajar di sekolah.'),
   ('%s = ya, temannya Xiao Hong. Salah: punya teman bernama Xiao Hong tidak membuktikan ia orang Tiongkok.' % P('是 ， 他 的 朋友 是 小红'), '我 的 朋友 是 小红 。', 'Temanku adalah Xiao Hong.')],
  'Ia berkenalan dengan “teman Tiongkok” (中国朋友) dan baru belajar bahasa Mandarin tahun ini: ia bukan orang Tiongkok.',
  ('我 是 大学生 ， 不 是 中国 人 。', 'Aku mahasiswa, bukan orang Tiongkok.'),
  ['不 是 (bú shì) = bukan. 是 … 人 = orang dari …: 中国人 = orang Tiongkok. Perhatikan: 不 di depan nada 4 dibaca bú.', 'Soal tersirat asal: lihat siapa yang disebut “中国朋友” (orang lain) dan siapa yang baru belajar bahasanya.'])
q('大卫 的 汉语 怎么样 ？', ['还 不 多 ， 只 知道 一些', '非常 好 ， 会 写 很 多 字', '很 好 ， 在 中国 工作', '他 不 会 说 汉语'], 0, 'tersirat: “知道一些汉字, 会写名字”',
  [('Benar (tersirat). Ia “知道一些汉字” dan “会写我的名字”: baru bisa hal dasar. Tidak ada kalimat “bahasa Mandarinku masih sedikit”; kamu menyimpulkannya.', '我 的 汉语 不 多 。', 'Bahasa Mandarinku belum banyak.'),
   ('%s = sangat baik, bisa menulis banyak huruf. Salah: ia hanya tahu “一些” (beberapa).' % P('非常 好 ， 会 写 很 多 字'), '他 的 中文 非常 好 。', 'Bahasa Mandarinnya sangat bagus.'),
   ('%s = sangat baik, bekerja di Tiongkok. Salah: ia mahasiswa dan belum ke Tiongkok.' % P('很 好 ， 在 中国 工作'), '我 爸爸 在 中国 工作 。', 'Ayahku bekerja di Tiongkok.'),
   ('%s = tidak bisa berbahasa Mandarin. Salah: ia sudah belajar dan tahu beberapa huruf.' % P('他 不 会 说 汉语'), '我 不 会 说 汉语 。', 'Aku tidak bisa berbicara bahasa Mandarin.')],
  'Ia baru belajar tahun ini: “知道一些汉字” dan hanya “会写我的名字”, jadi bahasa Mandarinnya masih dasar.',
  ('我 只 知道 一些 汉字 。', 'Aku hanya tahu beberapa aksara Han.'),
  ['只 (zhǐ) = hanya; 一些 = beberapa. Keduanya menandakan jumlah kecil.', 'Soal tersirat kemampuan: nilai dari hal yang ia sebutkan bisa dilakukan, bukan dari kata “baik” atau “tidak baik”.'])

# ===== Cerita 2: Ayah yang belajar bahasa Mandarin
q('小李 的 爸爸 今年 多 大 ？', ['四 十 岁', '五 十 岁', '六 十 岁', '三 十 岁'], 1, 'tersurat: umur ayah',
  [('%s = empat puluh tahun. Tidak disebut dalam cerita.' % P('四 十 岁'), '我 今年 四 十 岁 。', 'Tahun ini aku empat puluh tahun.'),
   ('Benar. “我爸爸今年五十岁” (ayahku tahun ini lima puluh tahun).', '我 妈妈 今年 五 十 岁 。', 'Ibuku tahun ini lima puluh tahun.'),
   ('%s = enam puluh tahun. Tidak disebut dalam cerita.' % P('六 十 岁'), '他 今年 六 十 岁 。', 'Dia tahun ini enam puluh tahun.'),
   ('%s = tiga puluh tahun. Tidak disebut dalam cerita.' % P('三 十 岁'), '她 今年 三 十 岁 。', 'Dia tahun ini tiga puluh tahun.')],
  'Kalimat pertama: “我爸爸今年五十岁” (wǒ bà ba jīn nián wǔ shí suì).',
  ('我 爸爸 今年 五 十 岁 。', 'Ayahku tahun ini lima puluh tahun.'),
  ['岁 (suì) = tahun (usia): 五十岁 = lima puluh tahun. Menanyakan umur: 你多大？ atau 你几岁？', '十 (shí) dan 四 (sì) mirip: bedakan sh- dan s-. 五十 wǔ shí, 四十 sì shí.'])
q('星期六 和 星期天 爸爸 做 什么 ？', ['在 家 读书', '去 书店 工作', '去 学校 上课', '去 公司 休息'], 0, 'tersurat: kegiatan akhir pekan',
  [('Benar. “星期六和星期天在家读书” (hari Sabtu dan Minggu membaca di rumah).', '我 星期六 在 家 读书 。', 'Hari Sabtu aku membaca di rumah.'),
   ('%s = pergi bekerja di toko buku. Salah: toko buku adalah tempat Tuan Li bekerja (cerita 3), bukan ayah.' % P('去 书店 工作'), '李先生 在 书店 工作 。', 'Tuan Li bekerja di toko buku.'),
   ('%s = pergi ke sekolah, ada kelas. Tidak disebut dalam cerita.' % P('去 学校 上课'), '学生 在 学校 上课 。', 'Pelajar mengikuti kelas di sekolah.'),
   ('%s = pergi ke perusahaan untuk istirahat. Tidak disebut; akhir pekan ayah di rumah.' % P('去 公司 休息'), '我 在 家 休息 。', 'Aku istirahat di rumah.')],
  'Kalimat ketiga: “星期六和星期天在家读书” (xīng qī liù hé xīng qī tiān zài jiā dú shū).',
  ('他 星期天 在 家 读书 。', 'Hari Minggu dia membaca di rumah.'),
  ['在 + tempat + kata kerja: 在家读书 = membaca di rumah. 在 diletakkan sebelum kata kerja.', '读书 (dú shū) = belajar membaca / membaca buku; lawan tempat “书店” (toko buku).'])
q('爸爸 什么 时候 认识 了 中国 朋友 ？', ['去年', '今年', '明年', '昨天'], 1, 'tersurat: waktu berkenalan',
  [('%s = tahun lalu. Salah: tahun lalu ayah baru berkata ingin belajar; berkenalan terjadi tahun ini.' % P('去年'), '去年 我 在 学校 。', 'Tahun lalu aku di sekolah.'),
   ('Benar. “今年爸爸认识了一个中国朋友” (tahun ini ayah berkenalan dengan seorang teman Tiongkok).', '今年 我 二 十 岁 。', 'Tahun ini aku dua puluh tahun.'),
   ('%s = tahun depan. Salah: tahun depan adalah rencana ke Tiongkok.' % P('明年'), '明年 我 想 去 中国 。', 'Tahun depan aku ingin pergi ke Tiongkok.'),
   ('%s = kemarin. Tidak disebut dalam cerita.' % P('昨天'), '昨天 我 很 忙 。', 'Kemarin aku sangat sibuk.')],
  'Kalimat kelima: “今年爸爸认识了一个中国朋友” (jīn nián bà ba rèn shi le yí ge zhōng guó péng you).',
  ('今年 爸爸 认识 了 朋友 。', 'Tahun ini ayah berkenalan dengan teman.'),
  ['去年 / 今年 / 明年 hanya beda satu suku kata awal: qù, jīn, míng. Dengarkan suku pertama.', 'Urutan kejadian: 去年 (ingin belajar) → 今年 (berkenalan) → 明年 (rencana ke Tiongkok).'])
q('爸爸 的 中国 朋友 在 哪儿 ？', ['在 中国', '在 爸爸 家', '在 书店', '在 学校'], 0, 'tersirat: “电话里说中文” dan “去中国看他”',
  [('Benar (tersirat). Mereka berbicara lewat telepon, dan ayah ingin “去中国看他” (pergi ke Tiongkok menemuinya): temannya di Tiongkok. Tidak ada kalimat “temannya tinggal di Tiongkok”; kamu menyimpulkannya.', '我 的 朋友 在 中国 。', 'Temanku ada di Tiongkok.'),
   ('%s = di rumah ayah. Salah: mereka berbicara lewat telepon, tidak bertemu di rumah.' % P('在 爸爸 家'), '我 的 朋友 在 我 家 。', 'Temanku ada di rumahku.'),
   ('%s = di toko buku. Tidak ada petunjuk; ayah hanya membeli buku di sana.' % P('在 书店'), '书 在 书店 。', 'Buku ada di toko buku.'),
   ('%s = di sekolah. Tidak ada petunjuk dalam cerita.' % P('在 学校'), '老师 在 学校 。', 'Guru ada di sekolah.')],
  'Mereka “在电话里说中文” (bicara lewat telepon) dan ayah ingin “去中国看他”: berarti temannya ada di Tiongkok.',
  ('我 想 去 中国 看 朋友 。', 'Aku ingin pergi ke Tiongkok menemui teman.'),
  ['去 + tempat + 看 + orang = pergi ke tempat menemui orang: 去中国看他. Petunjuknya: tempat tujuan = tempat orang itu berada.', '在电话里 (zài diàn huà lǐ) = lewat telepon.'])
q('爸爸 很 想 学习 中文 吗 ？', ['很 想 ， 他 买 书 ， 也 在 家 读书', '不 想 ， 他 不 喜欢 汉字', '不 太 想 ， 他 只 想 去 中国', '不 想 ， 是 小李 想 学'], 0, 'tersirat: ia membeli buku dan belajar tiap akhir pekan',
  [('Benar (tersirat). Ia membeli buku, membaca di rumah tiap akhir pekan, bahkan menelepon teman Tiongkok: ia sangat ingin belajar. Tidak ada kalimat “ayah sangat ingin”; kamu menyimpulkannya dari tindakannya.', '他 很 想 学习 汉语 。', 'Dia sangat ingin belajar bahasa Mandarin.'),
   ('%s = tidak mau, tidak suka huruf. Salah: tulisannya jelek, tetapi ia terus belajar.' % P('不 想 ， 他 不 喜欢 汉字'), '我 不 喜欢 这 个 字 。', 'Aku tidak suka huruf ini.'),
   ('%s = kurang mau, hanya ingin ke Tiongkok. Salah: ia belajar dulu, baru ingin ke Tiongkok.' % P('不 太 想 ， 他 只 想 去 中国'), '我 只 想 在 家 休息 。', 'Aku hanya ingin istirahat di rumah.'),
   ('%s = tidak mau, Xiao Li yang mau. Salah: ayah sendiri yang berkata ingin belajar.' % P('不 想 ， 是 小李 想 学'), '是 我 想 学习 。', 'Akulah yang ingin belajar.')],
  'Ayah berkata ingin belajar, membeli buku, membaca tiap akhir pekan, dan berbicara dengan teman Tiongkok: ia sangat ingin belajar.',
  ('爸爸 非常 想 学习 中文 。', 'Ayah sangat ingin belajar bahasa Mandarin.'),
  ['想 (xiǎng) + kata kerja = ingin; 很想 / 非常想 = sangat ingin. “不想” = tidak ingin.', 'Soal tersirat keinginan: nilai tindakan (membeli, membaca, menelepon), bukan hanya kata “想”.'])

# ===== Cerita 3: Seorang pelajar di toko buku
q('李先生 在 哪儿 工作 ？', ['书店', '学校', '超市', '饭店'], 0, 'tersurat: tempat kerja',
  [('Benar. “我在一家书店工作” (aku bekerja di sebuah toko buku).', '我 在 书店 买 书 。', 'Aku membeli buku di toko buku.'),
   ('%s = sekolah. Salah: sekolah adalah tempat belajar pelajar itu, bukan tempat kerja Tuan Li.' % P('学校'), '学生 在 学校 学习 。', 'Pelajar belajar di sekolah.'),
   ('%s = supermarket. Tidak disebut dalam cerita.' % P('超市'), '我 在 超市 买 水果 。', 'Aku membeli buah di supermarket.'),
   ('%s = restoran. Tidak disebut dalam cerita.' % P('饭店'), '我们 在 饭店 吃 饭 。', 'Kami makan di restoran.')],
  'Kalimat pertama: “我是李先生，我在一家书店工作” (wǒ shì lǐ xiān sheng, wǒ zài yì jiā shū diàn gōng zuò).',
  ('李先生 在 书店 工作 。', 'Tuan Li bekerja di toko buku.'),
  ['书店 (shū diàn) = toko buku; 书 = buku, 店 = toko. 家 (jiā) = penggolong untuk toko: 一家书店.', '在 + tempat + 工作 = bekerja di …'])
q('昨天 谁 来 书店 了 ？', ['一 个 学生', '一 个 医生', '李先生 的 朋友', '一 个 老师'], 0, 'tersurat: orang yang datang kemarin',
  [('Benar. “昨天一个学生来了” (kemarin seorang pelajar datang).', '昨天 一 个 学生 来 了 。', 'Kemarin seorang pelajar datang.'),
   ('%s = seorang dokter. Tidak disebut dalam cerita.' % P('一 个 医生'), '医生 昨天 很 忙 。', 'Kemarin dokter sangat sibuk.'),
   ('%s = teman Tuan Li. Salah: ia “学生” (pelajar) yang ingin membeli buku, bukan teman.' % P('李先生 的 朋友'), '他 是 李先生 的 朋友 。', 'Dia teman Tuan Li.'),
   ('%s = seorang guru. Salah: yang datang pelajar; guru tidak disebut.' % P('一 个 老师'), '老师 在 学校 工作 。', 'Guru bekerja di sekolah.')],
  'Kalimat ketiga: “昨天一个学生来了，他想买一本汉语书” (zuó tiān yí ge xué sheng lái le).',
  ('昨天 我 来 了 书店 。', 'Kemarin aku datang ke toko buku.'),
  ['昨天 (zuó tiān) = kemarin: kata waktu ditaruh sebelum kata kerja. 来 (lái) = datang.', '学生 (xué sheng) = pelajar; 先生 (xiān sheng) = tuan. Dengarkan suku pertama: xué dan xiān.'])
q('学生 想 买 什么 ？', ['一 本 汉语 书', '一 个 新 手机', '一 个 杯子', '一 件 衣服'], 0, 'tersurat: barang yang ingin dibeli',
  [('Benar. “他想买一本汉语书” (dia ingin membeli sebuah buku bahasa Mandarin).', '我 想 买 一 本 书 。', 'Aku ingin membeli sebuah buku.'),
   ('%s = sebuah ponsel baru. Tidak disebut dalam cerita.' % P('一 个 新 手机'), '我 想 买 一 个 新 手机 。', 'Aku ingin membeli ponsel baru.'),
   ('%s = sebuah gelas. Tidak disebut dalam cerita.' % P('一 个 杯子'), '我 想 买 一 个 杯子 。', 'Aku ingin membeli sebuah gelas.'),
   ('%s = sepotong pakaian. Tidak disebut dalam cerita.' % P('一 件 衣服'), '我 想 买 一 件 衣服 。', 'Aku ingin membeli sepotong pakaian.')],
  'Kalimat ketiga: “他想买一本汉语书” (tā xiǎng mǎi yì běn hàn yǔ shū).',
  ('我 想 买 一 本 汉语 书 。', 'Aku ingin membeli sebuah buku bahasa Mandarin.'),
  ['本 (běn) = penggolong untuk buku: 一本书. 件 untuk pakaian, 杯 untuk minuman, 个 umum.', '想 + kata kerja = ingin …: 想买.'])
q('这 个 学生 去年 学习 汉语 了 吗 ？', ['没有 ， 他 今年 学习 汉语', '学习 了 ， 他 学习 了 五 年', '学习 了 ， 他 去年 在 学校 学习', '不 知道 ， 他 没有 说'], 0, 'tersirat: ia menjawab “没有, 我今年学习”',
  [('Benar (tersirat). Pertanyaan “一年了吗？” dijawab “没有，我今年学习”: ia baru mulai tahun ini, jadi tahun lalu ia belum belajar. Tidak ada kalimat “tahun lalu aku belum belajar”; kamu menyimpulkannya.', '我 去年 没有 学习 汉语 。', 'Tahun lalu aku belum belajar bahasa Mandarin.'),
   ('%s = sudah belajar, lima tahun. Salah: ia belum satu tahun.' % P('学习 了 ， 他 学习 了 五 年'), '我 学习 了 五 年 。', 'Aku sudah belajar lima tahun.'),
   ('%s = sudah belajar tahun lalu di sekolah. Salah: jawabannya “没有” (belum).' % P('学习 了 ， 他 去年 在 学校 学习'), '去年 我 在 学校 学习 。', 'Tahun lalu aku belajar di sekolah.'),
   ('%s = tidak tahu, ia tidak bilang. Salah: dari “没有，我今年学习” kita bisa menyimpulkannya.' % P('不 知道 ， 他 没有 说'), '我 不 知道 他 的 名字 。', 'Aku tidak tahu namanya.')],
  'Ditanya “一年了吗？” ia menjawab “没有，我今年学习”: ia baru mulai tahun ini, jadi tahun lalu belum belajar.',
  ('我 今年 学习 汉语 。', 'Tahun ini aku belajar bahasa Mandarin.'),
  ['没有 (méi yǒu) sebagai jawaban atas “……了吗？” = belum / tidak.', 'Bandingkan kata waktu: 今年 (tahun ini) = baru mulai; 去年 (tahun lalu) = belum. Soal tersirat: pakai kata waktu sebagai bukti.'])
q('李先生 喜欢 这 个 学生 吗 ？', ['喜欢 ， 他 觉得 学生 非常 好', '不 喜欢 ， 书 太 贵 了', '不 喜欢 ， 学生 买 了 很 多 书', '不 知道 ， 他 没有 说'], 0, 'tersirat: “觉得他非常好” dan memberi buku murah',
  [('Benar (tersirat). Ia “觉得他非常好” dan memberi buku yang murah: ia menyukai pelajar itu. Tidak ada kalimat “aku suka dia”; kamu menyimpulkannya dari sikap dan tindakannya.', '我 喜欢 这 个 学生 。', 'Aku suka pelajar ini.'),
   ('%s = tidak suka, bukunya terlalu mahal. Salah: ia justru memberi buku yang murah.' % P('不 喜欢 ， 书 太 贵 了'), '这 本 书 太 贵 了 。', 'Buku ini terlalu mahal.'),
   ('%s = tidak suka, pelajar membeli banyak buku. Salah: pelajar hanya ingin membeli satu buku.' % P('不 喜欢 ， 学生 买 了 很 多 书'), '我 买 了 很 多 书 。', 'Aku membeli banyak buku.'),
   ('%s = tidak tahu, ia tidak bilang. Salah: dari “觉得他非常好” kita bisa menyimpulkannya.' % P('不 知道 ， 他 没有 说'), '我 不 知道 他 的 名字 。', 'Aku tidak tahu namanya.')],
  'Kalimat terakhir: “我觉得他非常好，给了他一本便宜的书” (wǒ jué de tā fēi cháng hǎo, gěi le tā yì běn pián yi de shū).',
  ('我 觉得 他 非常 好 。', 'Aku merasa dia sangat baik.'),
  ['觉得 (jué de) = merasa / menurutku: menyatakan pendapat. 非常 (fēi cháng) = sangat.', 'Soal tersirat perasaan: lihat kata penilaian (非常好) dan tindakan (memberi buku murah).'])

# ===== Dialog 1: Bertanya cara membaca huruf
q('小明 问 老师 什么 ？', ['这 个 字 怎么 读', '这 个 字 怎么 写', '中国 有 多 大', '老师 叫 什么 名字'], 0, 'tersurat: pertanyaan Xiao Ming',
  [('Benar. “这个字怎么读？” (huruf ini dibaca bagaimana?).', '这 个 字 怎么 读 ？', 'Huruf ini dibaca bagaimana?'),
   ('%s = huruf ini ditulis bagaimana. Salah: 读 (membaca) bukan 写 (menulis).' % P('这 个 字 怎么 写'), '这 个 字 怎么 写 ？', 'Huruf ini ditulis bagaimana?'),
   ('%s = seberapa besar Tiongkok. Tidak ditanyakan.' % P('中国 有 多 大'), '中国 非常 大 。', 'Tiongkok sangat besar.'),
   ('%s = nama guru. Tidak ditanyakan.' % P('老师 叫 什么 名字'), '老师 叫 什么 名字 ？', 'Guru bernama siapa?')],
  'Xiao Ming bertanya “这个字怎么读？” (zhè ge zì zěn me dú).',
  ('这 个 字 怎么 读 ？', 'Huruf ini dibaca bagaimana?'),
  ['怎么 (zěn me) + kata kerja = bagaimana melakukannya: 怎么读 (dibaca bagaimana), 怎么写 (ditulis bagaimana).', '读 dú (nada 2) = membaca / dibaca; 写 xiě (nada 3) = menulis.'])
# ===== Dialog 2: Menanyakan umur
q('小明 明年 几 岁 ？', ['二 十 岁', '二 十 一 岁', '十 九 岁', '二 十 二 岁'], 1, 'tersurat: umur tahun depan',
  [('%s = dua puluh tahun. Salah: itu umurnya tahun ini.' % P('二 十 岁'), '我 今年 二 十 岁 。', 'Tahun ini aku dua puluh tahun.'),
   ('Benar. “明年二十一岁” (tahun depan dua puluh satu tahun).', '我 明年 二 十 一 岁 。', 'Tahun depan aku dua puluh satu tahun.'),
   ('%s = sembilan belas tahun. Tidak disebut; itu umur tahun lalu.' % P('十 九 岁'), '去年 我 十 九 岁 。', 'Tahun lalu aku sembilan belas tahun.'),
   ('%s = dua puluh dua tahun. Tidak disebut dalam dialog.' % P('二 十 二 岁'), '他 二 十 二 岁 。', 'Dia dua puluh dua tahun.')],
  'Xiao Ming: “我今年二十岁，明年二十一岁” (wǒ jīn nián èr shí suì, míng nián èr shí yī suì).',
  ('我 明年 二 十 一 岁 。', 'Tahun depan aku dua puluh satu tahun.'),
  ['你多大？ (nǐ duō dà) = berapa umurmu? Jawab: 我 + angka + 岁. 今年 = tahun ini, 明年 = tahun depan.', 'Dengarkan kata waktu dulu (今年 atau 明年), baru angka.'])
# ===== Dialog 3: Mencari ponsel
q('小红 的 手机 找 到 了 吗 ？', ['找 到 了', '没有 找 到', '手机 在 小王 的 家', '手机 不 是 她 的'], 0, 'tersirat: “对, 在这儿! 谢谢你”',
  [('Benar (tersirat). Xiao Wang berkata ponsel ada di atas meja, dan Xiao Hong menjawab “对，在这儿！谢谢你” (benar, di sini! terima kasih): ia sudah menemukannya. Tidak ada kalimat “ponselku ketemu”; kamu menyimpulkannya.', '我 找 到 手机 了 。', 'Aku sudah menemukan ponselku.'),
   ('%s = belum ketemu. Salah: ia berkata “在这儿” dan berterima kasih.' % P('没有 找 到'), '我 没有 找 到 我 的 书 。', 'Aku belum menemukan bukuku.'),
   ('%s = ponsel ada di rumah Xiao Wang. Salah: ponsel ada di atas meja.' % P('手机 在 小王 的 家'), '他 的 手机 在 家 。', 'Ponselnya ada di rumah.'),
   ('%s = bukan miliknya. Salah: ia berkata “我的手机” (ponselku).' % P('手机 不 是 她 的'), '这 不 是 我 的 手机 。', 'Ini bukan ponselku.')],
  'Xiao Wang: “它在桌子上”; Xiao Hong: “对，在这儿！谢谢你”: ponselnya sudah ketemu.',
  ('我 看见 我 的 手机 了 。', 'Aku sudah melihat ponselku.'),
  ['看见 (kàn jiàn) = melihat / terlihat (hasil dari melihat). 找到 = menemukan (sesudah mencari).', '谢谢 (xièxie) sesudah informasi: tanda masalah selesai.'])
# ===== Dialog 4: Rencana belajar besok
q('小红 明天 会 做 什么 ？', ['去 学校 学习 汉语', '去 书店 买 书', '在 家 休息', '去 中国'], 0, 'tersirat: “我和你去吧”',
  [('Benar (tersirat). Xiao Li besok ke sekolah belajar bahasa Mandarin; Xiao Hong berkata “我也想学习，我和你去吧” (aku juga ingin belajar, aku pergi bersamamu): ia ikut. Tidak ada kalimat “aku pergi ke sekolah”; kamu menyimpulkannya.', '我 明天 去 学校 学习 。', 'Besok aku pergi ke sekolah belajar.'),
   ('%s = pergi ke toko buku membeli buku. Tidak disebut dalam dialog.' % P('去 书店 买 书'), '我 去 书店 买 书 。', 'Aku pergi ke toko buku membeli buku.'),
   ('%s = istirahat di rumah. Salah: ia justru ingin belajar.' % P('在 家 休息'), '我 在 家 休息 。', 'Aku istirahat di rumah.'),
   ('%s = pergi ke Tiongkok. Tidak disebut dalam dialog.' % P('去 中国'), '我 想 去 中国 。', 'Aku ingin pergi ke Tiongkok.')],
  'Xiao Hong: “我也想学习，我和你去吧”: ia ikut Xiao Li ke sekolah untuk belajar bahasa Mandarin.',
  ('我 和 你 去 学校 吧 。', 'Aku pergi ke sekolah bersamamu saja.'),
  ['和 + orang + 去 = pergi bersama seseorang. 吧 (ba) di akhir = ajakan atau keputusan lembut.', '也 (yě) = juga, sebelum kata kerja: 我也想学习 = aku juga ingin belajar.'])
# ===== Dialog 5: Rencana ke Tiongkok
q('小明 什么 时候 去 中国 ？', ['去年', '今年', '明年', '明天'], 1, 'tersurat: waktu pergi',
  [('%s = tahun lalu. Tidak disebut dalam dialog.' % P('去年'), '去年 我 在 中国 。', 'Tahun lalu aku di Tiongkok.'),
   ('Benar. “我今年去” (aku pergi tahun ini).', '我 今年 去 学校 。', 'Tahun ini aku pergi ke sekolah.'),
   ('%s = tahun depan. Salah: Xiao Hong menanyakan tahun depan, tetapi ia menjawab “不去” (tidak pergi); tahun depan ia di rumah.' % P('明年'), '明年 我 在 家 。', 'Tahun depan aku di rumah.'),
   ('%s = besok. Tidak disebut dalam dialog.' % P('明天'), '明天 我 去 公司 。', 'Besok aku pergi ke perusahaan.')],
  'Xiao Ming: “不去，我今年去。明年我在家” (bú qù, wǒ jīn nián qù. míng nián wǒ zài jiā).',
  ('我 今年 去 中国 。', 'Tahun ini aku pergi ke Tiongkok.'),
  ['Pertanyaan memakai 明年, jawabannya 不去 lalu mengoreksi: 我今年去. Dengarkan kata waktu di jawaban, bukan di pertanyaan.', '在家 = di rumah: 在 + tempat tanpa kata kerja lain = berada di tempat itu.'])

assert len(Q) == 20, len(Q)
GROUPS = [('s1', Q[0:5]), ('s2', Q[5:10]), ('s3', Q[10:15])] + [('d%d' % (i + 1), [Q[15 + i]]) for i in range(5)]
