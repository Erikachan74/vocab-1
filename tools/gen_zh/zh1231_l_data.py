"""Data Listening-49 (Mandarin HSK 1, Kamis 31 Des 2026): tema Tahun Baru: Kilas Balik dan Rencana. 3 cerita x 5 soal + 5 dialog singkat x 1 soal = 20 soal."""
from zh1231_l_lex import *

# ---------- CERITA ----------  (id, judul, kode penutur, deskripsi, [(kalimat dsl, terjemahan)])
STORIES = [
 ('s1', 'Dari sekolah ke kantor', 'm', 'Xiao Hong bercerita tentang tahun lalu dan tahun ini: dari sekolah ke perusahaan.', [
  ('我 叫 小红 ， 今年 我 二 十 四 岁 。', 'Aku bernama Xiao Hong, tahun ini usiaku dua puluh empat tahun.'),
  ('去年 我 在 学校 学习 ， 今年 我 在 公司 工作 。', 'Tahun lalu aku belajar di sekolah, tahun ini aku bekerja di perusahaan.'),
  ('工作 很 忙 ， 我 没有 时间 看 电影 ， 也 没有 时间 休息 。', 'Pekerjaannya sangat sibuk, aku tidak punya waktu menonton film dan juga tidak punya waktu beristirahat.'),
  ('在 公司 ， 我 认识 了 很 多 新 朋友 。', 'Di perusahaan aku berkenalan dengan banyak teman baru.'),
  ('去年 我 不 认识 他们 ， 现在 他们 是 我 的 好 朋友 。', 'Tahun lalu aku tidak mengenal mereka, sekarang mereka teman baikku.'),
  ('星期六 我们 一起 吃饭 ， 一起 说话 ， 我 很 高兴 。', 'Hari Sabtu kami makan bersama dan mengobrol bersama, aku sangat senang.'),
 ]),
 ('s2', 'Rencana ke Tiongkok', 'l', 'Xiao Ming punya rencana tahun depan: pergi ke Tiongkok untuk belajar bahasa Mandarin.', [
  ('我 叫 小明 ， 明年 我 想 去 中国 学习 汉语 。', 'Aku bernama Xiao Ming, tahun depan aku ingin pergi ke Tiongkok belajar bahasa Mandarin.'),
  ('现在 我 的 汉语 不 太 好 ， 只 会 说 “ 你好 ” 和 “ 谢谢 ” 。', 'Sekarang bahasa Mandarinku belum terlalu bagus, hanya bisa mengucapkan “halo” dan “terima kasih”.'),
  ('今年 我 工作 了 一 年 ， 有 一些 钱 。', 'Tahun ini aku sudah bekerja satu tahun, aku punya sedikit uang.'),
  ('一 月 我 要 买 飞机 票 ， 三 月 去 中国 。', 'Bulan Januari aku akan membeli tiket pesawat, bulan Maret pergi ke Tiongkok.'),
  ('爸爸 妈妈 说 ： “ 你 去 中国 ， 我们 很 想 你 。 ”', 'Ayah dan ibu berkata: “Kalau kamu pergi ke Tiongkok, kami akan sangat merindukanmu.”'),
  ('我 说 ： “ 我 会 经常 打电话 给 你们 。 ”', 'Aku berkata: “Aku akan sering menelepon kalian.”'),
  ('我 希望 在 中国 认识 很 多 新 朋友 。', 'Aku berharap bisa berkenalan dengan banyak teman baru di Tiongkok.'),
 ]),
 ('s3', 'Malam tahun baru di rumah', 'm', 'Xiao Li bercerita tentang malam 31 Desember di rumah bersama keluarga.', [
  ('今天 是 十 二 月 三 十 一 号 ， 晚上 我们 家人 都 在 家 。', 'Hari ini tanggal tiga puluh satu Desember, malam ini keluarga kami semua ada di rumah.'),
  ('妈妈 在 做 饺子 ， 爸爸 在 看 电视 。', 'Ibu sedang membuat pangsit, ayah sedang menonton TV.'),
  ('哥哥 昨天 回 家 了 ， 他 在 北京 工作 。', 'Kakak laki-lakiku kemarin pulang ke rumah, ia bekerja di Beijing.'),
  ('晚上 十 一 点 ， 我们 一起 吃 饺子 。', 'Pukul sebelas malam, kami makan pangsit bersama.'),
  ('十 二 点 ， 电视 里 的 人 说 ： “ 新年 快乐 ！ ”', 'Pukul dua belas, orang di TV berkata: “Selamat tahun baru!”'),
  ('我们 也 说 ： “ 新年 快乐 ！ ” 爸爸 给 我 和 哥哥 一 人 一 百 块 钱 。', 'Kami juga berkata: “Selamat tahun baru!” Ayah memberi aku dan kakakku masing-masing seratus yuan.'),
  ('我 想 ： 明年 我们 还 要 一起 吃 饺子 。', 'Aku berpikir: tahun depan kami masih akan makan pangsit bersama.'),
 ]),
]

