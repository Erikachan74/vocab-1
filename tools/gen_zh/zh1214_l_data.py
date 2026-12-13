"""Data Listening-23 (Mandarin HSK 1, Senin 14 Des 2026): tema Kesehatan, ke dokter dan sakit. 3 cerita x 5 soal + 5 dialog singkat x 1 soal = 20 soal."""
from zh1214_l_lex import *

# ---------- CERITA ----------  (id, judul, kode penutur, deskripsi, [(kalimat dsl, terjemahan)])
STORIES = [
 ('s1', 'Hari ini aku sakit', 'm', 'Xiao Hong bercerita tentang hari ia sakit dan pergi ke rumah sakit bersama ibu.', [
  ('我 叫 小红 ， 今天 早上 我 生病 了 。', 'Aku bernama Xiao Hong, pagi ini aku sakit.'),
  ('我 很 热 ， 也 不 想 吃 饭 。', 'Badanku sangat panas, dan aku juga tidak mau makan.'),
  ('妈妈 给 医生 打电话 。', 'Ibu menelepon dokter.'),
  ('医生 说 ： “ 请 你们 下午 来 医院 。 ”', 'Dokter berkata: “Silakan datang ke rumah sakit sore ini.”'),
  ('下午 ， 妈妈 和 我 去 医院 看病 ， 医生 说 ： “ 没事 ， 在 家 休息 两 天 。 ”', 'Sore harinya ibu dan aku pergi ke rumah sakit untuk berobat, dokter berkata: “Tidak apa-apa, istirahatlah di rumah dua hari.”'),
  ('晚上 ， 我 在 房间 睡觉 ， 妈妈 在 家 做饭 。', 'Malamnya aku tidur di kamar, ibu memasak di rumah.'),
  ('明天 早上 ， 我 不|bú 热 了 ， 也 想 吃 饭 了 。', 'Besok pagi aku sudah tidak panas lagi, dan sudah mau makan lagi.'),
 ]),
 ('s2', 'Xiao Li tidak masuk kelas', 'l', 'Xiao Wang bercerita tentang temannya yang sakit dan tidak datang ke kelas.', [
  ('我 叫 小王 ， 今天 小李 没 来 上课 。', 'Aku bernama Xiao Wang, hari ini Xiao Li tidak datang ke kelas.'),
  ('老师 问 ： “ 小李 在 哪儿 ？ ”', 'Guru bertanya: “Xiao Li di mana?”'),
  ('我 说 ： “ 他 生病 了 ， 昨天 晚上 去 医院 了 。 ”', 'Aku berkata: “Dia sakit, kemarin malam dia pergi ke rumah sakit.”'),
  ('老师 说 ： “ 你 下课 给 他 打电话 吧 。 ”', 'Guru berkata: “Telepon dia setelah kelas, ya.”'),
  ('下课 ， 我 给 小李 打电话 ， 他 说 ： “ 对不起 ， 我 今天 不 能 去 学校 ， 我 要 睡觉 。 ”', 'Setelah kelas, aku menelepon Xiao Li, dia berkata: “Maaf, hari ini aku tidak bisa pergi ke sekolah, aku mau tidur.”'),
  ('我 说 ： “ 没关系 ， 你 多 休息 。 ”', 'Aku berkata: “Tidak apa-apa, banyaklah istirahat.”'),
  ('小李 说 ： “ 谢谢 你 ， 明天 见 ！ ”', 'Xiao Li berkata: “Terima kasih, sampai jumpa besok!”'),
 ]),
 ('s3', 'David terlalu sibuk', 'l', 'David bercerita tentang minggu yang sangat sibuk, lalu jatuh sakit dan pergi ke dokter.', [
  ('我 叫 大卫 ， 我 在 公司 工作 。', 'Aku bernama David, aku bekerja di kantor.'),
  ('这 个 星期 我 很 忙 ， 晚上 十 二 点 睡觉 。', 'Minggu ini aku sangat sibuk, malam hari tidur pukul dua belas.'),
  ('今天 早上 ， 我 觉得 很 冷 ， 也 想 睡觉 。', 'Pagi ini aku merasa sangat dingin, dan juga mau tidur.'),
  ('朋友 小李 说 ： “ 你 去 医院 看病 吧 。 ”', 'Temanku Xiao Li berkata: “Pergilah berobat ke rumah sakit.”'),
  ('我 说 ： “ 不要 ， 我 太 忙 了 ， 没有 时间 。 ”', 'Aku berkata: “Tidak usah, aku terlalu sibuk, tidak ada waktu.”'),
  ('小李 说 ： “ 你 生病 了 ， 今天 不要 上班 ， 去 看 医生 。 ”', 'Xiao Li berkata: “Kamu sakit, hari ini jangan bekerja, pergilah menemui dokter.”'),
  ('我 去 了 医院 ， 医生 说 ： “ 你 太 忙 了 ， 要 多 休息 。 ”', 'Aku pergi ke rumah sakit, dokter berkata: “Kamu terlalu sibuk, harus lebih banyak istirahat.”'),
 ]),
]

