"""Review-15: bagian 4 Pelafalan dan 5 Grammar (soal baru; materi Vocab 32/34/36/38/40 dan Grammar+Writing 32/34/36/38/40)."""
from zh1226_lib import *
import copy

VPAGE = {32: 'senin_21', 34: 'selasa_22', 36: 'rabu_23', 38: 'kamis_24', 40: 'jumat_25'}
DAYN = {32: 'Senin', 34: 'Selasa', 36: 'Rabu', 38: 'Kamis', 40: 'Jumat'}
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
    dst = 'r15-' + os.path.basename(it['a'])
    COPY.append((src, dst)); it['a'] = 'audio/' + dst
    it['n'] = (DAYN[vn] + '. ' + it.get('n', '')) if it.get('n') else DAYN[vn] + '.'
    return it


def pron():
    words = [take(32, 1, 4), take(32, 1, 8), take(32, 1, 19), take(34, 1, 11), take(34, 1, 14), take(36, 1, 6), take(36, 1, 12),
             take(38, 1, 7), take(38, 1, 14), take(40, 1, 1), take(40, 1, 6), take(40, 1, 12)]
    pairs = [take(32, 2, 0), take(34, 2, 1), take(36, 2, 3), take(38, 2, 2), take(40, 2, 0), take(40, 2, 2)]
    p1 = dict(t='pron', title='Dengar lalu tirukan: 12 kata dari kelas Senin sampai Jumat', instr='Putar, tirukan keras-keras, dan bandingkan dengan pinyin di bawah tiap kata. Audio sama dengan kelas aslinya (kata, jeda, kalimat contoh, jeda, kata lagi).', items=words)
    p2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaan tipis di tiap pasangan, lalu ulangi pelan-pelan.', items=pairs)
    base = laf(40)[0]['html']
    head = base[:base.index('<tbody>') + len('<tbody>')]
    tail = ('</tbody></table></div><p class="instr" lang="id">Baris tabel diambil dari kelas Vocab Senin sampai Jumat (baris yang berbeda dari evaluasi pekan lalu). '
            'Pasangan yang mudah tertukar: 忙 (máng) dan 慢 (màn), 买 (mǎi) dan 卖 (mài), 医生 (yī shēng) dan 先生 (xiān sheng), 再 (zài) dan 在 (zài, sama bunyinya!), 做 (zuò) dan 坐 (zuò, sama bunyinya!). Latihan ada di bawah.</p>')

    def row(vn, k):
        h = laf(vn)[0]['html']
        for r in re.findall(r'<tr>.*?</tr>', h, re.S):
            if 'fitur%d.mp3' % k in r:
                src = 'vocab-%d/2026-12/audio/v%d-zh-fitur%d.mp3' % (vn, vn, k)
                dst = 'r15-v%d-zh-fitur%d.mp3' % (vn, k)
                COPY.append((src, dst))
                return r.replace('audio/v%d-zh-fitur%d.mp3' % (vn, k), 'audio/' + dst)
        raise KeyError((vn, k))
    sel = [(32, 5), (32, 8), (32, 10), (34, 6), (34, 8), (34, 10), (36, 6), (36, 10), (38, 6), (38, 10), (40, 3), (40, 9)]
    tabel = head + ''.join(row(*x) for x in sel) + tail
    tabel = tabel.replace('Contoh hari ini', 'Contoh dari kelas minggu ini')
    assert tabel.count('<audio') == len(sel), tabel.count('<audio')
    chk = dict(t='pron', title='Daftar periksa pelafalan (dicentang sendiri)', instr='', items=[], check=[
        'Aku mengucapkan 一些 sebagai yì xiē dan 一个 sebagai yí ge (一 berubah sebelum nada 1/2/3 dan sebelum nada 4).',
        'Aku mengucapkan 不贵 sebagai bú guì (不 jadi nada 2 sebelum nada 4), tetapi 不远 tetap bù yuǎn.',
        'Aku mengucapkan 洗手间 sebagai xí shǒu jiān (dua nada 3 berurutan: yang pertama naik).',
        'Aku membulatkan bibir untuk ü pada 绿茶 lǜ chá dan 旅游 lǚ yóu, bukan “lu”.',
        'Aku membedakan 买 mǎi (membeli, nada 3) dan 卖 mài (menjual, nada 4), juga 忙 máng dan 慢 màn.',
        'Aku menirukan satu kalimat contoh (mis. 请问，机场离这里远吗？) dengan nada yang sama dengan audio.'])
    q = []
    q.append(mq('不贵 (tidak mahal) diucapkan …', ['bú guì', 'bù guì', 'bǔ guì', 'bū guì'], 0,
        ['Benar. 不 bù berubah menjadi bú (nada 2) sebelum nada 4 (贵 guì). ' + E('这个 水果 不 贵 。'.replace('这个', '这 个'), '{这:Buah ini} {个:} {水果:} {不:tidak} {贵:mahal}.'),
         'bù guì hanya muncul bila 不 dibaca sendirian atau sebelum nada 1, 2, 3. Sebelum nada 4 ia berubah.', 'Nada 3 tidak dipakai untuk 不.', 'Nada 1 tidak dipakai untuk 不.'],
        'Aturan 不: 不 + nada 4 → bú (不贵, 不卖, 不是). Tetapi 不远 bù yuǎn, 不好 bù hǎo tetap bù.'))
    q.append(mq('洗手间 (toilet) diucapkan …', ['xí shǒu jiān', 'xǐ shǒu jiān (semua nada 3 penuh)', 'xì shǒu jiān', 'xī shǒu jiān'], 0,
        ['Benar. Dua nada 3 berurutan (洗 xǐ + 手 shǒu): yang pertama naik menjadi xí; pinyin tetap ditulis xǐ shǒu jiān. ' + E('不好意思 ， 洗手间 在 哪里 ？', '{不好意思:Permisi}, {洗手间:toilet} {在:ada di} {哪里:mana}?'),
         'Dua nada 3 penuh sulit diucapkan dan tidak dipakai.', 'Nada 4 pada xi salah.', 'Nada 1 pada xi salah.'],
        'Aturan 3 + 3 → 2 + 3. Contoh lain: 你好 ní hǎo, 水果 shuí guǒ, 很远 hén yuǎn.'))
    q.append(mq('Kata “membeli” diucapkan mǎi, sedangkan kata “menjual” diucapkan …', ['mài (nada 4)', 'mǎi (nada 3)', 'mái (nada 2)', 'māi (nada 1)'], 0,
        ['Benar. 卖 mài (nada 4, turun tegas) = menjual. ' + E('商店 卖 水果 。', '{商店:Toko} {卖:menjual} {水果:buah}.'),
         'mǎi (nada 3) adalah 买 = membeli. ' + E('我 买 水果 。', '{我:Aku} {买:membeli} {水果:buah}.'),
         'Nada 2 tidak dipakai untuk 买 maupun 卖.', 'Nada 1 tidak dipakai untuk 买 maupun 卖.'],
        'Hanya nada yang membedakan: 买 mǎi (rendah, “beli”) dan 卖 mài (turun, “jual”).'))
    q.append(mq('Kata mana yang bernada 2 dan berakhiran -ng (máng)?', G(S('忙'), S('慢'), S('年'), S('您')), 0,
        ['Benar. 忙 máng: nada 2, akhiran -ng (pangkal lidah ke belakang). ' + E('今天 公司 很 忙 。', '{今天:Hari ini} {公司:perusahaan} {很:sangat} {忙:sibuk}.'),
         '慢 màn: nada 4 dan berakhiran -n (kata baru HSK 2). ' + E('请 说 慢 一点儿 。', '{请:Tolong} {说:bicara} {慢:pelan} {一点儿:sedikit}.'),
         '年 nián: nada 2 tetapi berakhiran -n. ' + E('今年 我 二十 岁 。', '{今年:Tahun ini} {我:aku} {二十:dua puluh} {岁:tahun}.'),
         '您 nín: nada 2 tetapi berakhiran -n. ' + E('请问 ， 您 好 吗 ？', '{请问:Permisi}, {您:Anda} {好:baik} {吗:}?')],
        '-n: ujung lidah menyentuh gusi (慢, 年, 您). -ng: pangkal lidah ke belakang, mulut tetap terbuka (忙).'))
    q.append(mq('Pada kata mana huruf l- diikuti vokal ü (bibir bulat seperti “yu”)?', G(S('绿茶'), S('走路'), S('六'), S('老师')), 0,
        ['Benar. 绿 lǜ memakai ü (bibir bulat, lidah di depan). ' + E('请 给 我 一 杯 绿茶 。', '{请:Tolong} {给:beri} {我:aku} {一:satu} {杯:gelas} {绿茶:teh hijau}.'),
         '路 lù memakai u biasa (kata 走路 zǒu lù), tanpa dua titik. ' + E('我们 走路 去 学校 。', '{我们:Kami} {走路:jalan kaki} {去:pergi ke} {学校:sekolah}.'),
         '六 liù = i + ou, bukan ü. ' + E('我 有 六 本 书 。', '{我:Aku} {有:punya} {六:enam} {本:buah} {书:buku}.'),
         '老 lǎo = a, bukan ü. ' + E('老师 在 学校 里 。', '{老师:Guru} {在:ada di} {学校:sekolah} {里:dalam}.')],
        'ü hanya ditulis bila perlu (lǜ, lǚ, nǚ). Setelah j, q, x, y, ü ditulis u (yú, jù) tetapi tetap dibaca ü.'))
    q.append(mq('一些 (beberapa) diucapkan …', ['yì xiē', 'yī xiē', 'yí xiē', 'yǐ xiē'], 0,
        ['Benar. 一 sebelum nada 1 (些 xiē), 2, atau 3 menjadi yì (nada 4). ' + E('我 买 了 一些 水果 。', '{我:Aku} {买:membeli} {了:} {一些:beberapa} {水果:buah}.'),
         'yī adalah bentuk dasar (hitungan atau kata sendirian), bukan sebelum nada 1.', 'yí dipakai sebelum nada 4 (一个 yí ge), bukan sebelum nada 1.', 'Nada 3 tidak dipakai untuk 一.'],
        '一 + nada 1/2/3 → yì (一些, 一年, 一起); 一 + nada 4 → yí (一个, 一下); 一 sendirian → yī.'))
    q.append(mq('Pada kata mana suku kedua dibaca ringan dan pendek (netral)?', G(S('先生'), S('医生'), S('生日'), S('工作')), 0,
        ['Benar. 先生 xiān sheng: suku kedua netral. ' + E('王先生 在 公司 工作 。', '{王先生:Tuan Wang} {在:di} {公司:perusahaan} {工作:bekerja}.'),
         '医生 yī shēng: suku kedua nada 1 penuh. ' + E('医生 在 医院 。', '{医生:Dokter} {在:ada di} {医院:rumah sakit}.'),
         '生日 shēng rì: suku kedua nada 4 penuh. ' + E('今天 是 我 的 生日 。', '{今天:Hari ini} {是:adalah} {我:} {的:} {生日:ulang tahunku}.'),
         '工作 gōng zuò: suku kedua nada 4 penuh. ' + E('我 在 公司 工作 。', '{我:Aku} {在:di} {公司:perusahaan} {工作:bekerja}.')],
        '先生 xiān sheng (netral) vs 医生 yī shēng (nada 1 penuh): satu-satunya yang membedakan adalah tekanan suku kedua.'))
    return dict(tabel=dict(t='html', html=tabel), p1=p1, p2=p2, chk=chk, mcq=dict(t='mcq', title='Pilihan ganda: pelafalan', instr='Pembahasan muncul setelah menjawab.', qs=q))


