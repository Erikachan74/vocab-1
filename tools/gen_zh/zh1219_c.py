"""Review-11: bagian 4 Pelafalan dan 5 Grammar."""
from zh1219_lib import *
import copy

VPAGE = {22: 'senin_14', 24: 'selasa_15', 26: 'rabu_16', 28: 'kamis_17', 30: 'jumat_18'}
DAYN = {22: 'Senin', 24: 'Selasa', 26: 'Rabu', 28: 'Kamis', 30: 'Jumat'}
_VD = {}


def _data(vn):
    s = open(ROOT + '/vocab-%d/2026-12/vocab-%d_%s_12_2026.html' % (vn, vn, VPAGE[vn]), encoding='utf-8').read()
    return json.loads(re.search(r'<script type="application/json" id="data">(.*?)</script>', s, re.S).group(1))


def laf(vn):
    if vn not in _VD:
        _VD[vn] = [t for t in _data(vn)['tabs'] if t['id'] == 'lafal'][0]['blocks']
    return _VD[vn]


def take(vn, blk, idx):
    it = copy.deepcopy(laf(vn)[blk]['items'][idx])
    src = 'vocab-%d/2026-12/%s' % (vn, it['a'])
    dst = 'r11-' + os.path.basename(it['a'])
    COPY.append((src, dst)); it['a'] = 'audio/' + dst
    it['n'] = (DAYN[vn] + '. ' + it.get('n', '')) if it.get('n') else DAYN[vn] + '.'
    return it