# ---------- DIALOG ----------  m = wanita (sid 3), l = pria (sid 60)
DIALOGS = [
 ('d1', 'Izin sakit kepada guru', 'Seorang murid menelepon gurunya karena sakit.', [
  ('m', '小红', '老师 ， 我 今天 不 能 去 学校 ， 我 生病 了 。', 'Guru, hari ini aku tidak bisa pergi ke sekolah, aku sakit.'),
  ('l', '老师', '好 ， 你 在 家 休息 吧 。', 'Baik, istirahatlah di rumah.'),
  ('m', '小红', '谢谢 老师 ， 对不起 。', 'Terima kasih, Guru, maaf.'),
 ]),
 ('d2', 'Menjenguk di rumah sakit', 'Seorang teman menanyakan keadaan temannya yang dirawat.', [
  ('l', '小王', '小李 ， 你 好 一些 了 吗 ？', 'Xiao Li, apakah kamu sudah lebih baik?'),
  ('m', '小李', '好 一些 了 ， 医生 说 明天 我 可以 回 家 。', 'Sudah lebih baik, dokter bilang besok aku boleh pulang.'),
  ('l', '小王', '太 好 了 ！ 明天 我 来 找 你 。', 'Bagus sekali! Besok aku datang menemuimu.'),
 ]),
 ('d3', 'Pakai baju tebal di cuaca panas', 'Seorang ayah heran melihat putrinya memakai banyak baju.', [
  ('l', '爸爸', '今天 天气 很 热 ， 你 怎么 穿 三 件 衣服 ？', 'Hari ini cuaca panas sekali, kenapa kamu memakai tiga helai baju?'),
  ('m', '女儿', '爸爸 ， 我 觉得 很 冷 ， 也 想 睡觉 。', 'Ayah, aku merasa sangat dingin, dan juga mau tidur.'),
  ('l', '爸爸', '我们 去 医院 吧 。', 'Ayo kita pergi ke rumah sakit.'),
 ]),
 ('d4', 'Belum mau tidur', 'Seorang ibu menegur anaknya yang masih menonton TV malam hari.', [
  ('m', '妈妈', '小明 ， 现在 十 一|yī 点 了 ， 你 不|bú 睡觉 吗 ？', 'Xiao Ming, sekarang sudah pukul sebelas, kamu tidak tidur?'),
  ('l', '小明', '我 在 看 电视 ， 不 想 睡觉 。', 'Aku sedang menonton TV, tidak mau tidur.'),
  ('m', '妈妈', '明天 你 要 上学 ， 去 睡觉 吧 。', 'Besok kamu harus berangkat sekolah, pergilah tidur.'),
 ]),
 ('d5', 'Menelepon rumah sakit', 'Seorang pasien menelepon rumah sakit untuk membuat janji.', [
  ('m', '小红', '喂 ， 请问 ， 明天 上午 医院 有 医生 吗 ？', 'Halo, permisi, besok pagi apakah ada dokter di rumah sakit?'),
  ('l', '医生', '有 ， 您 九 点 来 ， 可以 吗 ？', 'Ada, Anda datang pukul sembilan, bagaimana?'),
  ('m', '小红', '好 ， 谢谢 ！ 明天 见 。', 'Baik, terima kasih! Sampai besok.'),
 ]),
]

# ---------- SOAL ----------
Q = []


def q(qd, opts, ans, kind, why, right, ex2, tips):
    Q.append(dict(q=qd, opts=opts, ans=ans, kind=kind, why=why, right=right, ex2=ex2, tips=tips))


# ===== Cerita 1: Hari ini aku sakit
q('小红 今天 怎么了 ？', ['很 忙', '生病 了', '不|bú 在 家', '去 学校 了'], 1, 'tersurat: keadaan Xiao Hong',
  [('很忙 (hěn máng) = sangat sibuk. Salah: Xiao Hong tidak bercerita tentang kesibukan; pagi itu ia “生病了”.', '我 今天 很 忙 。', 'Hari ini aku sangat sibuk.'),
   ('Benar. “今天早上我生病了” (pagi ini aku sakit).', '我 今天 生病 了 。', 'Hari ini aku sakit.'),
   ('不在家 (bú zài jiā) = tidak ada di rumah. Salah: cerita tidak mengatakan ia di luar; yang dikatakan ia sakit dan ibu menelepon dokter.', '他 不|bú 在 家 。', 'Dia tidak ada di rumah.'),
   ('去学校了 (qù xué xiào le) = sudah pergi ke sekolah. Salah: ia sakit, jadi sore harinya pergi ke rumah sakit.', '我 去 学校 了 。', 'Aku sudah pergi ke sekolah.')],
  'Kalimat pertama: “今天早上我生病了” (Jīn tiān zǎo shang wǒ shēng bìng le). Jawaban benar: B.',
  ('今天 我 生病 了 ， 不 想 吃 饭 。', 'Hari ini aku sakit, tidak mau makan.'),
  ['生病 (shēng bìng) = jatuh sakit, kata kerja + objek yang menyatu. 了 di akhir menandai keadaan baru: 生病了.', '怎么了？ = ada apa? / kenapa? Jawabannya berupa keadaan: 生病了, 很忙.'])