# ---------- DIALOG ----------  m = wanita (sid 3), l = pria (sid 60)
DIALOGS = [
 ('d1', 'Tanggal berapa hari ini?', 'Xiao Ming bertanya tanggal kepada Xiao Hong menjelang tahun baru.', [
  ('l', '小明', '今天 几 月 几 号 ？', 'Hari ini tanggal berapa?'),
  ('m', '小红', '今天 十 二 月 三 十 一 号 ， 星期四 。', 'Hari ini tanggal tiga puluh satu Desember, hari Kamis.'),
  ('l', '小明', '明天 是 新年 ， 对 吗 ？', 'Besok tahun baru, benar kan?'),
  ('m', '小红', '对 ， 一 月 一 号 ， 星期五 。', 'Benar, satu Januari, hari Jumat.'),
 ]),
 ('d2', 'Ponsel baru', 'Xiao Ming dan Xiao Hong melihat ponsel baru di toko.', [
  ('l', '小明', '你 看 ， 这 个 新 手机 真 好看 ！', 'Lihat, ponsel baru ini bagus sekali!'),
  ('m', '小红', '对 ， 三 千 块 。', 'Benar, tiga ribu yuan.'),
  ('l', '小明', '太 贵 了 ， 明年 再 买 吧 。', 'Terlalu mahal, tahun depan beli lagi saja.'),
 ]),
 ('d3', 'Berkenalan', 'Dua orang bertemu untuk pertama kali dan saling memperkenalkan diri.', [
  ('m', '小红', '你好 ， 我 叫 小红 ， 去年 我 在 北京 工作 。', 'Halo, aku Xiao Hong, tahun lalu aku bekerja di Beijing.'),
  ('l', '小明', '你好 ， 我 叫 小明 ， 去年 我 在 学校 学习 。', 'Halo, aku Xiao Ming, tahun lalu aku belajar di sekolah.'),
  ('m', '小红', '认识 你 很 高兴 。', 'Senang berkenalan denganmu.'),
 ]),
 ('d4', 'Telepon dari kantor', 'Xiao Hong menelepon ayahnya pada malam tahun baru.', [
  ('m', '小红', '喂 ， 爸爸 ， 新年 快乐 ！ 明天 我 要 上班 ， 不 回 家 了 。', 'Halo, ayah, selamat tahun baru! Besok aku harus bekerja, tidak pulang lagi.'),
  ('l', '爸爸', '没关系 ， 你 工作 忙 ， 星期六 我们 去 看 你 。', 'Tidak apa-apa, kamu sibuk bekerja, hari Sabtu kami yang pergi menengokmu.'),
  ('m', '小红', '好 ， 我 在 家 等 你们 。', 'Baik, aku menunggu kalian di rumah.'),
 ]),
 ('d5', 'Undangan makan pangsit', 'Xiao Hong mengundang Xiao Ming ke rumahnya.', [
  ('m', '小红', '明天 晚上 你 有 时间 吗 ？', 'Besok malam apakah kamu punya waktu?'),
  ('l', '小明', '有 ， 什么 事 ？', 'Ada, ada apa?'),
  ('m', '小红', '来 我 家 吃 饺子 ， 家人 都 想 认识 你 。', 'Datanglah ke rumahku makan pangsit, seluruh keluargaku ingin berkenalan denganmu.'),
 ]),
]

# ---------- SOAL ----------
Q = []
LET = 'ABCD'


def P(dsl):
    s = S(dsl)
    return '%s (%s)' % (s.hz, s.py.lower())


TARGET = [2, 0, 3, 1, 0, 1, 3, 2, 0, 3, 0, 2, 1, 3, 2, 1, 0, 3, 2, 1]  # posisi jawaban benar per soal (A=0..D=3), sebaran merata


def q(qd, opts, ans, kind, why, ev, ex2, tips):
    t = TARGET[len(Q)]
    if t != ans:  # pindahkan opsi benar ke posisi target (urutan opsi lain tetap), opsi dan alasan ikut berpindah
        idx = [i for i in range(len(opts)) if i != ans]
        idx.insert(t, ans)
        opts = [opts[i] for i in idx]; why = [why[i] for i in idx]; ans = t
    right = '%s Jawaban benar: %s.' % (ev, LET[ans])
    Q.append(dict(q=qd, opts=opts, ans=ans, kind=kind, why=why, right=right, ex2=ex2, tips=tips))


def bad(opt, arti, alasan, ex, tr):
    return ('%s = %s. Salah: %s' % (P(opt), arti, alasan), ex, tr)


def EV(label, dsl):
    s = S(dsl)
    return '%s: “%s” (%s).' % (label, s.hz, s.py.lower())


# ===== Cerita 1: Dari sekolah ke kantor
q('小红 今年 几 岁 ？', ['二 十 二 岁', '二 十 三 岁', '二 十 四 岁', '二 十 五 岁'], 2, 'tersurat: usia Xiao Hong',
  [bad('二 十 二 岁', 'dua puluh dua tahun', 'yang disebut dua puluh empat; dua puluh dua tidak muncul.', '我 妹妹 二 十 二 岁 。', 'Adik perempuanku berumur dua puluh dua tahun.'),
   bad('二 十 三 岁', 'dua puluh tiga tahun', 'dua puluh tiga mirip dua puluh empat, tetapi angka satuannya berbeda (三 bukan 四).', '他 今年 二 十 三 岁 。', 'Tahun ini dia berumur dua puluh tiga tahun.'),
   ('Benar. “今年我二十四岁” (tahun ini usiaku dua puluh empat tahun).', '我 今年 二 十 四 岁 。', 'Tahun ini aku berumur dua puluh empat tahun.'),
   bad('二 十 五 岁', 'dua puluh lima tahun', 'dua puluh lima terlalu tua; yang disebut dua puluh empat.', '我 哥哥 二 十 五 岁 。', 'Kakak laki-lakiku berumur dua puluh lima tahun.')],
  EV('Kalimat pertama', '我 叫 小红 ， 今年 我 二 十 四 岁 。'),
  ('我 今年 二 十 六 岁 。', 'Tahun ini aku berumur dua puluh enam tahun.'),
  ['岁 (suì) = tahun (umur): 二十四岁 = dua puluh empat tahun. 今年 (jīn nián) = tahun ini (kata keterangan waktu, ditaruh sebelum kata kerja atau sesudah subjek). Tanya umur: 你今年几岁？',
   'Soal tersurat angka: dengarkan angka satuan sesudah 十: 三 (sān) dan 四 (sì) mirip, jadi cocokkan dengan huruf awalnya.'])