def pron():
    words = [take(22, 1, 4), take(22, 1, 9), take(22, 1, 14), take(24, 1, 2), take(24, 1, 10), take(26, 1, 3),
             take(26, 1, 12), take(28, 1, 2), take(28, 1, 8), take(30, 1, 5), take(30, 1, 12), take(30, 1, 15)]
    pairs = [take(22, 2, 0), take(24, 2, 0), take(26, 2, 0), take(28, 2, 1), take(30, 2, 2), take(30, 2, 3)]
    p1 = dict(t='pron', title='Dengar lalu tirukan: 12 kata dari kelas Senin sampai Jumat', instr='Putar, tirukan keras-keras, dan bandingkan dengan pinyin di bawah tiap kata. Audio sama dengan kelas aslinya (kata, jeda, kalimat contoh, jeda, kata lagi).', items=words)
    p2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaan tipis di tiap pasangan, lalu ulangi pelan-pelan.', items=pairs)
    base = laf(30)[0]['html']
    head = base[:base.index('<tbody>') + len('<tbody>')]
    tail = ('</tbody></table></div><p class="instr" lang="id">Baris tabel diambil dari kelas Vocab Senin sampai Jumat (baris berbeda dari kelas aslinya sehingga ada yang baru kamu dengar lagi). '
            'Pasangan yang mudah tertukar: 哪 (nǎ) dan 那 (nà), 学 (xué) dan 写 (xiě), 上课 (shàng kè) dan 下课 (xià kè), 回 (huí) dan 会 (huì), 睡 (shuì) dan 水 (shuǐ). Latihan ada di bawah.</p>')

    def row(vn, k):
        h = laf(vn)[0]['html']
        for r in re.findall(r'<tr>.*?</tr>', h, re.S):
            if 'fitur%d.mp3' % k in r:
                src = 'vocab-%d/2026-12/audio/v%d-zh-fitur%d.mp3' % (vn, vn, k)
                dst = 'r11-v%d-zh-fitur%d.mp3' % (vn, k)
                COPY.append((src, dst))
                return r.replace('audio/v%d-zh-fitur%d.mp3' % (vn, k), 'audio/' + dst)
        raise KeyError((vn, k))
    sel = [(22, 6), (22, 8), (22, 9), (24, 5), (24, 9), (26, 9), (26, 10), (28, 6), (28, 9), (30, 8), (30, 9), (30, 10)]
    tabel = head + ''.join(row(*x) for x in sel) + tail
    tabel = tabel.replace('Contoh hari ini', 'Contoh dari kelas minggu ini')
    assert tabel.count('<audio') == len(sel), tabel.count('<audio')
    chk = dict(t='pron', title='Daftar periksa pelafalan (dicentang sendiri)', instr='', items=[], check=[
        'Aku bisa membedakan 哪里 nǎ lǐ (di mana) dan 那里 nà lǐ (di sana) dari nadanya.',
        'Aku mengucapkan 我懂 wǒ dǒng sebagai wó dǒng (dua nada 3 berurutan).',
        'Aku membedakan 上课 shàng kè (sh-) dan 下课 xià kè (x-).',
        'Aku membedakan 学 xué (nada 2, -üe) dan 写 xiě (nada 3, -ie).',
        'Aku mengucapkan 一起 sebagai yì qǐ dan 一下 sebagai yí xià.',
        'Aku menirukan satu kalimat contoh (mis. 请问，你什么时候有时间？) dengan nada yang sama dengan audio.'])
    q = []
    q.append(mq('Kata mana yang berarti “di sana” dan dibaca nà lǐ (nada 4 + nada 3)?', G(S('那里'), S('哪里'), S('这里'), S('里')), 0,
        ['Benar. 那 nà (nada 4) = itu; 那里 = di sana. ' + E('那里 有 一|yí 个 杯子 。', '{那里:Di sana} {有:ada} {一:satu} {个:buah} {杯子:gelas}.'),
         '哪里 nǎ lǐ memakai 哪 nada 3 dan berarti “di mana”. ' + E('你 住 在 哪里 ？', '{你:Kamu} {住:tinggal} {在:di} {哪里:mana}?'),
         '这里 zhè lǐ = di sini (awal zh-). ' + E('我 住 在 这里 。', '{我:Aku} {住:tinggal} {在:di} {这里:sini}.'),
         '里 lǐ sendirian = dalam/di dalam, bukan “di sana”. ' + E('书 在 房间 里 。', '{书:Buku} {在:ada di} {房间:kamar} {里:dalam}.')],
        '哪 nǎ = tanya (nada 3); 那 nà = itu (nada 4); 这 zhè = ini (nada 4, zh-).'))
    q.append(mq('我懂 wǒ dǒng (dua nada 3 berurutan) diucapkan …', ['wó dǒng (yang pertama naik)', 'wǒ dǒng (keduanya nada 3 penuh)', 'wò dǒng', 'wō dǒng'], 0,
        ['Benar. Dua nada 3 berurutan: yang pertama berubah menjadi nada 2; pinyin tetap ditulis wǒ dǒng. ' + E('老师 ， 我 懂 了 。', '{老师:Guru}, {我:aku} {懂:mengerti} {了:}.'),
         'Dua nada 3 penuh berurutan sulit diucapkan dan tidak dipakai.', 'Nada 4 pada wǒ salah.', 'Nada 1 pada wǒ salah.'],
        'Aturan: 3 + 3 → 2 + 3. Contoh lain: 你好 ní hǎo, 写好 xié hǎo, 小狗 xiáo gǒu.'))
    q.append(mq('Kata mana yang diawali x- (lidah rata, bibir tersenyum)?', G(S('下课'), S('上课'), S('时间'), S('住')), 0,
        ['Benar. 下 xià: x- (bibir tersenyum, lidah di belakang gigi bawah). ' + E('我们 十二 点 下课 。', '{我们:Kami} pukul {十二:dua belas} {下课:kelas selesai}.'),
         '上 shàng: sh- (lidah menggulung ke atas).', '时 shí: sh- (lidah menggulung).', '住 zhù: zh- (lidah menggulung, tanpa hembusan).'],
        'x- (bibir tersenyum) berbeda dari sh-, zh-, ch- (lidah menggulung). 上课 vs 下课 beda di sini.'))
    q.append(mq('学 xué dan 写 xiě sama-sama berawal x-. Perbedaannya …', ['nada (2 vs 3) dan bunyi akhir (-üe vs -ie)', 'hanya nada', 'hanya bunyi awal', 'tidak ada beda'], 0,
        ['Benar. 学 xué nada 2 dengan akhiran -üe (bibir bulat); 写 xiě nada 3 dengan akhiran -ie. ' + E('我 想 学 写 汉字 。', '{我:Aku} {想:ingin} {学:belajar} {写:menulis} {汉字:hanzi}.'),
         'Bukan hanya nada: akhirannya juga berbeda.', 'Bunyi awal sama (x-).', 'Ada beda: nada, akhiran, dan arti (belajar vs menulis).'],
        '学 xué (belajar) dan 写 xiě (menulis): bibir bulat vs bibir tersenyum di akhiran.'))
    q.append(mq('Taruh selembar kertas di depan mulut. Kata mana yang membuat kertas bergerak (dengan hembusan)?', G(S('课'), S('个'), S('到'), S('坐')), 0,
        ['Benar. 课 kè: k- berhembus kuat. ' + E('我们 上午 八 点 上课 。', '{我们:Kami} {上午:pagi} pukul {八:delapan} {上课:masuk kelas}.'),
         '个 gè: g- tanpa hembusan.', '到 dào: d- tanpa hembusan.', '坐 zuò: z- tanpa hembusan.'],
        'Berhembus: p, t, k, q, c, ch. Tanpa hembusan: b, d, g, j, z, zh. Pasangan: 课 kè vs 个 gè.'))
    q.append(mq('一起 (bersama) diucapkan …', ['yì qǐ', 'yí qǐ', 'yī qǐ', 'yǐ qǐ'], 0,
        ['Benar. 一 sebelum nada 3 (qǐ) dibaca yì. ' + E('我们 一起 去 吧 。', '{我们:Kita} {一起:bersama} {去:pergi} {吧:yuk}.'),
         'yí dipakai sebelum nada 4 (一下 yí xià), bukan sebelum nada 3.', 'yī dipakai saat menghitung atau di akhir kata.', 'Nada 3 tidak dipakai untuk 一.'],
        '一 + nada 1/2/3 → yì. 一 + nada 4 → yí. Sendirian atau hitungan: yī.'))
    return dict(tabel=dict(t='html', html=tabel), p1=p1, p2=p2, chk=chk, mcq=dict(t='mcq', title='Pilihan ganda: pelafalan', instr='Pembahasan muncul setelah menjawab.', qs=q))