q('谁 给 医生 打电话 ？', ['是 爸爸', '是 小红', '是 妈妈', '是 老师'], 2, 'tersurat: yang menelepon dokter',
  [('爸爸 (bà ba) = ayah. Tidak muncul dalam cerita.', '爸爸 在 公司 工作 。', 'Ayah bekerja di kantor.'),
   ('小红 (Xiǎo hóng) adalah yang sakit, bukan yang menelepon dokter.', '小红 生病 了 。', 'Xiao Hong sakit.'),
   ('Benar. “妈妈给医生打电话” (ibu menelepon dokter).', '妈妈 给 医生 打电话 。', 'Ibu menelepon dokter.'),
   ('老师 (lǎo shī) = guru. Tidak muncul dalam cerita ini.', '老师 给 我 打电话 。', 'Guru menelepon aku.')],
  'Kalimat ketiga: “妈妈给医生打电话” (Mā ma gěi yī shēng dǎ diàn huà). Jawaban benar: C.',
  ('我 给 朋友 打电话 。', 'Aku menelepon temanku.'),
  ['给 + orang + 打电话 = menelepon seseorang; orang yang ditelepon ditaruh setelah 给.', 'Subjek di depan: 妈妈 (yang menelepon) + 给医生 + 打电话.'])
q('小红 要 在 家 休息 几 天 ？', ['三 天', '一|yì 天', '四 天', '两 天'], 3, 'tersurat: lama istirahat',
  [('三天 (sān tiān) = tiga hari. Tidak disebut; dokter berkata dua hari.', '我 有 三 个 朋友 。', 'Aku punya tiga orang teman.'),
   ('一天 (yì tiān) = satu hari. Salah: satu hari itu hanya sore ia ke rumah sakit; istirahatnya dua hari.', '我 休息 一|yì 天 。', 'Aku istirahat satu hari.'),
   ('四天 (sì tiān) = empat hari. Tidak disebut dalam cerita.', '我 家 有 四 个 人 。', 'Di rumahku ada empat orang.'),
   ('Benar. “在家休息两天” (istirahat di rumah dua hari). “Dua hari” memakai 两天, bukan 二天.', '你 在 家 休息 两 天 吧 。', 'Istirahatlah di rumah dua hari, ya.')],
  'Kalimat kelima: 医生说“没事，在家休息两天” (Yī shēng shuō “méi shì, zài jiā xiū xi liǎng tiān”). Jawaban benar: D.',
  ('我 想 休息 两 天 。', 'Aku ingin istirahat dua hari.'),
  ['“Dua hari” = 两天 (liǎng tiān), bukan 二天. 休息 (xiū xi) = istirahat.', '在家 + kata kerja: tempat sebelum kata kerja, jadi 在家休息.'])
q('医生 觉得 小红 的 病 怎么样 ？', ['问题 不|bú 大', '问题 很 大', '要 在 医院 住 三 天', '要 去 学校 上课'], 0, 'tersirat: penyakit tidak parah',
  [('Benar (tersirat). Dokter berkata “没事” lalu hanya menyuruh istirahat di rumah. Tidak ada kalimat “penyakitmu tidak parah”; kamu menyimpulkannya.', '这 个 问题 不|bú 大 。', 'Masalah ini tidak besar.'),
   ('问题很大 (wèn tí hěn dà) = masalahnya besar. Salah: kalau parah, dokter tidak akan berkata “没事” dan menyuruhnya pulang.', '我们 有 一|yí 个 大 问题 。', 'Kami punya satu masalah besar.'),
   ('要在医院住三天 (yào zài yī yuàn zhù sān tiān) = harus menginap tiga hari di rumah sakit. Salah: dokter menyuruh istirahat di rumah.', '我 住 在 中国 。', 'Aku tinggal di Tiongkok.'),
   ('要去学校上课 (yào qù xué xiào shàng kè) = harus ke sekolah. Salah: dokter menyuruhnya istirahat dua hari di rumah.', '明天 我 要 去 学校 上课 。', 'Besok aku harus pergi ke sekolah untuk belajar.')],
  'Dokter berkata “没事，在家休息两天” (méi shì, zài jiā xiū xi liǎng tiān): tidak ada masalah besar. Jawaban benar: A.',
  ('没事 ， 这 个 问题 不|bú 大 。', 'Tidak apa-apa, masalah ini tidak besar.'),
  ['没事 (méi shì) = tidak apa-apa; di sini mengisyaratkan penyakitnya tidak berat.', 'Soal tersirat: lihat perintah dokter; hanya disuruh istirahat di rumah berarti tidak parah.'])