# =================== 5. GRAMMAR
def grammar():
    q = []
    q.append(mq('“Aku bekerja di rumah sakit.”', G(S('我 在 医院 工作'), S('我 工作 在 医院'), S('我 医院 在 工作'), S('在 我 医院 工作')), 0,
        ['Benar. 在 + tempat ditaruh SEBELUM kata kerja: 在医院工作. ' + E('我 爸爸 在 公司 工作 。', '{我:Ayahku} {爸爸:} {在:di} {公司:perusahaan} {工作:bekerja}.'),
         'Di HSK 1 tempat dengan 在 harus di depan kata kerja, bukan sesudahnya. ' + E('我 在 家 学习 。', '{我:Aku} {在:di} {家:rumah} {学习:belajar}.'),
         '在 harus langsung di depan tempat. ' + E('我 在 学校 学习 汉语 。', '{我:Aku} {在:di} {学校:sekolah} {学习:belajar} {汉语:bahasa Mandarin}.'),
         'Subjek (我) harus lebih dulu daripada 在.'],
        'Pola: subjek + 在 + tempat + kata kerja. Menanyakan pekerjaan: 你做什么工作？')
    )
    q.append(mq('“Kakakku dokter; aku juga dokter.”', G(S('我 哥哥 是 医生 ， 我 也 是 医生'), S('我 哥哥 是 医生 ， 我 是 也 医生'), S('我 哥哥 是 医生 ， 也 我 是 医生'), S('我 哥哥 也 是 医生 ， 我 是 医生')), 0,
        ['Benar. 也 ditaruh sesudah subjek dan sebelum kata kerja (我也是). ' + E('他 是 老师 ， 我 也 是 老师 。', '{他:Dia} {是:adalah} {老师:guru}, {我:aku} {也:juga} {是:adalah} {老师:guru}.'),
         '也 tidak ditaruh sesudah 是. ' + E('他 也 喝 茶 。', '{他:Dia} {也:juga} {喝:minum} {茶:teh}.'),
         '也 tidak ditaruh sebelum subjek 我.', '也 di dekat 哥哥 berarti “kakakku JUGA dokter”, mengubah arti kalimat. ' + E('我 哥哥 也 是 老师 。', '{我:Kakakku} {哥哥:} {也:juga} {是:adalah} {老师:guru}.')],
        '也 = juga (menyamakan subjek). 还 = juga / masih (menambah kegiatan): 上午上班，下午还学习。')
    )
    q.append(mq('“Aku belum membeli tiket pesawat.”', G(S('我 没有 买 机票'), S('我 不 买 了 机票'), S('我 没有 买 了 机票'), S('我 买 没有 机票')), 0,
        ['Benar. Tindakan yang belum terjadi dinegasikan dengan 没有 + kata kerja (tanpa 了). ' + E('我 没有 买 手机 。', '{我:Aku} {没有:belum} {买:membeli} {手机:ponsel}.'),
         '不 meniadakan niat atau kebiasaan; 不 + 了 tidak dipakai untuk “belum”. ' + E('我 不 买 手机 。', '{我:Aku} {不:tidak mau} {买:membeli} {手机:ponsel}.'),
         '没有 dan 了 tidak dipakai bersama: 没有 sudah berarti “belum terjadi”. ' + E('我 买 了 手机 。', '{我:Aku} {买:membeli} {了:sudah} {手机:ponsel}.'),
         '没有 harus sebelum kata kerja.'],
        'V + 了 = sudah; 没有 + V (tanpa 了) = belum. Bertanya: 你买了机票没有？')
    )
    q.append(mq('“Tahun depan aku ingin pergi ke Tiongkok.”', G(S('明年 我 想 去 中国'), S('我 想 去 中国 明年'), S('去 中国 想 明年 我'), S('想 我 明年 去 中国')), 0,
        ['Benar. Kata waktu (明年) ditaruh di depan, sebelum subjek atau kata kerja. ' + E('今年 我 想 学习 汉字 。', '{今年:Tahun ini} {我:aku} {想:ingin} {学习:belajar} {汉字:hanzi}.'),
         'Kata waktu tidak ditaruh di akhir kalimat dalam pola HSK 1. ' + E('我 昨天 去 了 医院 。', '{我:Aku} {昨天:kemarin} {去:pergi ke} {了:} {医院:rumah sakit}.'),
         'Urutan kata kacau: subjek harus di depan kata kerja.', '想 harus sesudah subjek.'],
        'Urutan: (kata waktu) + subjek + (想) + kata kerja + tujuan. 去年/今年/明年 selalu di depan.')
    )
    q.append(mq('“Aku punya beberapa buku.”', G(S('我 有 一些 书'), S('我 有 一点儿 书'), S('我 一些 有 书'), S('我 有 书 一些')), 0,
        ['Benar. 一些 + kata benda = beberapa. ' + E('我 买 了 一些 水果 。', '{我:Aku} {买:membeli} {了:} {一些:beberapa} {水果:buah}.'),
         '一点儿 = sedikit sekali; dipakai sesudah kata kerja atau kata sifat (便宜一点儿), bukan di depan benda yang bisa dihitung. ' + E('请 便宜 一点儿 。', '{请:Tolong} {便宜:murahkan} {一点儿:sedikit}.'),
         '一些 harus tepat sebelum bendanya, sesudah 有.', '一些 tidak ditaruh sesudah benda.'],
        '一些 + benda (beberapa), kata sifat/kata kerja + 一点儿 (sedikit). 一 dibaca yì sebelum 些 (nada 1).')
    )
    q.append(mq('“Teman memberiku sebuah buku sebagai hadiah.”', G(S('朋友 送 我 一 本 书'), S('朋友 送 一 本 书 我'), S('朋友 我 送 一 本 书'), S('送 朋友 我 一 本 书')), 0,
        ['Benar. 送 + penerima + benda: 送我一本书 (dua objek berurutan). ' + E('爸爸 送 我 一 个 手机 。', '{爸爸:Ayah} {送:memberi} {我:aku} {一:satu} {个:buah} {手机:ponsel}.'),
         'Penerima harus sebelum benda. ' + E('我 送 朋友 一 本 书 。', '{我:Aku} {送:memberi} {朋友:teman} {一:satu} {本:buah} {书:buku}.'),
         '送 harus langsung sesudah subjek (朋友), tidak terpisah dari 我.', 'Subjek harus di depan kata kerja.'],
        '送 + orang + benda. Bandingkan 买: 给 + orang + 买 + benda (给我买一本书).')
    )
    q.append(mq('“Hari ini tanggal 26 Desember.”', G(S('今天 是 十二 月 二十 六 号'), S('今天 是 二十 六 号 十二 月'), S('今天 十二 月 是 二十 六 号'), S('十二 月 是 今天 二十 六 号')), 0,
        ['Benar. Tanggal ditulis dari besar ke kecil: bulan dulu, lalu tanggal (十二月二十六号). ' + E('今天 是 十二 月 二十 号 。', '{今天:Hari ini} {是:adalah} {十二:dua belas} {月:bulan} {二十:dua puluh} {号:tanggal}.'),
         'Urutan terbalik: bulan (月) harus sebelum tanggal (号).', '是 harus sebelum tanggal, bukan di tengah bulan.', '今天 harus di depan sebagai subjek.'],
        'Bulan dulu, tanggal kemudian: 十二月二十六号. 几月几号？ = tanggal berapa?')
    )
    q.append(mq('“Tolong datang lagi besok.”', G(S('请 你 明天 再 来'), S('请 你 明天 在 来'), S('请 你 再 明天 来'), S('请 再 你 明天 来')), 0,
        ['Benar. 再 + kata kerja = melakukan LAGI (belum terjadi). ' + E('明天 我们 再 见 。', '{明天:Besok} {我们:kita} {再:lagi} {见:bertemu}.'),
         '在 (zài, “di / sedang”) bunyinya sama dengan 再 tetapi artinya berbeda. ' + E('我 在 家 。', '{我:Aku} {在:ada di} {家:rumah}.'),
         '再 harus langsung sebelum kata kerja, sesudah kata waktu.', '再 tidak ditaruh sebelum 你.'],
        '再 zài (lagi) dan 在 zài (di) sama bunyi: lihat huruf dalam tulisan. 再见 = sampai jumpa lagi.')
    )
    q.append(mq('“Aku mau dua bakpao.”', G(S('我 要 两 个 包子'), S('我 要 二 个 包子'), S('我 要 个 两 包子'), S('要 我 两 个 包子')), 0,
        ['Benar. Urutan: angka + penggolong + benda, dan 两 (bukan 二) sebelum penggolong. ' + E('请 给 我 两 杯 水 。', '{请:Tolong} {给:beri} {我:aku} {两:dua} {杯:gelas} {水:air}.'),
         'Sebelum penggolong, “dua” memakai 两, bukan 二. ' + E('我 有 二十 个 汉字 。', '{我:Aku} {有:punya} {二十:dua puluh} {个:buah} {汉字:hanzi}.'),
         'Penggolong harus sesudah angka.', '要 harus sesudah subjek.'],
        '两 dipakai sebelum penggolong (两个, 两杯, 两本); 二 dipakai dalam hitungan, nomor, dan 二十.')
    )
    q.append(mq('“Kamu makan daging atau tidak?” (pertanyaan V不V)', G(S('你 吃 不 吃 肉'), S('你 吃 不 肉'), S('你 不 吃 吃 肉'), S('你 吃 吃 不 肉')), 0,
        ['Benar. V + 不 + V (吃不吃) menggantikan 吗: 你吃不吃肉？ ' + E('你 喝 不 喝 茶 ？', '{你:Kamu} {喝:minum} {不:atau tidak} {喝:minum} {茶:teh}?'),
         'Kata kerja harus diulang utuh: 吃不吃, bukan 吃不.', 'Urutannya salah: 不 harus di antara dua kata kerja yang sama.', 'Dua 吃 harus mengapit 不.'],
        'V不V = V + 不 + V: 吃不吃, 好不好吃, 去不去. Tidak perlu lagi 吗 di akhir.')
    )
    q.append(mq('“Hotel tidak jauh dari stasiun MRT.”', G(S('酒店 离 地铁 不 远'), S('酒店 从 地铁 不 远'), S('酒店 离 不 远 地铁'), S('酒店 地铁 离 不 远')), 0,
        ['Benar. A + 离 + B + 远 / 不远: 离 menyatakan jarak antara dua tempat. ' + E('学校 离 我 家 很 远 。', '{学校:Sekolah} {离:dari} {我:rumahku} {家:} {很:sangat} {远:jauh}.'),
         '从 (dari) dipakai pada rute 从A到B, bukan untuk menyatakan jarak. ' + E('从 酒店 到 机场 ， 坐 地铁 一 个 小时 。', '{从:Dari} {酒店:hotel} {到:sampai} {机场:bandara}, {坐:naik} {地铁:MRT} {一:satu} {个:} {小时:jam}.'),
         '离 harus sebelum tempat kedua (B) dan 不远 sesudahnya.', 'Dua tempat tidak boleh berurutan tanpa 离.'],
        'A 离 B 远 = A jauh dari B. 从 A 到 B = dari A ke B (rute, lama perjalanan).')
    )
    q.append(mq('“Aku membelikan ibu sebuah ponsel.”', G(S('我 给 妈妈 买 了 一 个 手机'), S('我 买 给 妈妈 手机 一 个 了'), S('我 给 买 妈妈 了 一 个 手机'), S('给 我 妈妈 买 一 个 了 手机')), 0,
        ['Benar. 给 + penerima + 买 + (了) + angka + penggolong + benda. ' + E('我 想 给 家人 买 水果 。', '{我:Aku} {想:ingin} {给:untuk} {家人:keluarga} {买:membeli} {水果:buah}.'),
         'Urutan kacau: 给 harus di depan penerima dan kata kerja 买.', '给 harus sebelum penerima (妈妈), bukan sesudah kata kerja 买.', 'Subjek (我) harus di depan 给.'],
        'Pola: 给 + penerima + kata kerja. 买 (beli) dan 卖 (jual) berlawanan: 买水果 vs 卖水果.')
    )
    mcq = dict(t='mcq', title='Pilihan ganda: pola grammar minggu ini (soal baru)', instr='Pola dari Senin sampai Jumat: 在 + tempat + 工作, 也 dan 还, 没有 dan 了, kata waktu 去年/今年/明年, 一些 dan 一点儿, 送 + orang + benda, tanggal, 再 dan 在, angka + penggolong, V不V, 离 dan 从…到, serta 给 + orang + 买. Opsi sudah diacak.', qs=q)

    def add(q, ans, show, e, hint, tip): return dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip)
    fills = [
        add('我___公司工作。 (di)', ['zai', '在'], 'zài (在)', '在 + tempat sebelum kata kerja. ' + E('我 在 家 学习 汉语 。', '{我:Aku} {在:di} {家:rumah} {学习:belajar} {汉语:bahasa Mandarin}.'), 'di; hanzi atau pinyin', '在 zài (nada 4): 在 (di) dan 再 (lagi) sama bunyi.'),
        add('他是医生，___是我的朋友。 (juga)', ['ye', '也'], 'yě (也)', '也 sebelum kata kerja. ' + E('我 也 是 学生 。', '{我:Aku} {也:juga} {是:adalah} {学生:pelajar}.'), 'juga; hanzi atau pinyin', '也 yě (nada 3): 他也是 = dia juga.'),
        add('我___有买机票。 (belum)', ['mei', '没'], 'méi (没)', '没有 + kata kerja = belum. ' + E('我 没有 去 机场 。', '{我:Aku} {没有:belum} {去:pergi ke} {机场:bandara}.'), 'belum; hanzi atau pinyin', '没 méi (nada 2); bedakan dari 不 bù.'),
        add('我想___妈妈买一个手机。 (untuk)', ['gei', '给'], 'gěi (给)', '给 + penerima + 买. ' + E('我 给 妈妈 买 茶 。', '{我:Aku} {给:untuk} {妈妈:ibu} {买:membeli} {茶:teh}.'), 'untuk/kepada; hanzi atau pinyin', '给 gěi (nada 3), di depan penerima.'),
        add('机场___我家很远。 (dari / berjarak dari)', ['li', '离'], 'lí (离)', 'A 离 B 远. ' + E('机场 离 酒店 很 远 。', '{机场:Bandara} {离:dari} {酒店:hotel} {很:sangat} {远:jauh}.'), 'dari (jarak); hanzi atau pinyin', '离 lí (nada 2); beda dari 里 lǐ (di dalam, nada 3).'),
        add('请你明天___来。 (lagi)', ['zai', '再'], 'zài (再)', '再 + kata kerja = lagi. ' + E('请 再 说 一下 。', '{请:Tolong} {再:lagi} {说:ucapkan} {一下:sebentar}.'), 'lagi; hanzi atau pinyin', '再 zài (nada 4): 再见 = sampai jumpa lagi.'),
    ]
    fill = dict(t='fill', title='Isian: grammar', instr='Ketik hanzi atau pinyin tanpa nada, lalu Periksa.', qs=fills)
    return [mcq, fill]