q('去年 小红 在 哪儿 学习 ？', ['在 学校', '在 公司', '在 饭店', '在 医院'], 0, 'tersurat: tempat belajar tahun lalu',
  [('Benar. “去年我在学校学习” (tahun lalu aku belajar di sekolah).', '去年 我 在 学校 学习 。', 'Tahun lalu aku belajar di sekolah.'),
   bad('在 公司', 'di perusahaan', 'perusahaan adalah tempat kerjanya tahun ini (今年), bukan tahun lalu.', '今年 我 在 公司 工作 。', 'Tahun ini aku bekerja di perusahaan.'),
   bad('在 饭店', 'di restoran', 'restoran tidak disebut dalam cerita.', '我们 在 饭店 吃 晚饭 。', 'Kami makan malam di restoran.'),
   bad('在 医院', 'di rumah sakit', 'rumah sakit tidak disebut; tidak ada yang sakit.', '医生 在 医院 工作 。', 'Dokter bekerja di rumah sakit.')],
  EV('Kalimat kedua', '去年 我 在 学校 学习 ， 今年 我 在 公司 工作 。'),
  ('去年 我 在 北京 学习 。', 'Tahun lalu aku belajar di Beijing.'),
  ['去年 (qù nián) = tahun lalu, 今年 = tahun ini, 明年 = tahun depan. Waktu ditaruh sebelum kata kerja: 去年我在学校学习. 在 + tempat + kata kerja = melakukan sesuatu di suatu tempat.',
   'Soal tersurat tempat dan waktu: pasangkan kata waktu (去年 atau 今年) dengan tempatnya.'])
q('小红 为什么 没有 时间 看 电影 ？', ['电影 票 太 贵 了', '她 不 喜欢 电影', '她 在 学校 学习', '她 的 工作 很 忙'], 3, 'tersurat: alasan tidak ada waktu',
  [bad('电影 票 太 贵 了', 'tiket film terlalu mahal', 'harga tiket tidak disebut; masalahnya adalah waktu, bukan uang.', '这 个 手机 太 贵 了 。', 'Ponsel ini terlalu mahal.'),
   bad('她 不 喜欢 电影', 'ia tidak suka film', 'ia tidak berkata tidak suka; ia hanya tidak punya waktu.', '我 不 喜欢 看 电视 。', 'Aku tidak suka menonton TV.'),
   bad('她 在 学校 学习', 'ia belajar di sekolah', 'itu kegiatan tahun lalu; tahun ini ia sudah bekerja di perusahaan.', '去年 我 在 学校 学习 。', 'Tahun lalu aku belajar di sekolah.'),
   ('Benar. “工作很忙，我没有时间看电影” (pekerjaan sangat sibuk, aku tidak punya waktu menonton film).', '我 的 工作 很 忙 。', 'Pekerjaanku sangat sibuk.')],
  EV('Kalimat ketiga', '工作 很 忙 ， 我 没有 时间 看 电影 ， 也 没有 时间 休息 。'),
  ('我 很 忙 ， 没有 时间 吃饭 。', 'Aku sangat sibuk, tidak punya waktu makan.'),
  ['没有 + 时间 + kata kerja = tidak punya waktu untuk …: 没有时间看电影. 忙 (máng) = sibuk. 时间 (shí jiān) = waktu. 为什么 (wèi shén me) = mengapa; jawabannya biasanya ada di kalimat sebelum atau sesudah “tidak punya waktu”.',
   'Soal tersurat alasan: cari kalimat dengan kata sifat penyebab (忙) tepat di samping kata yang ditanyakan.'])
q('小红 的 新 朋友 可能 是 谁 ？', ['去年 学校 的 同学', '她 的 家人', '在 公司 工作 的 人', '饭店 的 老师'], 2, 'tersirat: siapa teman barunya',
  [bad('去年 学校 的 同学', 'teman sekelas tahun lalu di sekolah', 'teman sekelas lama sudah dikenalnya; teman baru adalah orang yang belum ia kenal tahun lalu.', '去年 我 的 同学 都 在 学校 。', 'Tahun lalu teman-teman sekelasku semua di sekolah.'),
   bad('她 的 家人', 'anggota keluarganya', 'keluarga sudah ia kenal sejak kecil; itu bukan “teman baru”.', '我 的 家人 都 在 家 。', 'Semua anggota keluargaku ada di rumah.'),
   ('Benar (tersirat). Ia berkata “在公司，我认识了很多新朋友” dan tahun lalu belum kenal mereka. Cerita tidak menulis “mereka rekan kerja”, tetapi tempat perkenalannya adalah perusahaan.', '在 公司 工作 的 人 很 多 。', 'Orang yang bekerja di perusahaan itu banyak.'),
   bad('饭店 的 老师', 'guru di restoran', 'guru dan restoran tidak disebut; ia mengenal mereka di perusahaan.', '老师 在 学校 上课 。', 'Guru mengajar di sekolah.')],
  EV('Kalimat keempat dan kelima', '在 公司 ， 我 认识 了 很 多 新 朋友 。 去年 我 不 认识 他们 。'),
  ('我 在 学校 认识 了 他 。', 'Aku mengenalnya di sekolah.'),
  ['认识 (rèn shi) = mengenal / berkenalan: 认识了很多新朋友 = berkenalan dengan banyak teman baru. 在 + tempat + 认识 = bertemu dan berkenalan di tempat itu.',
   'Soal tersirat orang: tempat di kalimat 在公司 menunjukkan siapa orangnya, meski tidak disebut langsung.'])