q('今天 小红 去 学校 了 吗 ？', ['去 了', '下午 去 了', '没 去 ， 她 生病 了', '晚上 去 学校 了'], 2, 'tersirat: tidak ke sekolah',
  [('去了 (qù le) = sudah pergi. Salah: ia sakit dan dokter menyuruhnya istirahat; sekolah tidak disebut sama sekali.', '我 今天 去 学校 了 。', 'Aku hari ini sudah pergi ke sekolah.'),
   ('下午去了 (xià wǔ qù le) = sore itu pergi. Salah: sore itu ia pergi ke rumah sakit, bukan sekolah.', '下午 我 去 医院 了 。', 'Sore ini aku pergi ke rumah sakit.'),
   ('Benar (tersirat). Pagi sakit, sore ke rumah sakit, lalu disuruh istirahat di rumah. Tidak ada kalimat “aku tidak ke sekolah”; kamu menyimpulkannya.', '我 生病 了 ， 今天 没 去 学校 。', 'Aku sakit, hari ini tidak pergi ke sekolah.'),
   ('晚上去学校了 (wǎn shang qù xué xiào le) = malam itu pergi ke sekolah. Salah: malam itu ia tidur di kamar.', '晚上 我 在 家 睡觉 。', 'Malam hari aku tidur di rumah.')],
  'Pagi ia sakit, sore ke rumah sakit, malam tidur di kamar: tidak ada waktu ke sekolah. Jawaban benar: C.',
  ('他 生病 了 ， 没 来 上课 。', 'Dia sakit, tidak datang ke kelas.'),
  ['没 + kata kerja = tidak/belum melakukan: 没去, 没来.', 'Soal tersirat: susun urutan waktu pagi - sore - malam, lalu cari ruang untuk kegiatan yang ditanyakan.'])

# ===== Cerita 2: Xiao Li tidak masuk kelas
q('今天 谁 没 来 上课 ？', ['是 小王', '是 小李', '是 老师', '是 小红'], 1, 'tersurat: yang tidak datang',
  [('小王 (Xiǎo wáng) adalah pencerita; ia datang ke kelas dan menelepon temannya.', '小王 来 上课 了 。', 'Xiao Wang sudah datang ke kelas.'),
   ('Benar. “今天小李没来上课” (hari ini Xiao Li tidak datang ke kelas).', '今天 小李 没 来 上课 。', 'Hari ini Xiao Li tidak datang ke kelas.'),
   ('老师 (lǎo shī) = guru. Guru ada di kelas dan bertanya di mana Xiao Li.', '老师 在 学校 。', 'Guru ada di sekolah.'),
   ('小红 (Xiǎo hóng) tidak muncul dalam cerita ini.', '小红 在 家 。', 'Xiao Hong ada di rumah.')],
  'Kalimat pertama: “今天小李没来上课” (Jīn tiān Xiǎo lǐ méi lái shàng kè). Jawaban benar: B.',
  ('今天 我 没 来 学校 。', 'Hari ini aku tidak datang ke sekolah.'),
  ['没 + kata kerja = tidak/belum melakukan: 没来 = tidak datang.', '上课 (shàng kè) = masuk kelas / belajar di kelas; kata kerja + objek yang menyatu.'])
q('小李 昨天 晚上 去 哪儿 了 ？', ['学校', '商店', '医院', '朋友 家'], 2, 'tersurat: tujuan Xiao Li semalam',
  [('学校 (xué xiào) = sekolah. Salah: ia tidak datang ke sekolah hari ini, apalagi malam hari.', '我 去 学校 上课 。', 'Aku pergi ke sekolah untuk belajar.'),
   ('商店 (shāng diàn) = toko. Tidak disebut dalam cerita.', '我 去 商店 买 水 。', 'Aku pergi ke toko membeli air.'),
   ('Benar. “他生病了，昨天晚上去医院了” (dia sakit, kemarin malam pergi ke rumah sakit).', '他 昨天 晚上 去 医院 了 。', 'Dia kemarin malam pergi ke rumah sakit.'),
   ('朋友家 (péng you jiā) = rumah teman. Tidak disebut dalam cerita.', '我 去 朋友 家 玩 。', 'Aku pergi bermain ke rumah teman.')],
  'Kalimat ketiga: “他生病了，昨天晚上去医院了” (Tā shēng bìng le, zuó tiān wǎn shang qù yī yuàn le). Jawaban benar: C.',
  ('昨天 晚上 我 在 医院 。', 'Kemarin malam aku di rumah sakit.'),
  ['昨天 (zuó tiān) = kemarin; 昨天晚上 = kemarin malam. Kata waktu ditaruh sebelum kata kerja.', '去 + tempat + 了 = sudah pergi ke tempat itu.'])
