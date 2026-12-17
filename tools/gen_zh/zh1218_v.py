"""Data Vocab-30 (Mandarin HSK 1, Jumat 18 Des 2026): Di Kelas: Belajar Bersama."""
import zhlib
from zh1218_v_s import *

# (hz, pinyin untuk glyph, arti, kelas, kalimat, terjemahan, catatan bunyi)
V = [
 ('教室', 'jiào shì', 'ruang kelas', 'kata benda; tambahan HSK 2', S('我们 在 教室 学习 汉语 。'), '{我们:Kami} {在:di} {教室:ruang kelas} {学习:belajar} {汉语:bahasa Mandarin}.', '(tambahan HSK 2) jiào nada 4 + shì nada 4: dua nada turun tegas. j- lidah rata, bibir tersenyum, tanpa hembusan; sh- lidah menggulung. 教 = mengajar, 室 = ruangan, jadi 教室 = ruang tempat belajar.'),
 ('上课', 'shàng kè', 'masuk kelas; belajar di kelas', 'kata kerja', S('我们 上午 八 点 上课 。'), '{我们:Kami} {上午:pagi} {八:delapan} {点:pukul} {上课:mulai belajar di kelas}.', 'shàng nada 4 + kè nada 4. sh- lidah menggulung; k- dengan hembusan napas (letakkan kertas di depan mulut: kertas bergerak). 上课 termasuk kata kerja terpisah (seperti 睡觉): 上课 = mulai atau mengikuti pelajaran; lawannya 下课.'),
 ('下课', 'xià kè', 'kelas selesai; pulang kelas', 'kata kerja', S('我们 十 二 点 下课 。'), '{我们:Kami} {十:sepuluh} {二:dua} {点:pukul} {下课:kelas selesai}.', 'xià nada 4 + kè nada 4. x- lidah rata di belakang gigi bawah, bibir tersenyum (beda dari sh- pada 上 shàng). 下课 = pelajaran berakhir; bandingkan 上课 (pelajaran mulai).'),
 ('问题', 'wèn tí', 'pertanyaan; masalah', 'kata benda', S('老师 ， 我 有 一 个 问题 。'), '{老师:Guru}, {我:aku} {有:punya} satu {问题:pertanyaan}.', 'wèn nada 4 + tí nada 2 (turun lalu naik). t- dengan hembusan napas. 问 = bertanya (kata kerja), 问题 = pertanyaan atau masalah (kata benda). 有问题 = punya pertanyaan; 没问题 = tidak masalah.'),
 ('大家', 'dà jiā', 'semuanya; semua orang', 'kata ganti', S('大家 好 ， 我们 上课 吧 。'), '{大家:Semuanya}, {好:halo}, {我们:kita} mulai belajar, yuk.', 'dà nada 4 + jiā nada 1. j- lidah rata, bibir tersenyum, tanpa hembusan; -ia = “ya”. 大家 = semua orang dalam kelompok itu, dipakai untuk menyapa: 大家好 = halo semuanya. Beda dari 都 (semua, dipakai sebelum kata kerja).'),
 ('你们', 'nǐ men', 'kalian', 'kata ganti', S('你们 都 是 学生 吗 ？'), '{你们:Kalian} {都:semuanya} {是:adalah} {学生:pelajar} kah?', 'nǐ nada 3 (rendah) + men netral (ringan dan pendek). 们 menjadikan kata ganti orang jamak: 我们, 你们, 他们, 她们. 你们 = kalian (banyak orang); 你 = kamu (satu orang).'),
 ('她们', 'tā men', 'mereka (semua perempuan)', 'kata ganti', S('她们 是 我们 的 同学 。'), '{她们:Mereka} {是:adalah} {同学:teman sekelas} {我们:kami}.', 'tā nada 1 (tinggi datar) + men netral. 她 (perempuan) dan 他 (laki-laki) berbunyi sama persis (tā); hanzinya yang membedakan. 她们 = kelompok perempuan saja; bila campuran, pakai 他们.'),
 ('哪个', 'nǎ ge', 'yang mana', 'kata tanya', S('哪个 是 你 的 书 ？'), '{哪个:Yang mana} {是:adalah} {你:kamu} punya {书:buku}?', 'nǎ nada 3 (rendah) + ge netral. 哪 (nǎ, nada 3, bertanya) berbeda dari 那 (nà, nada 4, “itu”). 哪个 = yang mana; jawabannya memakai 这个 (yang ini) atau 那个 (yang itu).'),
 ('有些', 'yǒu xiē', 'beberapa; sebagian', 'kata bilangan', S('有些 同学 不 在 教室 。'), '{有些:Beberapa} {同学:teman sekelas} {不:tidak} {在:ada} di {教室:kelas}.', 'yǒu nada 3 + xiē nada 1. x- lidah rata, bibir tersenyum; -ie = “ye”. 有些 + kata benda = beberapa …, dipakai di awal kalimat sebagai subjek: 有些学生 = sebagian pelajar. Mirip 一些 (sedikit/beberapa), tetapi 有些 membedakan sebagian dari yang lain.'),
 ('小朋友', 'xiǎo péng you', 'anak kecil; adik-adik', 'kata benda', S('小朋友 ， 你 几 岁 ？'), '{小朋友:Adik kecil}, {你:kamu} {几:berapa} {岁:tahun}?', 'xiǎo nada 3 + péng nada 2 + you netral. Suku pertama nada 3 sebelum nada 2 cukup turun rendah saja. 小朋友 dipakai untuk menyapa atau menyebut anak kecil; 朋友 = teman, 小 = kecil.'),
 ('读', 'dú', 'membaca (dengan suara); belajar', 'kata kerja', S('请 大家 读 一下 。'), '{请:Tolong} {大家:semuanya} {读:baca} {一下:sebentar}.', 'dú nada 2 (naik). d- tanpa hembusan; -u seperti “u” pada “ibu”. 读 = membaca bersuara atau mengeja; 看 = membaca/melihat dalam hati. 读书 = membaca buku; juga “bersekolah”.'),
 ('写', 'xiě', 'menulis', 'kata kerja', S('我 会 写 这个 汉字 。'), '{我:Aku} {会:bisa} {写:menulis} {汉字:hanzi} {这个:ini}.', 'xiě nada 3 (rendah). x- lidah rata, bibir tersenyum; -ie = “ye”. Jangan tertukar dengan 学 xué (belajar): 写 -ie nada 3, 学 -üe nada 2. 写 + hanzi/kalimat = menulis; 写字 = menulis huruf.'),
 ('汉字', 'hàn zì', 'huruf Mandarin (hanzi)', 'kata benda', S('这个 汉字 怎么 读 ？'), '{这个:Hanzi} {汉字:ini} {怎么:bagaimana} {读:dibaca}?'.replace('{这个:Hanzi} {汉字:ini}', '{这个:Ini} {汉字:hanzi}'), 'hàn nada 4 + zì nada 4. h- dari tenggorokan dengan hembusan, bukan “f”; -an diakhiri -n; z- lidah rata tanpa hembusan. 汉字 = huruf Mandarin; 汉语 = bahasa Mandarin.'),
 ('懂', 'dǒng', 'mengerti; paham', 'kata kerja; tambahan HSK 2', S('老师 ， 我 不 懂 。'), '{老师:Guru}, {我:aku} {不:tidak} {懂:mengerti}.', '(tambahan HSK 2) dǒng nada 3. d- tanpa hembusan; -ong berakhir -ng (pangkal lidah ke belakang). 不懂 = tidak mengerti; 我懂了 = aku sudah mengerti. 懂 = paham isi; 认识 = kenal orang atau huruf; 知道 = tahu fakta.'),
 ('学', 'xué', 'belajar', 'kata kerja', S('我 想 学 汉语 。'), '{我:Aku} {想:ingin} {学:belajar} {汉语:bahasa Mandarin}.', 'xué nada 2 (naik). x- lidah rata, bibir tersenyum; -üe = “yue” dengan bibir bulat di awal. 学 + bahasa/keterampilan = mempelajari: 学汉语. 学习 = belajar secara umum; 学生 = pelajar.'),
 # pendukung (sudah diajarkan)
 ('老师', 'lǎo shī', 'guru', 'kata benda', S('老师 在 教室 里 。'), '{老师:Guru} {在:ada} di {教室:kelas}.', '(pendukung) lǎo nada 3 + shī nada 1. 老师 = guru; menyapa guru: 老师好.'),
 ('学生', 'xué sheng', 'pelajar; murid', 'kata benda', S('我们 都 是 学生 。'), '{我们:Kami} {都:semuanya} {是:adalah} {学生:pelajar}.', '(pendukung) xué nada 2 + sheng netral. 学生 = pelajar; 小学生 = murid SD.'),
 ('同学', 'tóng xué', 'teman sekelas', 'kata benda', S('他 是 我 的 同学 。'), '{他:Dia} {是:adalah} {同学:teman sekelasku}.', '(pendukung) tóng nada 2 + xué nada 2. 同学 = teman sekelas; 朋友 = teman secara umum.'),
 ('学习', 'xué xí', 'belajar', 'kata kerja', S('我们 一起 学习 汉语 。'), '{我们:Kita} {一起:bersama} {学习:belajar} {汉语:bahasa Mandarin}.', '(pendukung) xué nada 2 + xí nada 2: dua nada naik. 学习 = belajar secara umum; 学 + bahasa = mempelajari bahasa itu.'),
]
# pasangan bunyi mirip: (judul, [(hz, pinyin, arti, kalimat) x2])
PAIRS = [
 ('哪 nǎ vs 那 nà', [('哪个', 'nǎ ge', 'yang mana', S('哪个 是 你 的 书 ？')), ('那个', 'nà ge', 'yang itu', S('那个 是 我 的 书 。'))]),
 ('她们 tā men vs 他们 tā men', [('她们', 'tā men', 'mereka (perempuan)', S('她们 是 我们 的 同学 。')), ('他们', 'tā men', 'mereka (laki-laki atau campuran)', S('他们 是 我 的 朋友 。'))]),
 ('上课 shàng kè vs 下课 xià kè', [('上课', 'shàng kè', 'masuk kelas', S('我们 上午 八 点 上课 。')), ('下课', 'xià kè', 'kelas selesai', S('我们 十 二 点 下课 。'))]),
 ('学 xué vs 写 xiě', [('学', 'xué', 'belajar', S('我 想 学 汉语 。')), ('写', 'xiě', 'menulis', S('我 会 写 这个 汉字 。'))]),
]
PAIR_NOTES = ['哪 (nǎ, nada 3, kata tanya “mana”) dan 那 (nà, nada 4, “itu”) sama-sama n- dan -a; hanya nadanya yang membedakan: nǎ turun lalu naik tipis, nà turun tegas. Hanzinya pun beda: 哪 punya 口 di kiri.',
              '她们 dan 他们 berbunyi sama persis: tā men. Pembeda hanya hanzi (女 = perempuan, 亻 = orang) dan konteks kalimatnya. Saat mendengar, pakai konteks untuk tahu siapa yang dimaksud.',
              '上课 (shàng kè) memakai sh- (lidah menggulung) dan 下课 (xià kè) memakai x- (lidah rata, bibir tersenyum). Nada sama (4 + 4). Selisih konsonan inilah yang membedakan kelas mulai dan kelas selesai.',
              '学 (xué, nada 2, -üe) dan 写 (xiě, nada 3, -ie) sama-sama berawal x-. Bedakan vokal akhir (-üe bibir bulat di awal, -ie bibir tersenyum) dan nadanya: xué naik, xiě rendah.']