q('小红 现在 怎么样 ？', ['很 忙 ， 也 很 高兴', '不 忙 ， 也 不 高兴', '很 忙 ， 不 高兴', '不 忙 ， 很 高兴'], 0, 'tersirat: keadaan dan perasaannya sekarang',
  [('Benar (tersirat). Pekerjaan sangat sibuk (忙), sedangkan setiap Sabtu ia makan dan mengobrol bersama teman baru dan “很高兴”. Tidak ada kalimat “aku sibuk tetapi senang”, tetapi dua fakta itu digabungkan.', '我 很 忙 ， 也 很 高兴 。', 'Aku sibuk, juga senang.'),
   bad('不 忙 ， 也 不 高兴', 'tidak sibuk dan tidak senang', 'ia jelas sibuk (没有时间休息) dan menyebut dirinya senang.', '我 不 忙 ， 也 不 累 。', 'Aku tidak sibuk, juga tidak lelah.'),
   bad('很 忙 ， 不 高兴', 'sibuk dan tidak senang', 'ia berkata 我很高兴 pada kalimat terakhir.', '他 很 忙 ， 不 高兴 。', 'Dia sibuk dan tidak senang.'),
   bad('不 忙 ， 很 高兴', 'tidak sibuk dan senang', 'ia sibuk: tidak punya waktu menonton film atau beristirahat.', '今天 我 不 忙 ， 很 高兴 。', 'Hari ini aku tidak sibuk, senang.')],
  EV('Kalimat ketiga dan terakhir', '工作 很 忙 ， 我 没有 时间 休息 。 星期六 我们 一起 吃饭 ， 一起 说话 ， 我 很 高兴 。'),
  ('现在 我 很 忙 ， 也 很 高兴 。', 'Sekarang aku sibuk, juga senang.'),
  ['也 (yě) = juga: 很忙，也很高兴 = sibuk, juga senang. 忙 dan 高兴 bisa berjalan bersama; kesibukan tidak otomatis berarti tidak senang.',
   'Soal tersirat keadaan: kumpulkan dua petunjuk dari bagian berbeda cerita sebelum memilih.'])

# ===== Cerita 2: Rencana ke Tiongkok
q('明年 小明 想 去 哪儿 做 什么 ？', ['去 北京 看 电影', '去 中国 学习 汉语', '去 学校 工作', '在 家 休息'], 1, 'tersurat: rencana tahun depan',
  [bad('去 北京 看 电影', 'pergi ke Beijing menonton film', 'menonton film tidak disebut; yang disebut belajar bahasa Mandarin di Tiongkok.', '我们 去 电影院 看 电影 。', 'Kami pergi ke bioskop menonton film.'),
   ('Benar. “明年我想去中国学习汉语” (tahun depan aku ingin pergi ke Tiongkok belajar bahasa Mandarin).', '我 想 去 中国 学习 汉语 。', 'Aku ingin pergi ke Tiongkok belajar bahasa Mandarin.'),
   bad('去 学校 工作', 'pergi ke sekolah bekerja', 'bekerja adalah kegiatannya tahun ini (今年), bukan rencana tahun depan.', '今年 我 在 公司 工作 。', 'Tahun ini aku bekerja di perusahaan.'),
   bad('在 家 休息', 'beristirahat di rumah', 'ia akan pergi ke Tiongkok, bukan tinggal di rumah.', '星期天 我 在 家 休息 。', 'Hari Minggu aku beristirahat di rumah.')],
  EV('Kalimat pertama', '我 叫 小明 ， 明年 我 想 去 中国 学习 汉语 。'),
  ('明年 我 想 去 北京 工作 。', 'Tahun depan aku ingin pergi ke Beijing bekerja.'),
  ['明年 (míng nián) = tahun depan; 想 + kata kerja = ingin …; 去 + tempat + kata kerja (连动句) = pergi ke tempat itu untuk melakukan sesuatu: 去中国学习汉语. 汉语 (hàn yǔ) = bahasa Mandarin.',
   'Soal tersurat rencana: cari kata 想 atau 要 dan kata kerja sesudahnya.'])
q('小明 现在 的 汉语 怎么样 ？', ['非常 好', '不 太 好', '他 一 个 字 也 不 会', '他 是 汉语 老师'], 1, 'tersurat: kemampuan bahasa Mandarin sekarang',
  [bad('非常 好', 'sangat bagus', 'ia berkata bahasa Mandarinnya belum terlalu bagus (不太好).', '他 的 汉语 非常 好 。', 'Bahasa Mandarinnya sangat bagus.'),
   ('Benar. “现在我的汉语不太好，只会说‘你好’和‘谢谢’” (sekarang bahasa Mandarinku belum terlalu bagus, hanya bisa mengucapkan “halo” dan “terima kasih”).', '我 的 汉语 不 太 好 。', 'Bahasa Mandarinku belum terlalu bagus.'),
   bad('他 一 个 字 也 不 会', 'ia sama sekali tidak bisa', 'ia masih bisa mengucapkan dua kata (你好 dan 谢谢), jadi bukan nol sama sekali.', '我 不 会 唱歌 。', 'Aku tidak bisa menyanyi.'),
   bad('他 是 汉语 老师', 'ia guru bahasa Mandarin', 'ia justru ingin belajar bahasa Mandarin di Tiongkok; ia bukan guru.', '他 是 我 的 汉语 老师 。', 'Dia guru bahasa Mandarinku.')],
  EV('Kalimat kedua', '现在 我 的 汉语 不 太 好 ， 只 会 说 “ 你好 ” 和 “ 谢谢 ” 。'),
  ('我 的 汉语 不 太 好 ， 只 会 说 “ 你好 ” 。', 'Bahasa Mandarinku belum terlalu bagus, hanya bisa mengucapkan “halo”.'),
  ['不 太 + kata sifat = tidak terlalu …: 不太好 = belum terlalu bagus (halus, lebih lembut daripada 不好). 只 (zhǐ) 会 = hanya bisa: 只会说你好 = hanya bisa bilang “halo”.',
   'Soal tersurat tingkat: perhatikan kata penguat (非常, 很, 不太) sebelum kata sifat.'])