q('小王 什么 时候 给 小李 打电话 ？', ['上课 的 时候', '晚上', '早上', '下课'], 3, 'tersurat: waktu menelepon',
  [('上课的时候 (shàng kè de shí hou) = saat kelas berlangsung. Salah: guru menyuruhnya menelepon setelah kelas selesai.', '上课 的 时候 ， 我 不 打电话 。', 'Saat kelas, aku tidak menelepon.'),
   ('晚上 (wǎn shang) = malam. Tidak disebut; “malam” hanya waktu Xiao Li ke rumah sakit.', '晚上 我 在 家 。', 'Malam hari aku di rumah.'),
   ('早上 (zǎo shang) = pagi. Tidak disebut dalam cerita.', '早上 我 去 学校 。', 'Pagi hari aku pergi ke sekolah.'),
   ('Benar. “下课，我给小李打电话” (setelah kelas, aku menelepon Xiao Li).', '下课 ， 我 给 朋友 打电话 。', 'Setelah kelas, aku menelepon temanku.')],
  'Kalimat kelima: “下课，我给小李打电话” (Xià kè, wǒ gěi Xiǎo lǐ dǎ diàn huà). Jawaban benar: D.',
  ('下课 ， 我 回 家 。', 'Selesai kelas, aku pulang.'),
  ['下课 (xià kè) = kelas selesai; lawannya 上课 (kelas dimulai).', '什么 时候 (shén me shí hou) = kapan; jawabannya kata waktu.'])
q('小李 今天 在 哪儿 ？', ['在 学校', '在 家', '在 商店', '在 电影院'], 1, 'tersirat: Xiao Li ada di rumah',
  [('学校 (xué xiào) = sekolah. Salah: ia berkata “我今天不能去学校” (hari ini aku tidak bisa pergi ke sekolah).', '他 在 学校 。', 'Dia ada di sekolah.'),
   ('Benar (tersirat). Ia tidak ke sekolah, sakit, dan “我要睡觉” (aku mau tidur). Tidak ada kalimat “aku di rumah”; kamu menyimpulkannya.', '他 在 家 睡觉 。', 'Dia tidur di rumah.'),
   ('商店 (shāng diàn) = toko. Salah: orang sakit yang mau tidur tidak pergi ke toko.', '妈妈 在 商店 。', 'Ibu ada di toko.'),
   ('电影院 (diàn yǐng yuàn) = bioskop. Salah: orang sakit yang mau tidur tidak pergi ke bioskop.', '我们 去 电影院 。', 'Kami pergi ke bioskop.')],
  'Xiao Li berkata tidak bisa ke sekolah dan mau tidur: ia sedang beristirahat di rumah. Jawaban benar: B.',
  ('我 今天 在 家 休息 。', 'Hari ini aku istirahat di rumah.'),
  ['Soal tersirat: tempat tidak disebut, tetapi kegiatan (睡觉, 休息) menunjukkan tempatnya.', '不能 (bù néng) = tidak bisa/tidak boleh; 不能去学校 = tidak bisa pergi ke sekolah.'])
q('小李 明天 会 来 学校 吗 ？', ['会 来', '不|bú 会 来', '要 去 医院', '要 睡觉 三 天'], 0, 'tersirat: Xiao Li akan datang besok',
  [('Benar (tersirat). Ia berkata “谢谢你，明天见！” (terima kasih, sampai jumpa besok!), artinya mereka bertemu besok di sekolah. Tidak ada kalimat “aku akan datang”; kamu menyimpulkannya.', '明天 我 会 来 。', 'Besok aku akan datang.'),
   ('不会来 (bú huì lái) = tidak akan datang. Salah: ia mengucapkan “明天见” (sampai jumpa besok).', '他 不|bú 会 来 。', 'Dia tidak akan datang.'),
   ('要去医院 (yào qù yī yuàn) = harus ke rumah sakit. Salah: ia sudah ke rumah sakit kemarin malam.', '明天 我 要 去 医院 。', 'Besok aku harus pergi ke rumah sakit.'),
   ('要睡觉三天 (yào shuì jiào sān tiān) = tidur tiga hari. Tidak disebut; ia hanya berkata mau tidur hari ini.', '我 想 睡觉 。', 'Aku mau tidur.')],
  '“明天见” (míng tiān jiàn) = sampai jumpa besok: Xiao Li menandakan akan bertemu Xiao Wang lagi di sekolah. Jawaban benar: A.',
  ('明天 见 ， 我 会 来 学校 。', 'Sampai jumpa besok, aku akan datang ke sekolah.'),
  ['明天见 (míng tiān jiàn) = sampai jumpa besok; secara halus berarti akan bertemu lagi besok.', '会 + kata kerja = akan melakukan: 会来; bentuk negatif: 不会来.'])

# ===== Cerita 3: David terlalu sibuk
q('大卫 在 哪儿 工作 ？', ['学校', '医院', '公司', '商店'], 2, 'tersurat: tempat kerja David',
  [('学校 (xué xiào) = sekolah. Tidak disebut; David bekerja di kantor.', '我 在 学校 学习 。', 'Aku belajar di sekolah.'),
   ('医院 (yī yuàn) = rumah sakit. Salah: ia hanya berobat ke sana; tempat kerjanya bukan rumah sakit.', '妈妈 在 医院 工作 。', 'Ibu bekerja di rumah sakit.'),
   ('Benar. “我在公司工作” (aku bekerja di kantor).', '爸爸 在 公司 工作 。', 'Ayah bekerja di kantor.'),
   ('商店 (shāng diàn) = toko. Tidak disebut dalam cerita.', '我 在 商店 买 东西 。', 'Aku membeli barang di toko.')],
  'Kalimat pertama: “我叫大卫，我在公司工作” (Wǒ jiào Dà wèi, wǒ zài gōng sī gōng zuò). Jawaban benar: C.',
  ('我 在 公司 上班 。', 'Aku bekerja di kantor.'),
  ['在 + tempat + kata kerja: 在公司工作 = bekerja di kantor.', '公司 (gōng sī) = perusahaan/kantor; 工作 (gōng zuò) = bekerja/pekerjaan.'])