FITUR = [
 ('Nada 1 (tinggi datar)', '第一声，声音又高又平。', ['大家', '她们'], 'Tinggi dan datar seperti nada panjang “aaa”: 家 jiā, 她 tā. Pada 大家 suku kedua nada 1 setelah nada 4; pada 她们 nada 1 lalu suku netral yang ringan.'),
 ('Nada 2 (naik)', '第二声，声音从低往上升。', ['读', '学'], 'Naik seperti bertanya “hah?”: 读 dú, 学 xué. Mulai dari tengah lalu naik; jangan menurun di akhir.'),
 ('Nada 3 (rendah)', '第三声，声音很低。', ['写', '懂'], 'Rendah dan sedikit turun lalu naik tipis: 写 xiě, 懂 dǒng. Sebagai kata tunggal, turunkan suara rendah dulu baru naik pelan.'),
 ('Nada 4 (turun)', '第四声，声音从高往下降。', ['上课', '教室'], 'Turun tegas dan cepat: 上 shàng, 课 kè, 教 jiào, 室 shì. Dua nada 4 berurutan: turun, turun lagi, masing-masing pendek.'),
 ('Nada netral', '轻声，又短又轻。', ['你们', '哪个', '小朋友'], 'Suku kata ringan dan pendek, tanpa tanda nada: 你们 nǐ men, 哪个 nǎ ge, 小朋友 xiǎo péng you. Suku netral tidak diberi nada sendiri.'),
 ('Dua nada 3 berurutan', '两个第三声在一起，第一个读第二声。', ['我懂', '写好'], '我懂 ditulis wǒ dǒng, diucapkan wó dǒng; 写好 ditulis xiě hǎo, diucapkan xié hǎo. Suku pertama naik, suku kedua tetap rendah.'),
 ('sh- dan x-', '上课，下课，舌头的位置不一样。', ['上课', '下课'], 'sh-: lidah menggulung ke atas (上 shàng). x-: lidah rata di belakang gigi bawah, bibir tersenyum (下 xià). Hanya konsonannya yang beda: 上课 kelas mulai, 下课 kelas selesai.'),
 ('x- + -ie dan -üe', '学，写，一个第二声，一个第三声。', ['学', '写'], 'Keduanya berawal x- (bibir tersenyum). 学 xué: -üe (bibir bulat di awal, “yue”), nada 2 naik. 写 xiě: -ie (“ye”), nada 3 rendah.'),
 ('k- (dengan hembusan) dan g- (tanpa)', '上课，哪个，送气不送气。', ['上课', '哪个'], 'k- (课 kè): hembus napas kuat, kertas di depan mulut bergerak. g- (个 ge): hampir tanpa hembusan. Jangan ganti kè dengan gè.'),
 ('Akhiran -n dan -ng', '问题，汉字，懂，最后的声音不一样。', ['问题', '汉字', '懂'], '-n: ujung lidah menyentuh gusi atas (问 wèn, 汉 hàn). -ng: pangkal lidah ke belakang, mulut tetap terbuka (懂 dǒng). Dengarkan akhir tiap suku kata.'),
]
FITUR_EX = {
 '大家': S('大家 好 ， 我们 上课 吧 。'), '她们': S('她们 是 我们 的 同学 。'),
 '读': S('请 大家 读 一下 。'), '学': S('我 想 学 汉语 。'),
 '写': S('我 会 写 这个 汉字 。'), '懂': S('老师 ， 我 不 懂 。'),
 '上课': S('我们 上午 八 点 上课 。'), '教室': S('我们 在 教室 学习 汉语 。'),
 '你们': S('你们 都 是 学生 吗 ？'), '哪个': S('哪个 是 你 的 书 ？'), '小朋友': S('小朋友 ， 你 几 岁 ？'),
 '我懂': S('老师 ， 我 懂 了 。'), '写好': S('我 写 好 了 。'),
 '下课': S('我们 十 二 点 下课 。'), '问题': S('老师 ， 我 有 一 个 问题 。'), '汉字': S('这个 汉字 怎么 读 ？'),
}
FITUR_SAY = {}
SAYW = {}
FITUR_PY = {'我懂': 'wǒ dǒng → wó dǒng', '写好': 'xiě hǎo → xié hǎo'}