q('小明 几 月 买 飞机 票 ？', ['十 二 月', '二 月', '三 月', '一 月'], 3, 'tersurat: bulan membeli tiket',
  [bad('十 二 月', 'bulan Desember', 'Desember adalah bulan sekarang; ia membeli tiket di bulan Januari tahun depan.', '十 二 月 有 三 十 一 天 。', 'Bulan Desember ada tiga puluh satu hari.'),
   bad('二 月', 'bulan Februari', 'Februari tidak disebut dalam cerita.', '二 月 我 不 在 家 。', 'Bulan Februari aku tidak di rumah.'),
   bad('三 月', 'bulan Maret', 'Maret adalah bulan ia berangkat ke Tiongkok, bukan bulan membeli tiket.', '三 月 我 去 中国 。', 'Bulan Maret aku pergi ke Tiongkok.'),
   ('Benar. “一月我要买飞机票，三月去中国” (bulan Januari aku akan membeli tiket pesawat, bulan Maret pergi ke Tiongkok).', '一 月 我 要 买 票 。', 'Bulan Januari aku akan membeli tiket.')],
  EV('Kalimat keempat', '一 月 我 要 买 飞机 票 ， 三 月 去 中国 。'),
  ('我 三 月 买 飞机 票 。', 'Bulan Maret aku membeli tiket pesawat.'),
  ['Bulan = angka + 月 (yuè): 一月 = Januari, 三月 = Maret, 十二月 = Desember. 飞机票 (fēi jī piào) = tiket pesawat; 票 (piào) = tiket (kata baru HSK 2, sama dengan Vocab 46). 要 + kata kerja = akan/harus melakukan.',
   'Soal tersurat bulan: ada dua bulan dalam satu kalimat; cocokkan bulan dengan kata kerjanya (买 atau 去).'])
q('小明 为什么 有 钱 买 飞机 票 ？', ['爸爸 妈妈 给 他 钱', '他 今年 工作 了 一 年', '他 去年 卖 了 手机', '他 在 中国 工作'], 1, 'tersirat: sumber uang',
  [bad('爸爸 妈妈 给 他 钱', 'ayah ibu memberinya uang', 'orang tua hanya berkata akan merindukannya; pemberian uang tidak disebut.', '妈妈 给 我 一 百 块 钱 。', 'Ibu memberiku seratus yuan.'),
   ('Benar (tersirat). Ia berkata “今年我工作了一年，有一些钱” (tahun ini sudah bekerja satu tahun, punya sedikit uang). Cerita tidak memakai “karena”, tetapi urutan kalimat menunjukkan sumber uangnya.', '我 工作 了 一 年 ， 有 一些 钱 。', 'Aku sudah bekerja satu tahun, punya sedikit uang.'),
   bad('他 去年 卖 了 手机', 'tahun lalu ia menjual ponsel', 'menjual ponsel tidak disebut dalam cerita.', '他 卖 了 一 个 手机 。', 'Dia menjual sebuah ponsel.'),
   bad('他 在 中国 工作', 'ia bekerja di Tiongkok', 'ia belum pergi ke Tiongkok; ia bekerja tahun ini di tempat asalnya.', '我 明年 想 去 中国 工作 。', 'Tahun depan aku ingin pergi ke Tiongkok bekerja.')],
  EV('Kalimat ketiga', '今年 我 工作 了 一 年 ， 有 一些 钱 。'),
  ('我 有 一些 钱 ， 想 买 手机 。', 'Aku punya sedikit uang, ingin membeli ponsel.'),
  ['工作了一年 = sudah bekerja satu tahun (kata kerja + 了 + lama waktu); 一些 (yì xiē) = beberapa/sedikit: 有一些钱 = punya sedikit uang. 钱 (qián) = uang.',
   'Soal tersirat sumber: sebelum memilih, tanyakan “kalimat mana yang menyebut uang?”.'])
q('爸爸 妈妈 对 小明 去 中国 觉得 怎么样 ？', ['他们 会 很 想 他', '他们 不 想 他 去', '他们 也 想 去 中国', '他们 不 认识 他'], 0, 'tersirat: perasaan orang tua',
  [('Benar (tersirat). Mereka tidak melarang; mereka berkata “我们很想你” (kami akan sangat merindukanmu). Kalimat itu menunjukkan mereka mengizinkan tetapi akan sedih saat berpisah.', '爸爸 妈妈 很 想 我 。', 'Ayah dan ibu sangat merindukanku.'),
   bad('他们 不 想 他 去', 'mereka tidak ingin ia pergi', 'orang tua tidak melarang atau menolak; mereka hanya berkata akan merindukannya.', '我 不 想 去 学校 。', 'Aku tidak ingin pergi ke sekolah.'),
   bad('他们 也 想 去 中国', 'mereka juga ingin ke Tiongkok', 'yang disebut adalah “merindukan kamu”, bukan keinginan ikut.', '我们 也 想 去 中国 。', 'Kami juga ingin pergi ke Tiongkok.'),
   bad('他们 不 认识 他', 'mereka tidak mengenalnya', 'mereka orang tuanya; tentu mereka mengenalnya.', '我 不 认识 他 。', 'Aku tidak mengenalnya.')],
  EV('Kalimat kelima', '爸爸 妈妈 说 ： “ 你 去 中国 ， 我们 很 想 你 。 ”'),
  ('你 不 在 家 ， 我 很 想 你 。', 'Kamu tidak di rumah, aku sangat merindukanmu.'),
  ['想 (xiǎng) punya dua arti: 想 + kata kerja = ingin (我想去) dan 想 + orang = merindukan (我很想你). Di sini 想 + 你 = merindukanmu.',
   'Soal tersirat perasaan: lihat apa yang diucapkan orang tua, bukan hanya apa yang dilakukan tokoh utama.'])