q('这 个 星期 ， 大卫 晚上 几 点 睡觉 ？', ['十 点', '十 二 点', '十 一|yī 点', '两 点'], 1, 'tersurat: jam tidur David',
  [('十点 (shí diǎn) = pukul sepuluh. Tidak disebut; ia tidur lebih malam.', '我 十 点 睡觉 。', 'Aku tidur pukul sepuluh.'),
   ('Benar. “晚上十二点睡觉” (tidur pukul dua belas malam).', '我 晚上 十 二 点 睡觉 。', 'Aku tidur pukul dua belas malam.'),
   ('十一点 (shí yī diǎn) = pukul sebelas. Tidak disebut; yang disebut pukul dua belas.', '现在 十 一|yī 点 。', 'Sekarang pukul sebelas.'),
   ('两点 (liǎng diǎn) = pukul dua. Tidak disebut dalam cerita.', '下午 两 点 ， 我 回 家 。', 'Pukul dua sore aku pulang.')],
  'Kalimat kedua: “这个星期我很忙，晚上十二点睡觉” (Zhè ge xīng qī wǒ hěn máng, wǎn shang shí èr diǎn shuì jiào). Jawaban benar: B.',
  ('我 昨天 晚上 十 二 点 睡觉 。', 'Kemarin malam aku tidur pukul dua belas.'),
  ['Jam: angka + 点 (diǎn): 十二点 = pukul 12, 十一点 = pukul 11 (一 dalam angka dibaca yī).', 'Waktu mendahului kata kerja: 晚上十二点 + 睡觉.'])
q('谁 说 大卫 要 去 医院 ？', ['是 医生', '是 老师', '是 妈妈', '是 小李'], 3, 'tersurat: yang menyuruh ke rumah sakit',
  [('医生 (yī shēng) = dokter. Salah: dokter baru muncul setelah David sampai di rumah sakit.', '医生 说 ： “ 没事 。 ”', 'Dokter berkata: “Tidak apa-apa.”'),
   ('老师 (lǎo shī) = guru. Tidak muncul dalam cerita ini.', '老师 在 学校 。', 'Guru ada di sekolah.'),
   ('妈妈 (mā ma) = ibu. Tidak muncul dalam cerita ini.', '妈妈 在 家 做饭 。', 'Ibu memasak di rumah.'),
   ('Benar. “朋友小李说：你去医院看病吧” (temanku Xiao Li berkata: pergilah berobat ke rumah sakit).', '朋友 说 ： “ 你 去 医院 吧 。 ”', 'Temanku berkata: “Pergilah ke rumah sakit.”')],
  'Kalimat keempat: “朋友小李说：你去医院看病吧” (Péng you Xiǎo lǐ shuō: nǐ qù yī yuàn kàn bìng ba). Jawaban benar: D.',
  ('小李 说 ： “ 你 休息 吧 。 ”', 'Xiao Li berkata: “Istirahatlah.”'),
  ['吧 (ba) di akhir kalimat membuat saran/ajakan lebih halus: 去医院看病吧.', 'Pertanyaan 谁 (shéi) = siapa; cari siapa yang mengucapkan kalimatnya.'])
q('大卫 怎么 生病 了 ？', ['他 吃 太 多 东西', '他 太 忙 ， 睡觉 也 太 晚', '他 在 外边 玩 了 很 多 天', '他 喝 了 很 多 冷 水'], 1, 'tersirat: penyebab David sakit',
  [('吃太多东西 (chī tài duō dōng xi) = makan terlalu banyak. Tidak disebut; masalahnya sibuk dan kurang tidur.', '我 吃 太 多 了 。', 'Aku makan terlalu banyak.'),
   ('Benar (tersirat). Minggu itu ia sangat sibuk, tidur pukul dua belas malam, lalu dokter berkata “你太忙了，要多休息”. Tidak ada kalimat “kamu sakit karena…”; kamu menyimpulkannya.', '他 太 忙 ， 睡觉 也 太 晚 。', 'Dia terlalu sibuk, tidurnya juga terlalu larut.'),
   ('在外边玩了很多天 (zài wài bian wán le hěn duō tiān) = bermain di luar banyak hari. Salah: ia sibuk bekerja, bukan bermain.', '我们 在 外边 玩 了 两 天 。', 'Kami bermain di luar dua hari.'),
   ('喝了很多冷水 (hē le hěn duō lěng shuǐ) = minum banyak air dingin. Tidak disebut dalam cerita.', '我 想 喝 水 。', 'Aku mau minum air.')],
  'Minggu itu David “很忙”, tidur “十二点”, dan dokter berkata “你太忙了，要多休息”: ia kurang istirahat karena sibuk. Jawaban benar: B.',
  ('我 太 忙 ， 没 休息 。', 'Aku terlalu sibuk, tidak istirahat.'),
  ['怎么 + … + 了？ di sini = bagaimana bisa …? (menanyakan penyebab).', 'Soal tersirat: gabungkan beberapa petunjuk (sibuk + tidur larut + nasihat dokter) untuk menarik sebab.'])