# =================== 5. GRAMMAR
def grammar():
    q = []
    q.append(mq('“Kemarin aku pergi berobat ke rumah sakit.”', G(S('我 昨天 去 医院 看病 了'), S('我 看病 医院 去 昨天 了'), S('我 去 看病 医院 昨天 了'), S('我 昨天 看病 医院 去 了')), 0,
        ['Benar. Waktu + 去 + tempat + 看病 (kata kerja terpisah yang sudah memuat objek). ' + E('我 昨天 去 医院 看病 了 。', '{我:Aku} {昨天:kemarin} {去:pergi ke} {医院:rumah sakit} {看病:berobat} {了:}.'),
         'Urutannya kacau: kata waktu harus di depan, dan 去 diikuti tempat. ' + E('我 今天 去 学校 。', '{我:Aku} {今天:hari ini} {去:pergi ke} {学校:sekolah}.'),
         '看病 tidak boleh dipisah dari tempat yang dituju. ' + E('我 想 去 医院 看病 。', '{我:Aku} {想:ingin} {去:pergi ke} {医院:rumah sakit} {看病:berobat}.'),
         '看病 sudah memuat objek, jadi tidak diikuti 医院 lagi. ' + E('他 昨天 生病 了 。', '{他:Dia} {昨天:kemarin} {生病:jatuh sakit} {了:}.')],
        'Subjek + waktu + 去 + tempat + 看病. Kata waktu selalu sebelum kata kerja.'))
    q.append(mq('“Minumlah air lebih banyak sedikit.” (saran)', G(S('你 多 喝 一点儿 水 吧'), S('你 有点儿 喝 多 水 吧'), S('你 喝 水 多 有点儿 吧'), S('你 一点儿 多 喝 水 吧')), 0,
        ['Benar. 多 + kata kerja, lalu 一点儿 + benda; 吧 di akhir untuk saran lembut. ' + E('你 多 喝 一点儿 水 吧 。', '{你:Kamu} {多:lebih banyak} {喝:minum} {一点儿:sedikit} {水:air} {吧:ya}.'),
         '有点儿 dipakai di depan kata sifat untuk keluhan, bukan sebelum kata kerja saran. ' + E('我 有点儿 冷 。', '{我:Aku} {有点儿:agak} {冷:dingin}.'),
         '多 harus di depan kata kerja (多喝), bukan sesudah benda. ' + E('请 多 休息 。', '{请:Mohon} {多:lebih banyak} {休息:istirahat}.'),
         '一点儿 tidak ditaruh sebelum 多. ' + E('我 好 一点儿 了 。', '{我:Aku} {好:baik} {一点儿:sedikit} {了:}.')],
        '多 + kata kerja = lebih banyak; 一点儿 sesudah kata kerja/sifat = sedikit; 有点儿 + sifat = agak (keluhan).'))
    q.append(mq('“Di atas meja ada satu buah buku.”', G(S('桌子 上 有 一|yì 本 书'), S('一|yì 本 书 有 桌子 上'), S('桌子 上 在 一|yì 本 书'), S('有 桌子 上 一|yì 本 书')), 0,
        ['Benar. Tempat + 有 + benda (menyatakan isi). ' + E('桌子 上 有 一|yì 本 书 。', '{桌子:Meja} {上:atas} {有:ada} {一:satu} {本:buah} {书:buku}.'),
         'Urutan terbalik; 有 harus sesudah tempat. ' + E('房间 里 有 桌子 。', '{房间:Kamar} {里:dalam} {有:ada} {桌子:meja}.'),
         '在 dipakai untuk benda yang sudah tertentu (书在桌子上), bukan benda baru “一本书”. ' + E('那 本 书 在 桌子 上 。', '{那:Itu} {本:buah} {书:buku} {在:ada di} {桌子:meja} {上:atas}.'),
         '有 tidak ditaruh di awal kalimat.'],
        'Tempat + 有 + benda (baru); benda tertentu + 在 + tempat.'))
    q.append(mq('“Ponselku ada di atas kursi.”', G(S('我 的 手机 在 椅子 上'), S('我 的 手机 有 椅子 上'), S('我 的 手机 在 上 椅子'), S('在 椅子 上 我 的 手机')), 0,
        ['Benar. Benda tertentu + 在 + tempat + kata arah. ' + E('我 的 手机 在 椅子 上 。', '{我:Ponselku} {的:} {手机:} {在:ada di} {椅子:kursi} {上:atas}.'),
         '我的手机 sudah tertentu, jadi memakai 在, bukan 有. ' + E('桌子 上 有 手机 。', '{桌子:Meja} {上:atas} {有:ada} {手机:ponsel}.'),
         'Kata arah sesudah benda (椅子上), bukan sebelum (上椅子). ' + E('书 在 桌子 上 。', '{书:Buku} {在:ada di} {桌子:meja} {上:atas}.'),
         'Kalimat tidak dibuka dengan 在; benda tertentu dulu. ' + E('我 在 家 。', '{我:Aku} {在:di} {家:rumah}.')],
        'Benda + 在 + tempat + 上/里/下边. Kata arah selalu di belakang tempat.'))
    q.append(mq('“Aku naik kereta api pulang ke rumah.”', G(S('我 坐 火车 回 家'), S('我 回 家 坐 火车'), S('我 坐 回 家 火车'), S('我 火车 坐 回 家')), 0,
        ['Benar. Cara dulu (坐火车), baru gerak dan tujuan (回家). ' + E('我 坐 火车 回 家 。', '{我:Aku} {坐:naik} {火车:kereta api} {回:pulang ke} {家:rumah}.'),
         'Urutan kejadian terbalik; cara harus sebelum tujuan. ' + E('我 坐 出租车 去 饭店 。', '{我:Aku} {坐:naik} {出租车:taksi} {去:pergi ke} {饭店:restoran}.'),
         '坐 harus langsung diikuti kendaraan. ' + E('爸爸 坐 飞机 去 中国 。', '{爸爸:Ayah} {坐:naik} {飞机:pesawat} {去:pergi ke} {中国:Tiongkok}.'),
         'Kendaraan ditaruh sesudah 坐, bukan sebelumnya.'],
        '坐 + kendaraan + 去/来/回 + tempat. Urutan kata = urutan kejadian.'))
    q.append(mq('“Kamu pergi ke bioskop dengan cara apa?”', G(S('你 怎么 去 电影院 ？'), S('你 去 电影院 怎么 ？'), S('你 怎么样 去 电影院 ？'), S('怎么 你 去 电影院 ？')), 0,
        ['Benar. 怎么 + kata kerja menanyakan cara. ' + E('你 怎么 去 学校 ？', '{你:Kamu} {怎么:bagaimana} {去:pergi ke} {学校:sekolah}?'),
         '怎么 tidak di akhir kalimat; harus sebelum kata kerja. ' + E('你 怎么 来 ？', '{你:Kamu} {怎么:bagaimana} {来:datang}?'),
         '怎么样 menanyakan keadaan, bukan cara. ' + E('今天 天气 怎么样 ？', '{今天:Hari ini} {天气:cuaca} {怎么样:bagaimana}?'),
         '怎么 tidak ditaruh sebelum subjek.'],
        '怎么 + kata kerja = cara; 怎么样 = keadaan atau pendapat.'))
    q.append(mq('“Kapan kamu punya waktu luang?”', G(S('你 什么 时候 有 时间 ？'), S('你 有 时间 什么 时候 ？'), S('你 什么 时间 候 有 ？'), S('你 有 什么 时候 时间 ？')), 0,
        ['Benar. Kata tanya waktu sebelum kata kerja: 什么时候 + 有时间. ' + E('你 什么 时候 来 ？', '{你:Kamu} {什么:apa} {时候:waktu} {来:datang}?'),
         'Kata tanya waktu tidak ditaruh sesudah kata kerja. ' + E('我 明天 有 时间 。', '{我:Aku} {明天:besok} {有:punya} {时间:waktu luang}.'),
         '什么时候 adalah satu unit; tidak boleh dipecah. ' + E('我们 什么 时候 见 ？', '{我们:Kita} {什么:apa} {时候:waktu} {见:bertemu}?'),
         'Susunan kata kacau; 时间 adalah objek 有 dan ditaruh sesudahnya.'],
        '什么时候 + kata kerja. Jawab dengan waktu di posisi yang sama: 我明天下午有时间.'))
    q.append(mq('“Aku pergi menonton film bersama temanku.”', G(S('我 和 朋友 一起 看 电影'), S('我 一起 和 朋友 看 电影'), S('我 看 电影 和 朋友 一起'), S('我 和 一起 朋友 看 电影')), 0,
        ['Benar. 和 + orang + 一起 + kata kerja. ' + E('我 和 朋友 一起 去 。', '{我:Aku} {和:dengan} {朋友:teman} {一起:bersama} {去:pergi}.'),
         '一起 harus sesudah 和 + orang. ' + E('我们 一起 去 吧 。', '{我们:Kita} {一起:bersama} {去:pergi} {吧:yuk}.'),
         '和朋友一起 harus sebelum kata kerja, bukan di akhir. ' + E('我 和 他 一起 吃饭 。', '{我:Aku} {和:dengan} {他:dia} {一起:bersama} {吃饭:makan}.'),
         '和 harus langsung diikuti orangnya.'],
        '和 + orang + 一起 + kata kerja. 一起 adalah tambahan HSK 2 di kelas minggu ini.'))
    q.append(mq('“Aku bertanya pada guru satu pertanyaan.”', G(S('我 问 老师 一|yí 个 问题'), S('我 问 一|yí 个 问题 老师'), S('我 一|yí 个 问题 问 老师'), S('我 老师 问 一|yí 个 问题')), 0,
        ['Benar. 问 + orang + hal (kalimat dua objek). ' + E('我 问 老师 一|yí 个 问题 。', '{我:Aku} {问:bertanya pada} {老师:guru} {一:satu} {个:buah} {问题:pertanyaan}.'),
         'Orang harus di depan hal yang ditanyakan. ' + E('同学 问 我 一|yí 个 问题 。', '{同学:Temanku} {问:bertanya pada} {我:aku} {一:satu} {个:buah} {问题:pertanyaan}.'),
         'Kata kerja 问 harus tepat sebelum orangnya.',
         'Orang yang ditanya tidak ditaruh sebelum 问.'],
        '问 + orang + hal; 给 + penerima + benda. Penerima selalu di depan.'))
    q.append(mq('“Hari ini tanggal 19 Desember.”', G(S('今天 是 十二 月 十九 号'), S('今天 是 十九 月 十二 号'), S('今天 是 十九 号 十二 月'), S('今天 十二 号 十九 月')), 0,
        ['Benar. Urutan tanggal Mandarin: bulan lalu tanggal (十二月十九号). ' + E('今天 是 十二 月 十七 号 。', '{今天:Hari ini} {是:adalah} {十二:dua belas} {月:bulan} {十七:tujuh belas} {号:tanggal}.'),
         'Angka bulan dan tanggal tertukar: 十九月 tidak ada. ' + E('明天 是 十二 月 二十 号 。', '{明天:Besok} {是:adalah} {十二:dua belas} {月:bulan} {二十:dua puluh} {号:tanggal}.'),
         'Tanggal tidak ditaruh sebelum bulan (urutannya besar ke kecil). ' + E('今天 是 星期六 。', '{今天:Hari ini} {是:adalah} {星期六:Sabtu}.'),
         'Bulan 19 tidak ada, dan 月/号 ditulis sesudah angkanya.'],
        'Mandarin menulis dari satuan besar ke kecil: bulan → tanggal (→ hari). Contoh: 十二月十九号，星期六.'))
    mcq = dict(t='mcq', title='Pilihan ganda: pola grammar minggu ini (soal baru)', instr='Pola dari Senin sampai Jumat: kata kerja terpisah 看病, 多 dan 一点儿, 有 dan 在 untuk letak benda, 坐 + kendaraan + 去/回, 怎么, 什么时候, 和…一起, 问 + orang + hal, serta bulan dan tanggal. Opsi sudah diacak.', qs=q)

    def add(q, ans, show, e, hint, tip): return dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip)
    fills = [
        add('我___朋友一起去电影院。 (dengan)', ['he', '和'], 'hé (和)', 'Pola 和 + orang + 一起. ' + E('我 和 他 一起 去 。', '{我:Aku} {和:dengan} {他:dia} {一起:bersama} {去:pergi}.'), 'dengan; hanzi atau pinyin', '和 hé (nada 2): 和 + orang + 一起 + kata kerja.'),
        add('你___去学校？ (bagaimana cara)', ['zenme', 'zen me', '怎么'], 'zěn me (怎么)', '怎么 + kata kerja = cara. ' + E('你 怎么 去 学校 ？', '{你:Kamu} {怎么:bagaimana} {去:pergi ke} {学校:sekolah}?'), 'bagaimana cara; hanzi atau pinyin', '怎么 zěn me; jawab: 我坐火车去.'),
        add('我们十二点下___。 (kelas selesai)', ['ke', '课'], 'kè (课)', '下课 = kelas selesai. ' + E('我们 十二 点 下课 。', '{我们:Kami} pukul {十二:dua belas} {下课:kelas selesai}.'), 'pelajaran; hanzi atau pinyin', '课 kè (nada 4, k- berhembus): 上课 / 下课.'),
        add('手机在桌子___。 (di atas)', ['shang', '上'], 'shàng (上)', 'Kata arah sesudah tempat. ' + E('手机 在 桌子 上 。', '{手机:Ponsel} {在:ada di} {桌子:meja} {上:atas}.'), 'atas; hanzi atau pinyin', '桌子上 (di atas meja): benda dulu, kata arah di belakang.'),
        add('请等___。 (sebentar)', ['yixia', 'yi xia', '一下'], 'yí xià (一下)', '一下 = sebentar, melunakkan permintaan. ' + E('请 等 一下 。', '{请:Tolong} {等:tunggu} {一下:sebentar}.'), 'sebentar; hanzi atau pinyin', '一下 yí xià: 一 sebelum nada 4 dibaca yí.'),
    ]
    fill = dict(t='fill', title='Isian: grammar', instr='Ketik hanzi atau pinyin tanpa nada, lalu Periksa.', qs=fills)
    return [mcq, fill]