# ===== Cerita 3: Malam tahun baru di rumah
q('晚上 他们 几 点 吃 饺子 ？', ['九 点', '十 点', '十 一 点', '十 二 点'], 2, 'tersurat: jam makan pangsit',
  [bad('九 点', 'pukul sembilan', 'pukul sembilan tidak disebut; mereka makan lebih malam.', '我 九 点 起床 。', 'Aku bangun pukul sembilan.'),
   bad('十 点', 'pukul sepuluh', 'pukul sepuluh tidak disebut; yang disebut sebelas.', '我们 十 点 上课 。', 'Kami masuk pelajaran pukul sepuluh.'),
   ('Benar. “晚上十一点，我们一起吃饺子” (pukul sebelas malam, kami makan pangsit bersama).', '晚上 十 一 点 吃 饺子 。', 'Pukul sebelas malam makan pangsit.'),
   bad('十 二 点', 'pukul dua belas', 'pukul dua belas adalah saat mereka mengucapkan selamat tahun baru, bukan saat makan.', '十 二 点 说 新年 快乐 。', 'Pukul dua belas mengucapkan selamat tahun baru.')],
  EV('Kalimat keempat', '晚上 十 一 点 ， 我们 一起 吃 饺子 。'),
  ('我们 晚上 九 点 吃 饺子 。', 'Kami makan pangsit pukul sembilan malam.'),
  ['Jam = angka + 点 (diǎn): 十一点 (shí yī diǎn) = pukul sebelas; 十二点 = pukul dua belas. 饺子 (jiǎo zi) = pangsit/jiaozi; 一起 (yì qǐ) = bersama.',
   'Soal tersurat jam: ada dua jam berdekatan (十一点 dan 十二点); cocokkan jam dengan kegiatannya.'])
q('谁 在 看 电视 ？', ['妈妈', '我', '爸爸', '哥哥'], 2, 'tersurat: yang menonton TV',
  [bad('妈妈', 'ibu', 'ibu sedang membuat pangsit (做饺子), bukan menonton TV.', '妈妈 在 做 饭 。', 'Ibu sedang memasak.'),
   bad('我', 'aku', 'narator tidak menyebut dirinya menonton TV.', '我 在 家 看书 。', 'Aku membaca buku di rumah.'),
   ('Benar. “爸爸在看电视” (ayah sedang menonton TV).', '爸爸 在 看 电视 。', 'Ayah sedang menonton TV.'),
   bad('哥哥', 'kakak laki-laki', 'kakak baru pulang dan bekerja di Beijing; ia tidak disebut menonton TV.', '哥哥 在 北京 工作 。', 'Kakak laki-laki bekerja di Beijing.')],
  EV('Kalimat kedua', '妈妈 在 做 饺子 ， 爸爸 在 看 电视 。'),
  ('爸爸 在 家 看 电视 。', 'Ayah menonton TV di rumah.'),
  ['在 + kata kerja = sedang …: 爸爸在看电视 = ayah sedang menonton TV. Dua anggota keluarga disebut dalam satu kalimat; cocokkan nama dengan kegiatannya.',
   'Soal tersurat pelaku: urutan nama dan kata kerja pada kalimat yang sama tidak boleh tertukar.'])
q('爸爸 给 他们 多少 钱 ？', ['一 人 十 块', '一 人 五 十 块', '一 人 两 百 块', '一 人 一 百 块'], 3, 'tersurat: jumlah uang dari ayah',
  [bad('一 人 十 块', 'per orang sepuluh yuan', 'sepuluh terlalu sedikit; yang disebut seratus.', '一 个 杯子 十 块 。', 'Satu gelas sepuluh yuan.'),
   bad('一 人 五 十 块', 'per orang lima puluh yuan', 'lima puluh tidak disebut; yang disebut seratus.', '这 本 书 五 十 块 。', 'Buku ini lima puluh yuan.'),
   bad('一 人 两 百 块', 'per orang dua ratus yuan', 'dua ratus terlalu banyak; yang disebut seratus (一百).', '这 件 衣服 两 百 块 。', 'Baju ini dua ratus yuan.'),
   ('Benar. “爸爸给我和哥哥一人一百块钱” (ayah memberi aku dan kakakku masing-masing seratus yuan).', '妈妈 给 我 一 百 块 钱 。', 'Ibu memberiku seratus yuan.')],
  EV('Kalimat keenam', '我们 也 说 ： “ 新年 快乐 ！ ” 爸爸 给 我 和 哥哥 一 人 一 百 块 钱 。'),
  ('爸爸 给 我 一 百 块 钱 。', 'Ayah memberiku seratus yuan.'),
  ['Uang: angka + 块 (kuài) = yuan; 一百块 = seratus yuan; 两百块 = dua ratus yuan (百 didahului 两, bukan 二). 一人一百块 = seratus yuan per orang. 给 + orang + uang = memberi seseorang uang.',
   'Soal tersurat jumlah: dengarkan angka sebelum 百 atau 十; 一百 dan 两百 hanya beda di angka depan.'])
q('哥哥 可能 住 在 哪儿 ？', ['在 家', '在 北京', '在 学校', '在 饭店'], 1, 'tersirat: tempat tinggal kakak',
  [bad('在 家', 'di rumah', 'kakak “昨天回家了” (baru pulang kemarin), artinya ia biasanya tidak tinggal di rumah.', '我 昨天 回 家 了 。', 'Kemarin aku pulang ke rumah.'),
   ('Benar (tersirat). Kakak “昨天回家了，他在北京工作”: ia pulang ke rumah kemarin dan bekerja di Beijing, jadi biasanya ia tinggal di Beijing. Cerita tidak berkata “ia tinggal di Beijing”, tetapi dua fakta itu menunjukkannya.', '他 在 北京 工作 ， 住 在 北京 。', 'Dia bekerja di Beijing, tinggal di Beijing.'),
   bad('在 学校', 'di sekolah', 'sekolah tidak disebut; ia sudah bekerja.', '孩子 们 在 学校 学习 。', 'Anak-anak belajar di sekolah.'),
   bad('在 饭店', 'di restoran', 'restoran tidak disebut dalam cerita.', '我们 在 饭店 吃饭 。', 'Kami makan di restoran.')],
  EV('Kalimat ketiga', '哥哥 昨天 回 家 了 ， 他 在 北京 工作 。'),
  ('姐姐 在 北京 工作 ， 住 在 北京 。', 'Kakak perempuan bekerja di Beijing, tinggal di Beijing.'),
  ['回家 (huí jiā) = pulang ke rumah; 昨天 (zuó tiān) = kemarin. Orang yang “pulang ke rumah” biasanya tidak tinggal di sana setiap hari. 北京 (Běi jīng) = Beijing.',
   'Soal tersirat tempat: gabungkan kata kerja gerak (回家) dengan tempat kerja (在北京).'])