q('大卫 做 了 小李 说 的 事 吗 ？', ['做 了 ， 他 去 医院 了', '没 做 ， 他 在 公司', '没 做 ， 他 回 家 了', '做 了 ， 没 去 医院'], 0, 'tersirat: David akhirnya menuruti temannya',
  [('Benar (tersirat). Mula-mula ia menolak (“不要，我太忙了”), tetapi akhirnya “我去了医院”. Tidak ada kalimat “aku menuruti Xiao Li”; kamu menyimpulkannya.', '我 做 了 医生 说 的 事 。', 'Aku melakukan apa yang dikatakan dokter.'),
   ('没做，他在公司 (méi zuò, tā zài gōng sī) = tidak melakukannya, ia di kantor. Salah: pada akhirnya ia pergi ke rumah sakit.', '他 没 做 ， 在 公司 工作 。', 'Dia tidak melakukannya, bekerja di kantor.'),
   ('没做，他回家了 (méi zuò, tā huí jiā le) = tidak melakukannya, ia pulang. Salah: ia pergi ke rumah sakit dan bertemu dokter.', '我 回 家 了 。', 'Aku sudah pulang.'),
   ('做了，没去医院 (zuò le, méi qù yī yuàn) = melakukannya, tetapi tidak ke rumah sakit. Bertentangan: saran Xiao Li adalah ke rumah sakit dan David “去了医院”.', '我 没 去 医院 。', 'Aku tidak pergi ke rumah sakit.')],
  'Setelah menolak, David berkata “我去了医院” (wǒ qù le yī yuàn): ia akhirnya melakukan saran temannya. Jawaban benar: A.',
  ('他 做 了 朋友 说 的 事 ， 去 医院 了 。', 'Dia melakukan apa yang dikatakan temannya, pergi ke rumah sakit.'),
  ['做 … 说 的 事 = melakukan hal yang dikatakan seseorang; 的 menghubungkan “yang dikatakan” dengan “hal”.', 'Soal tersirat: bandingkan sikap awal (menolak) dengan tindakan akhir (pergi).'])

# ===== Dialog 1-5
q('老师 想 小红 做 什么 ？', ['去 学校', '给 他 打电话', '去 医院', '在 家 休息'], 3, 'tersurat: saran guru',
  [('去学校 (qù xué xiào) = pergi ke sekolah. Salah: Xiao Hong sakit dan tidak bisa ke sekolah.', '明天 我 去 学校 。', 'Besok aku pergi ke sekolah.'),
   ('给他打电话 (gěi tā dǎ diàn huà) = menelepon dia. Salah: Xiao Hong sendiri yang menelepon guru.', '我 给 老师 打电话 。', 'Aku menelepon guru.'),
   ('去医院 (qù yī yuàn) = pergi ke rumah sakit. Tidak disebut dalam dialog ini.', '我们 去 医院 吧 。', 'Ayo kita pergi ke rumah sakit.'),
   ('Benar. Guru berkata “你在家休息吧” (istirahatlah di rumah).', '你 在 家 休息 吧 。', 'Istirahatlah di rumah, ya.')],
  'Guru berkata “好，你在家休息吧” (Hǎo, nǐ zài jiā xiū xi ba). Jawaban benar: D.',
  ('你 休息 吧 ， 明天 再 来 。', 'Istirahatlah, besok datang lagi.'),
  ['吧 (ba) menandai saran halus: 休息吧 = istirahatlah ya.', '对不起 (duì bu qǐ) = maaf; dipakai untuk minta maaf atau menyesal karena tidak bisa hadir.'])
q('小李 现在 在 哪儿 ？', ['医院', '家', '学校', '公司'], 0, 'tersirat: tempat Xiao Li sekarang',
  [('Benar (tersirat). Dokter berkata besok ia boleh pulang (“明天我可以回家”), dan Xiao Wang akan datang menemuinya besok: sekarang ia masih di rumah sakit. Tidak ada kalimat “aku di rumah sakit”.', '他 在 医院 。', 'Dia ada di rumah sakit.'),
   ('家 (jiā) = rumah. Salah: besok baru boleh pulang (回家), jadi sekarang belum di rumah.', '我 在 家 。', 'Aku di rumah.'),
   ('学校 (xué xiào) = sekolah. Tidak disebut; orang yang dirawat tidak di sekolah.', '他们 在 学校 。', 'Mereka ada di sekolah.'),
   ('公司 (gōng sī) = kantor. Tidak disebut dalam dialog ini.', '爸爸 在 公司 。', 'Ayah ada di kantor.')],
  'Xiao Li berkata “医生说明天我可以回家” (yī shēng shuō míng tiān wǒ kě yǐ huí jiā): besok baru pulang, jadi sekarang di rumah sakit. Jawaban benar: A.',
  ('我 明天 回 家 ， 今天 在 医院 。', 'Besok aku pulang, hari ini di rumah sakit.'),
  ['回家 (huí jiā) = pulang ke rumah; 可以 + kata kerja = boleh melakukan.', 'Soal tersirat: kata “besok pulang” berarti sekarang belum di rumah.'])