q('明年 小李 想 做 什么 ？', ['去 北京 工作', '不 在 家 吃 饺子', '和 家人 一起 吃 饺子', '买 一 个 新 手机'], 2, 'tersirat: harapan tahun depan',
  [bad('去 北京 工作', 'pergi ke Beijing bekerja', 'yang bekerja di Beijing adalah kakaknya, bukan Xiao Li.', '哥哥 在 北京 工作 。', 'Kakak laki-laki bekerja di Beijing.'),
   bad('不 在 家 吃 饺子', 'tidak makan pangsit di rumah', 'kebalikannya: ia ingin tahun depan masih makan pangsit bersama.', '我 不 在 家 吃饭 。', 'Aku tidak makan di rumah.'),
   ('Benar (tersirat). “明年我们还要一起吃饺子” (tahun depan kami masih akan makan pangsit bersama). Ia tidak menulis “aku suka malam ini”, tetapi keinginan mengulanginya menunjukkan ia menikmatinya.', '明年 我们 还 要 一起 吃 饺子 。', 'Tahun depan kami masih akan makan pangsit bersama.'),
   bad('买 一 个 新 手机', 'membeli ponsel baru', 'ponsel tidak disebut dalam cerita ini.', '我 想 买 一 个 新 手机 。', 'Aku ingin membeli sebuah ponsel baru.')],
  EV('Kalimat terakhir', '我 想 ： 明年 我们 还 要 一起 吃 饺子 。'),
  ('明年 我们 还 要 一起 看 电影 。', 'Tahun depan kami masih akan menonton film bersama.'),
  ['还 (hái) + 要 = masih akan / tetap akan: 明年还要一起吃饺子 = tahun depan masih akan makan pangsit bersama. Orang yang ingin mengulang sesuatu biasanya menikmatinya.',
   'Soal tersirat harapan: kalimat penutup cerita sering memuat pesan perasaan tokoh.'])

# ===== Dialog 1: Tanggal berapa hari ini?
q('明天 是 几 月 几 号 ？', ['十 二 月 三 十 一 号', '一 月 一 号', '一 月 二 号', '十 二 月 三 十 号'], 1, 'tersurat: tanggal besok',
  [bad('十 二 月 三 十 一 号', 'tanggal 31 Desember', 'itu tanggal hari ini; yang ditanya tanggal besok.', '今天 十 二 月 三 十 一 号 。', 'Hari ini tanggal tiga puluh satu Desember.'),
   ('Benar. “对，一月一号，星期五” (benar, satu Januari, hari Jumat).', '明天 是 一 月 一 号 。', 'Besok tanggal satu Januari.'),
   bad('一 月 二 号', 'tanggal 2 Januari', 'tanggal 2 Januari adalah lusa; besok tanggal satu.', '一 月 二 号 我 上班 。', 'Tanggal dua Januari aku bekerja.'),
   bad('十 二 月 三 十 号', 'tanggal 30 Desember', 'tanggal 30 Desember adalah kemarin.', '昨天 是 十 二 月 三 十 号 。', 'Kemarin tanggal tiga puluh Desember.')],
  EV('Baris keempat', '对 ， 一 月 一 号 ， 星期五 。'),
  ('明天 是 二 月 十 号 。', 'Besok tanggal sepuluh Februari.'),
  ['Tanggal: bulan + 月 + tanggal + 号 (hào): 一月一号 = 1 Januari; urutan dari besar ke kecil (bulan lalu tanggal, lalu hari). 新年 (xīn nián) = tahun baru.',
   'Soal tersurat tanggal: dengarkan angka bulan dan tanggal; “hari ini” dan “besok” berbeda satu hari.'])
# ===== Dialog 2: Ponsel baru
q('小明 今天 会 买 这 个 手机 吗 ？', ['会 ， 他 觉得 很 便宜', '会 ， 他 有 很 多 钱', '不 知道 ， 他 没有 说', '不 会 ， 他 觉得 太 贵 了'], 3, 'tersirat: jadi membeli atau tidak',
  [bad('会 ， 他 觉得 很 便宜', 'ya, ia merasa sangat murah', 'ia berkata 太贵了 (terlalu mahal), bukan murah.', '这 个 手机 很 便宜 。', 'Ponsel ini sangat murah.'),
   bad('会 ， 他 有 很 多 钱', 'ya, ia punya banyak uang', 'banyaknya uang tidak disebut; ia justru menunda pembelian.', '他 有 很 多 钱 。', 'Dia punya banyak uang.'),
   bad('不 知道 ， 他 没有 说', 'tidak tahu, ia tidak mengatakannya', 'ia tidak berkata “tidak beli”, tetapi “太贵了，明年再买吧” sudah menunjukkan keputusannya.', '我 不 知道 他 的 名字 。', 'Aku tidak tahu namanya.'),
   ('Benar (tersirat). “太贵了，明年再买吧” (terlalu mahal, tahun depan beli lagi saja). Ia tidak berkata “hari ini aku tidak beli”, tetapi menunda ke tahun depan berarti tidak membelinya sekarang.', '太 贵 了 ， 我 明年 再 买 。', 'Terlalu mahal, tahun depan aku beli lagi.')],
  EV('Baris ketiga', '太 贵 了 ， 明年 再 买 吧 。'),
  ('这 个 手机 太 贵 了 ， 我 不 买 。', 'Ponsel ini terlalu mahal, aku tidak beli.'),
  ['太 + kata sifat + 了 = terlalu …: 太贵了 = terlalu mahal. 再 (zài) + kata kerja = melakukan lagi nanti (belum terjadi): 明年再买 = tahun depan baru beli. 吧 (ba) melunakkan kalimat.',
   'Soal tersirat keputusan: 再 + waktu mendatang berarti “bukan sekarang”.'])
# ===== Dialog 3: Berkenalan
q('小红 去年 在 哪儿 工作 ？', ['在 北京', '在 学校', '在 饭店', '在 医院'], 0, 'tersurat: tempat kerja tahun lalu',
  [('Benar. “去年我在北京工作” (tahun lalu aku bekerja di Beijing).', '去年 我 在 北京 工作 。', 'Tahun lalu aku bekerja di Beijing.'),
   bad('在 学校', 'di sekolah', 'sekolah adalah tempat belajar Xiao Ming tahun lalu, bukan tempat kerja Xiao Hong.', '去年 我 在 学校 学习 。', 'Tahun lalu aku belajar di sekolah.'),
   bad('在 饭店', 'di restoran', 'restoran tidak disebut dalam dialog.', '我 在 饭店 工作 。', 'Aku bekerja di restoran.'),
   bad('在 医院', 'di rumah sakit', 'rumah sakit tidak disebut dalam dialog.', '她 在 医院 工作 。', 'Dia bekerja di rumah sakit.')],
  EV('Baris pertama', '你好 ， 我 叫 小红 ， 去年 我 在 北京 工作 。'),
  ('我 去年 在 北京 学习 ， 今年 在 北京 工作 。', 'Tahun lalu aku belajar di Beijing, tahun ini bekerja di Beijing.'),
  ['在 + tempat + 工作 = bekerja di tempat itu; 工作 (gōng zuò) = bekerja (kata kerja) dan pekerjaan (kata benda). 认识你很高兴 = senang berkenalan denganmu (sapaan saat pertama bertemu).',
   'Soal tersurat tempat: dua orang menyebut tempat berbeda; perhatikan siapa yang berbicara.'])
# ===== Dialog 4: Telepon dari kantor
q('爸爸 为什么 说 “ 星期六 我们 去 看 你 ” ？', ['小红 生病 了', '他们 要 去 公司 工作', '他们 想 去 北京 买 东西', '小红 明天 不 回 家 ， 他们 想 看 她'], 3, 'tersirat: alasan ayah akan datang',
  [bad('小红 生病 了', 'Xiao Hong sakit', 'sakit tidak disebut dalam dialog.', '她 生病 了 ， 在 家 休息 。', 'Dia sakit, beristirahat di rumah.'),
   bad('他们 要 去 公司 工作', 'mereka akan pergi ke perusahaan bekerja', 'bekerja adalah kegiatan Xiao Hong; ayah hanya menawarkan menengoknya.', '他 在 公司 工作 。', 'Dia bekerja di perusahaan.'),
   bad('他们 想 去 北京 买 东西', 'mereka ingin ke Beijing berbelanja', 'berbelanja tidak disebut; tujuannya menengok Xiao Hong.', '我 想 去 商店 买 东西 。', 'Aku ingin pergi ke toko membeli barang.'),
   ('Benar (tersirat). Xiao Hong berkata besok ia harus bekerja dan tidak pulang; ayah menjawab “星期六我们去看你”. Ia tidak berkata “karena kamu tidak pulang”, tetapi kalimat itu menjadi jalan keluar agar tetap bertemu.', '你 不 回 家 ， 我们 去 看 你 。', 'Kamu tidak pulang, kami yang menengokmu.')],
  EV('Baris pertama dan kedua', '明天 我 要 上班 ， 不 回 家 了 。 没关系 ， 星期六 我们 去 看 你 。'),
  ('你 不 回 家 ， 我 去 看 你 。', 'Kamu tidak pulang, aku yang menengokmu.'),
  ['上班 (shàng bān) = berangkat/masuk kerja; 不 + 回家 + 了 = tidak pulang lagi (了 menandai rencana berubah). 没关系 (méi guān xi) = tidak apa-apa. 看 + orang = menengok seseorang.',
   'Soal tersirat alasan: jawaban sering berupa “jalan keluar” untuk masalah yang disebut sebelumnya.'])
# ===== Dialog 5: Undangan makan pangsit
q('小红 请 小明 做 什么 ？', ['去 电影院 看 电影', '去 学校 学习', '去 她 家 吃 饺子', '去 公司 工作'], 2, 'tersurat: ajakan Xiao Hong',
  [bad('去 电影院 看 电影', 'pergi ke bioskop menonton film', 'bioskop tidak disebut; ia diundang ke rumah.', '我们 去 电影院 看 电影 。', 'Kami pergi ke bioskop menonton film.'),
   bad('去 学校 学习', 'pergi ke sekolah belajar', 'sekolah tidak disebut dalam dialog.', '我 去 学校 学习 。', 'Aku pergi ke sekolah belajar.'),
   ('Benar. “来我家吃饺子，家人都想认识你” (datanglah ke rumahku makan pangsit, seluruh keluargaku ingin berkenalan denganmu).', '来 我 家 吃 饺子 。', 'Datanglah ke rumahku makan pangsit.'),
   bad('去 公司 工作', 'pergi ke perusahaan bekerja', 'bekerja tidak disebut; ia diundang makan.', '我 去 公司 工作 。', 'Aku pergi ke perusahaan bekerja.')],
  EV('Baris ketiga', '来 我 家 吃 饺子 ， 家人 都 想 认识 你 。'),
  ('明天 来 我 家 吃饭 吧 。', 'Besok datanglah ke rumahku makan, ya.'),
  ['来 + tempat + kata kerja = datang ke tempat itu untuk …: 来我家吃饺子. 家人 (jiā rén) = anggota keluarga; 都 (dōu) = semuanya; 想 + 认识 = ingin berkenalan.',
   'Soal tersurat ajakan: cari kalimat dengan kata kerja 来 atau 去 lalu tempatnya.'])

GROUPS = [('s1', Q[0:5]), ('s2', Q[5:10]), ('s3', Q[10:15])] + [('d%d' % (i + 1), [Q[15 + i]]) for i in range(5)]