q('女儿 怎么了 ？', ['很 高兴', '很 忙', '太 热 了', '生病 了'], 3, 'tersirat: putri kemungkinan sakit',
  [('很高兴 (hěn gāo xìng) = sangat senang. Salah: ia kedinginan dan mau tidur, bukan senang.', '我 今天 很 高兴 。', 'Hari ini aku sangat senang.'),
   ('很忙 (hěn máng) = sangat sibuk. Tidak disebut dalam dialog.', '我 今天 很 忙 。', 'Hari ini aku sangat sibuk.'),
   ('太热了 (tài rè le) = terlalu panas. Salah: cuaca memang panas, tetapi putrinya justru berkata “很冷” (sangat dingin).', '今天 太 热 了 。', 'Hari ini panas sekali.'),
   ('Benar (tersirat). Cuaca panas tetapi ia merasa dingin, memakai tiga baju, dan mau tidur; ayah berkata “我们去医院吧”. Tidak ada kata “sakit”; kamu menyimpulkannya.', '她 生病 了 ， 觉得 很 冷 。', 'Dia sakit, merasa sangat dingin.')],
  'Cuaca panas, tetapi ia merasa dingin dan mau tidur, lalu ayah mengajak ke rumah sakit: ia sakit. Jawaban benar: D.',
  ('我 觉得 冷 ， 想 睡觉 。', 'Aku merasa dingin, mau tidur.'),
  ['觉得 (jué de) = merasa; 觉得 + kata sifat: 觉得冷, 觉得热.', 'Soal tersirat: gejala yang tidak cocok dengan cuaca (dingin saat panas) berarti ada yang salah.'])
q('小明 在 做 什么 ？', ['睡觉', '看 电视', '做饭', '写 汉字'], 1, 'tersurat: kegiatan Xiao Ming',
  [('睡觉 (shuì jiào) = tidur. Salah: ia belum tidur, ibu justru menyuruhnya tidur.', '我 想 睡觉 。', 'Aku mau tidur.'),
   ('Benar. “我在看电视” (aku sedang menonton TV).', '我 在 看 电视 。', 'Aku sedang menonton TV.'),
   ('做饭 (zuò fàn) = memasak. Tidak disebut; itu bukan kegiatan Xiao Ming.', '妈妈 在 做饭 。', 'Ibu sedang memasak.'),
   ('写汉字 (xiě hàn zì) = menulis huruf Mandarin. Tidak disebut dalam dialog.', '我 在 写 汉字 。', 'Aku sedang menulis huruf Mandarin.')],
  'Xiao Ming berkata “我在看电视，不想睡觉” (Wǒ zài kàn diàn shì, bù xiǎng shuì jiào). Jawaban benar: B.',
  ('他 在 房间 看 电视 。', 'Dia menonton TV di kamar.'),
  ['在 + kata kerja = sedang melakukan: 在看电视 = sedang menonton TV.', '不想 + kata kerja = tidak mau …: 不想睡觉; 不睡觉吗？ = kamu tidak tidur?'])
q('小红 明天 几 点 去 医院 ？', ['九 点', '十 点', '两 点', '五 点'], 0, 'tersurat: jam janji',
  [('Benar. Petugas berkata “您九点来” (Anda datang pukul sembilan) dan Xiao Hong menjawab “好”.', '我 九 点 去 学校 。', 'Aku pergi ke sekolah pukul sembilan.'),
   ('十点 (shí diǎn) = pukul sepuluh. Tidak disebut dalam dialog.', '我 十 点 睡觉 。', 'Aku tidur pukul sepuluh.'),
   ('两点 (liǎng diǎn) = pukul dua. Tidak disebut; yang ditanyakan “besok pagi” (上午).', '下午 两 点 ， 我 在 家 。', 'Pukul dua sore aku di rumah.'),
   ('五点 (wǔ diǎn) = pukul lima. Tidak disebut dalam dialog.', '五 点 ， 我 回 家 。', 'Pukul lima aku pulang.')],
  'Petugas berkata “明天上午有，您九点来，可以吗？” dan Xiao Hong setuju: pukul sembilan. Jawaban benar: A.',
  ('明天 上午 九 点 ， 我 去 医院 。', 'Besok pagi pukul sembilan aku pergi ke rumah sakit.'),
  ['您 (nín) = Anda, bentuk sopan untuk 你; dipakai kepada orang yang dihormati atau petugas.', '喂 (wèi) = halo, dipakai di awal telepon; 明天见 = sampai jumpa besok.'])

assert len(Q) == 20, len(Q)
GROUPS = [('s1', Q[0:5]), ('s2', Q[5:10]), ('s3', Q[10:15])] + [('d%d' % (i + 1), [Q[15 + i]]) for i in range(5)]
