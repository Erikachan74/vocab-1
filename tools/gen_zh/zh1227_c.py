"""Review-17: bagian 4 Pelafalan dan 5 Grammar (soal baru; materi Vocab 32/34/36/38/40 dan Grammar+Writing 32/34/36/38/40)."""
from zh1227_lib import *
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
    dst = 'r17-' + os.path.basename(it['a'])
    COPY.append((src, dst)); it['a'] = 'audio/' + dst
    it['n'] = (DAYN[vn] + '. ' + it.get('n', '')) if it.get('n') else DAYN[vn] + '.'
    return it




def pron():
    words = [take(32, 1, 1), take(32, 1, 12), take(32, 1, 17), take(34, 1, 2), take(34, 1, 7), take(34, 1, 16), take(36, 1, 1), take(36, 1, 19),
             take(38, 1, 2), take(38, 1, 15), take(40, 1, 2), take(40, 1, 4)]
    pairs = [take(32, 2, 1), take(34, 2, 2), take(36, 2, 2), take(38, 2, 0), take(38, 2, 1), take(40, 2, 1)]
    p1 = dict(t='pron', title='Dengar lalu tirukan: 12 kata dari kelas Senin sampai Jumat', instr='Putar, tirukan keras-keras, dan bandingkan dengan pinyin di bawah tiap kata. Audio sama dengan kelas aslinya (kata, jeda, kalimat contoh, jeda, kata lagi).', items=words)
    p2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaan tipis di tiap pasangan, lalu ulangi pelan-pelan.', items=pairs)
    base = laf(40)[0]['html']
    head = base[:base.index('<tbody>') + len('<tbody>')]
    tail = ('</tbody></table></div><p class="instr" lang="id">Baris tabel diambil dari kelas Vocab Senin sampai Jumat (baris yang berbeda dari evaluasi Sabtu). '
            'Pasangan yang mudah tertukar: 事 (shì) dan 是 (shì, sama bunyinya!), 少 (shǎo) dan 小 (xiǎo), 大 (dà) dan 太 (tài), 鱼 (yú) dan 雨 (yǔ), 就 (jiù) dan 九 (jiǔ), 远 (yuǎn) dan 院 (yuàn). Latihan ada di bawah.</p>')

    def row(vn, k):
        h = laf(vn)[0]['html']
        for r in re.findall(r'<tr>.*?</tr>', h, re.S):
            if 'fitur%d.mp3' % k in r:
                src = 'vocab-%d/2026-12/audio/v%d-zh-fitur%d.mp3' % (vn, vn, k)
                dst = 'r17-v%d-zh-fitur%d.mp3' % (vn, k)
                COPY.append((src, dst))
                return r.replace('audio/v%d-zh-fitur%d.mp3' % (vn, k), 'audio/' + dst)
        raise KeyError((vn, k))
    sel = [(32, 2), (32, 7), (34, 2), (34, 5), (34, 9), (36, 2), (36, 7), (36, 9), (38, 4), (38, 8), (40, 2), (40, 7)]
    tabel = head + ''.join(row(*x) for x in sel) + tail
    tabel = tabel.replace('Contoh hari ini', 'Contoh dari kelas minggu ini')
    assert tabel.count('<audio') == len(sel), tabel.count('<audio')
    chk = dict(t='pron', title='Daftar periksa pelafalan (dicentang sendiri)', instr='', items=[], check=[
        'Aku mengucapkan 不客气 sebagai bú kè qi (不 jadi nada 2 sebelum nada 4) dan 不好意思 tetap bù hǎo yì si.',
        'Aku mengucapkan 一下 sebagai yí xià dan 一年 sebagai yì nián (一 berubah menurut nada sesudahnya).',
        'Aku mengucapkan 很远 sebagai hén yuǎn dan 水果 sebagai shuí guǒ (dua nada 3 berurutan: yang pertama naik).',
        'Aku membedakan 鱼 yú (ikan) dan 雨 yǔ (hujan), juga 就 jiù dan 九 jiǔ lewat nada.',
        'Aku membedakan z- pada 做 zuò dan zh- pada 中国 zhōng guó (lidah rata lawan lidah menggulung).',
        'Aku menirukan satu kalimat contoh (mis. 我们坐地铁去机场) dengan nada yang sama dengan audio.'])
    q = []
    q.append(mq('不客气 (sama-sama) diucapkan …', ['bú kè qi', 'bù kè qi', 'bǔ kè qi', 'bū kè qi'], 0,
        ['Benar. 不 bù berubah menjadi bú (nada 2) sebelum nada 4 (客 kè); 气 netral. ' + E('谢谢 ！ 不客气 。', '{谢谢:Terima kasih}! {不客气:Sama-sama}.'),
         'bù kè qi adalah bentuk dasar, tetapi sebelum nada 4 ia berubah menjadi bú.', 'Nada 3 tidak dipakai untuk 不.', 'Nada 1 tidak dipakai untuk 不.'],
        '不 + nada 4 → bú (不客气, 不要, 不是). Tetapi 不好意思 tetap bù hǎo yì si karena 好 bernada 3.'))
    q.append(mq('很远 (sangat jauh) diucapkan …', ['hén yuǎn', 'hěn yuǎn (nada 3 penuh)', 'hèn yuǎn', 'hēn yuǎn'], 0,
        ['Benar. Dua nada 3 berurutan (很 hěn + 远 yuǎn): yang pertama naik menjadi hén, pinyin tetap hěn yuǎn. ' + E('机场 离 我 家 很 远 。', '{机场:Bandara} {离:dari} {我:rumahku} {家:} {很:sangat} {远:jauh}.'),
         'Dua nada 3 penuh sulit diucapkan dan tidak dipakai.', 'Nada 4 pada hen salah.', 'Nada 1 pada hen salah.'],
        'Aturan 3 + 3 → 2 + 3. Contoh lain: 你好 ní hǎo, 水果 shuí guǒ, 很少 hén shǎo.'))
    q.append(mq('一下 (sebentar) diucapkan …', ['yí xià', 'yì xià', 'yī xià', 'yǐ xià'], 0,
        ['Benar. 一 sebelum nada 4 (下 xià) menjadi yí (nada 2). ' + E('请 再 说 一下 。', '{请:Tolong} {再:lagi} {说:ucapkan} {一下:sebentar}.'),
         'yì dipakai sebelum nada 1, 2, 3 (一些 yì xiē, 一年 yì nián), bukan sebelum nada 4.', 'yī adalah bentuk dasar (hitungan atau kata sendirian).', 'Nada 3 tidak dipakai untuk 一.'],
        '一 + nada 4 → yí (一个, 一下); 一 + nada 1/2/3 → yì (一些, 一年, 一起); 一 sendirian → yī.'))
    q.append(mq('Pada kata mana suku kedua dibaca ringan dan pendek (netral)?', G(S('朋友'), S('机场'), S('地铁'), S('生日')), 0,
        ['Benar. 朋友 péng you: suku kedua netral. ' + E('我 有 很 多 朋友 。', '{我:Aku} {有:punya} {很:sangat} {多:banyak} {朋友:teman}.'),
         '机场 jī chǎng: suku kedua nada 3 penuh. ' + E('我们 去 机场 。', '{我们:Kami} {去:pergi ke} {机场:bandara}.'),
         '地铁 dì tiě: suku kedua nada 3 penuh. ' + E('我们 坐 地铁 。', '{我们:Kami} {坐:naik} {地铁:MRT}.'),
         '生日 shēng rì: suku kedua nada 4 penuh. ' + E('今天 是 我 的 生日 。', '{今天:Hari ini} {是:adalah} {我:} {的:} {生日:ulang tahunku}.')],
        'Suku kedua netral muncul pada 朋友, 先生, 东西, 便宜, 喜欢, 谢谢. Hafalkan sebagai satu kata.'))
    q.append(mq('Huruf 儿 pada 面条儿 (miàn tiáor) diucapkan …', ['menyatu dengan suku sebelumnya (tiáor), tanpa suku kata baru', 'sebagai suku kata terpisah “er” bernada 3', 'tidak diucapkan sama sekali', 'sebagai “ri” dengan nada 4'], 0,
        ['Benar. 儿 di sini adalah erhua: ujung lidah menggulung di akhir suku kata, jadi tiáo + r = tiáor. ' + E('生日 的 时候 吃 面条儿 。', '{生日:Saat ulang tahun} {的:} {时候:} {吃:makan} {面条儿:mi}.'),
         'Erhua tidak menambah suku kata; “er” penuh nada 3 hanya untuk kata 二 atau 儿子 (anak laki-laki), bukan akhiran 面条儿.',
         'Tanpa erhua, kata ini tetap dipahami, tetapi di Beijing 儿 diucapkan; tulisan 儿 tidak dihilangkan.', 'Bunyi “ri” adalah huruf 日, bukan 儿.'],
        'Erhua: akhiran 儿 membuat suku sebelumnya berakhir dengan bunyi r: 面条儿 miàn tiáor, 好玩儿 hǎo wánr.'))
    q.append(mq('Kata mana yang diawali bunyi z- (ujung lidah rata, bukan menggulung)?', G(S('做'), S('知道'), S('中国'), S('事')), 0,
        ['Benar. 做 zuò: z- (lidah rata di belakang gigi atas). ' + E('你 做 什么 工作 ？', '{你:Kamu} {做:melakukan} {什么:apa} {工作:pekerjaan}?'),
         '知道 zhī dao: zh- (lidah menggulung ke atas). ' + E('我 知道 他 的 名字 。', '{我:Aku} {知道:tahu} {他:dia} {的:} {名字:nama}.'),
         '中国 zhōng guó: zh- (lidah menggulung). ' + E('我 想 去 中国 。', '{我:Aku} {想:ingin} {去:pergi ke} {中国:Tiongkok}.'),
         '事 shì: sh- (lidah menggulung, mendesis). ' + E('你 有 什么 事 ？', '{你:Kamu} {有:ada} {什么:apa} {事:urusan}?')],
        'z, c, s = lidah rata; zh, ch, sh = lidah menggulung. Pasangan: 做 zuò vs 住 zhù, 吃 chī vs 次 cì.'))
    q.append(mq('Kata mana yang diawali q- (bibir tersenyum, berhembus)?', G(S('钱'), S('酒店'), S('想'), S('吃')), 0,
        ['Benar. 钱 qián: q- berhembus, bibir tersenyum, lidah di belakang gigi bawah. ' + E('这 个 多少 钱 ？', '{这:Ini} {个:} {多少:berapa} {钱:harga}?'),
         '酒店 jiǔ diàn: j- (tanpa hembusan), bukan q-. ' + E('我们 在 酒店 住 了 三 天 。', '{我们:Kami} {在:di} {酒店:hotel} {住:menginap} {了:} {三:tiga} {天:hari}.'),
         '想 xiǎng: x- (mendesis, bibir tersenyum). ' + E('我 想 去 机场 。', '{我:Aku} {想:ingin} {去:pergi ke} {机场:bandara}.'),
         '吃 chī: ch- (lidah menggulung, berhembus), bukan q-. ' + E('我们 去 饭馆 吃 饭 。', '{我们:Kami} {去:pergi ke} {饭馆:restoran} {吃:makan} {饭:nasi}.')],
        'j (tanpa hembusan), q (berhembus), x (mendesis): satu keluarga, bibir tersenyum. ch- berbeda: lidah menggulung.'))
    return dict(tabel=dict(t='html', html=tabel), p1=p1, p2=p2, chk=chk, mcq=dict(t='mcq', title='Pilihan ganda: pelafalan', instr='Pembahasan muncul setelah menjawab.', qs=q))


# =================== 5. GRAMMAR
def grammar():
    q = []

    def GQ(question, good, bads, why_good, why_bads, tip):
        opts = G(*([S(good)] + [S(b) for b in bads]))
        q.append(mq(question, opts, 0, [why_good] + why_bads, tip))

    GQ('“Permisi, bisakah Anda mengucapkannya sekali lagi?”', '请问 ， 您 能 再 说 一下 吗', ['请问 ， 您 再 能 说 一下 吗', '请问 ， 您 能 说 再 一下 吗', '请问 ， 您 能 再 一下 说 吗'],
       'Benar. 请问 + 能 + (再) + kata kerja + 一下 + 吗: 能 menyatakan “bisakah”, 再 sebelum kata kerja, 一下 sesudahnya. ' + E('请问 ， 你 能 说 汉语 吗 ？', '{请问:Permisi}, {你:kamu} {能:bisa} {说:berbicara} {汉语:bahasa Mandarin} {吗:}?'),
       ['能 harus lebih dulu daripada 再: 能再说, bukan 再能说. ' + E('我 能 再 来 吗 ？', '{我:Aku} {能:boleh} {再:lagi} {来:datang} {吗:}?'),
        '再 harus langsung di depan kata kerja (再说), bukan di depan 一下. ' + E('请 再 说 一下 。', '{请:Tolong} {再:lagi} {说:ucapkan} {一下:sebentar}.'),
        '一下 ditaruh sesudah kata kerja, bukan sebelumnya. ' + E('你 看 一下 。', '{你:Kamu} {看:lihat} {一下:sebentar}.')],
       'Pola sopan: 请问 + 您 + 能 + V + 吗？ 一下 melunakkan permintaan: 说一下, 看一下, 休息一下.')
    GQ('“Aku bisa berbicara bahasa Mandarin sedikit.”', '我 会 说 一点儿 汉语', ['我 会 说 汉语 一点儿', '我 一点儿 会 说 汉语', '我 说 会 一点儿 汉语'],
       'Benar. 会 + kata kerja + 一点儿 + benda: 一点儿 sebelum benda yang tidak dihitung. ' + E('我 会 写 一点儿 汉字 。', '{我:Aku} {会:bisa} {写:menulis} {一点儿:sedikit} {汉字:hanzi}.'),
       ['一点儿 tidak ditaruh sesudah benda dalam pola ini. ' + E('请 便宜 一点儿 。', '{请:Tolong} {便宜:murahkan} {一点儿:sedikit}.'),
        '会 harus lebih dulu daripada 一点儿 dan kata kerja; 一点儿 tidak berada di depan 会.', '会 harus langsung di depan kata kerja 说, bukan sesudahnya. ' + E('我 会 写 汉字 。', '{我:Aku} {会:bisa} {写:menulis} {汉字:hanzi}.')],
       '会 + V = bisa (hasil belajar). 一点儿 + benda = sedikit; kata sifat + 一点儿 = lebih … sedikit (快一点儿).')
    GQ('“Bagaimana cara membaca huruf ini?”', '这 个 字 怎么 读', ['这 个 字 读 怎么', '怎么 这 个 字 读', '这 个 怎么 字 读'],
       'Benar. 怎么 + kata kerja ditaruh tepat di depan kata kerja: 怎么读 (bagaimana membaca). ' + E('这 个 字 怎么 写 ？', '{这:Huruf ini} {个:} {字:} {怎么:bagaimana} {写:menulis}?'),
       ['怎么 tidak ditaruh sesudah kata kerja. ' + E('你 怎么 回家 ？', '{你:Kamu} {怎么:bagaimana} {回家:pulang}?'),
        '怎么 tidak ditaruh di awal kalimat sebelum objek 这个字 dalam pola ini.', '怎么 menyela 这个 dan 字, memecah “huruf ini”. ' + E('这 个 字 是 什么 ？', '{这:Huruf ini} {个:} {字:} {是:adalah} {什么:apa}?')],
       '怎么 + V = “bagaimana (cara)”: 怎么读, 怎么写, 怎么去, 怎么走.')
    GQ('“Kapan (tanggal berapa) ulang tahunmu?”', '你 的 生日 是 几 月 几 号', ['你 的 生日 是 几 号 几 月', '你 的 生日 几 月 是 几 号', '几 月 几 号 你 的 生日 是'],
       'Benar. Bulan (几月) dulu, lalu tanggal (几号). ' + E('今天 是 十二 月 二十 七 号 。', '{今天:Hari ini} {是:adalah} {十二:dua belas} {月:bulan} {二十:dua puluh} {七:tujuh} {号:tanggal}.'),
       ['Urutan terbalik: tanggal tidak boleh mendahului bulan.', '是 harus tepat sebelum pertanyaan tanggal, tidak menyela “几月”.', 'Kata tanya di awal kalimat tidak dipakai di sini; kalimatnya tetap berurut: subjek + 是 + 几月几号. ' + E('明天 是 几 月 几 号 ？', '{明天:Besok} {是:adalah} {几:berapa} {月:bulan} {几:berapa} {号:tanggal}?')],
       '几月几号？ = tanggal berapa? Jawab: 十二月二十四号.')
    GQ('“Minggu depan aku pergi ke Beijing.”', '下 个 星期 我 去 北京', ['我 去 北京 下 个 星期', '下 星期 个 我 去 北京', '个 下 星期 我 去 北京'],
       'Benar. 下 + 个 + 星期 / 月 = minggu / bulan depan; kata waktu di depan. ' + E('下 个 月 我 想 去 中国 。', '{下:Depan} {个:} {月:bulan} {我:aku} {想:ingin} {去:pergi ke} {中国:Tiongkok}.'),
       ['Kata waktu 下个星期 tidak ditaruh di akhir kalimat dalam pola HSK 1. ' + E('我 昨天 去 了 医院 。', '{我:Aku} {昨天:kemarin} {去:pergi ke} {了:} {医院:rumah sakit}.'),
        'Penggolong 个 harus langsung sesudah 下: 下个星期, bukan 下星期个.', '个 harus sesudah 下, tidak di depan.'],
       '下个星期 / 下个月 = berikutnya; 上个星期 / 上个月 = yang lalu. 星期 dan 月 diperlakukan sebagai benda yang dihitung.')
    GQ('“Saat ulang tahun, aku makan mi.”', '过 生日 的 时候 ， 我 吃 面条儿', ['生日 过 的 时候 ， 我 吃 面条儿', '我 吃 面条儿 的 时候 ， 过 生日', '过 生日 时候 的 ， 我 吃 面条儿'],
       'Benar. ……的时候 = “pada saat …”: klausa waktu + 的时候, lalu kalimat utama. ' + E('下班 的 时候 ， 我 很 高兴 。', '{下班:Pulang kerja} {的:} {时候:saat}, {我:aku} {很:sangat} {高兴:senang}.'),
       ['Urutan 过生日 dibalik (生日过) tidak dipakai; kata kerja 过 harus di depan bendanya. ' + E('我们 一起 过 年 。', '{我们:Kami} {一起:bersama} {过:merayakan} {年:tahun baru}.'),
        'Kalimat ini grammar-nya benar tetapi artinya berbeda: “saat aku makan mi, aku merayakan ulang tahun”. Waktu dan kegiatan tertukar.', '的 harus berada sebelum 时候: …的时候, bukan 时候的.'],
       'Klausa + 的时候 = ketika. Klausa waktu selalu di depan kalimat utama.')
    GQ('“Aku ingin pulang ke rumah untuk istirahat.”', '我 想 回家 休息', ['我 想 休息 回家', '我 回 想 家 休息', '想 我 回家 休息'],
       'Benar. 回 + tempat + kata kerja: pergi ke tempat dulu, lalu melakukan kegiatan. ' + E('我 想 去 商店 买 东西 。', '{我:Aku} {想:ingin} {去:pergi ke} {商店:toko} {买:membeli} {东西:barang}.'),
       ['Urutan kegiatan terbalik: istirahat dulu baru pulang tidak sesuai maksud “pulang untuk istirahat”.', '想 harus langsung di depan 回, bukan dipecah.', '想 harus sesudah subjek 我.'],
       'Pola gerak: 去/回 + tempat + kata kerja (tujuan): 去学校学习, 回家休息, 去饭馆吃饭.')
    GQ('“Jangan terlalu terlambat.”', '不要 太 晚', ['太 不要 晚', '不 太 要 晚', '要 不 太 晚'],
       'Benar. 不要 + kata sifat/kata kerja = “jangan”. 不要太晚 = jangan terlalu terlambat. ' + E('你 不要 太 忙 。', '{你:Kamu} {不要:jangan} {太:terlalu} {忙:sibuk}.'),
       ['不要 harus di depan 太, bukan sesudahnya. ' + E('不要 说话 。', '{不要:Jangan} {说话:berbicara}.'),
        '不太 berarti “tidak terlalu” dan bukan “jangan”; dan 要 tidak boleh disisipkan setelahnya.', '要不 bukan pola larangan di HSK 1.'],
       '不要 = jangan (larangan). 不太 + kata sifat = tidak terlalu. Keduanya berbeda arti.')
    GQ('“Tolong beri aku dua gelas teh susu.”', '请 给 我 两 杯 奶茶', ['请 我 给 两 杯 奶茶', '给 请 我 两 杯 奶茶', '请 给 两 杯 我 奶茶'],
       'Benar. 请 + 给 + 我 + angka + penggolong + benda. ' + E('请 给 我 一 个 面 。', '{请:Tolong} {给:beri} {我:aku} {一:satu} {个:porsi} {面:mi}.'),
       ['请 harus lebih dulu daripada 给, dan 我 sesudahnya. ' + E('请 给 他 一 杯 水 。', '{请:Tolong} {给:beri} {他:dia} {一:satu} {杯:gelas} {水:air}.'),
        '请 harus di depan 给.', 'Penerima (我) harus sebelum angka dan benda.'],
       '请给我 + angka + penggolong + benda adalah kalimat memesan paling sopan di restoran.')
    GQ('“Di toko ada banyak buah.”', '商店 里 有 很 多 水果', ['商店 有 里 很 多 水果', '里 商店 有 很 多 水果', '有 商店 里 很 多 水果'],
       'Benar. Tempat + 里 + 有 + benda: 里 menempel pada tempat (商店里). ' + E('饭馆 里 有 很 多 人 。', '{饭馆:Restoran} {里:dalam} {有:ada} {很:sangat} {多:banyak} {人:orang}.'),
       ['里 harus langsung menempel pada tempat sebelum 有. ' + E('家 里 有 三 个 人 。', '{家:Rumah} {里:dalam} {有:ada} {三:tiga} {个:orang} {人:}.'),
        '里 tidak ditaruh sebelum tempatnya.', '有 tidak ditaruh di depan tempat dalam kalimat keberadaan ini.'],
       'Tempat + 里 + 有 + benda = di … ada …. Bandingkan 在: benda + 在 + tempat.')
    GQ('“Aku paling suka makan ikan.”', '我 最 喜欢 吃 鱼', ['我 喜欢 最 吃 鱼', '我 最 吃 喜欢 鱼', '最 我 喜欢 吃 鱼'],
       'Benar. 最 + kata kerja perasaan/kata sifat: 最喜欢 = paling suka. ' + E('我 最 喜欢 喝 绿茶 。', '{我:Aku} {最:paling} {喜欢:suka} {喝:minum} {绿茶:teh hijau}.'),
       ['最 harus tepat di depan 喜欢, bukan sesudahnya. ' + E('这 个 最 好吃 。', '{这:Ini} {个:} {最:paling} {好吃:enak}.'),
        '最 tidak menyela 吃 dan bendanya; 喜欢 harus sebelum 吃.', '最 harus sesudah subjek 我.'],
       '最 = paling: 最喜欢, 最好吃, 最大. Letakkan sebelum kata yang diperkuat.')
    mcq = dict(t='mcq', title='Pilihan ganda: pola grammar minggu ini (soal baru)', instr='Pola dari Senin sampai Jumat: 请问 + 能, 会 + 一点儿, 怎么 + kata kerja, 几月几号, 下个星期, ……的时候, 回 + tempat + kata kerja, 不要, 请给我, tempat + 里 + 有, dan 最. Opsi sudah diacak.', qs=q)

    def add(q, ans, show, e, hint, tip): return dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip)
    fills = [
        add('我今年二十___。 (tahun usia; satu karakter)', ['sui', '岁'], 'suì (岁)', '岁 = tahun (usia). ' + E('我 今年 二十 岁 。', '{我:Aku} {今年:tahun ini} {二十:dua puluh} {岁:tahun}.'), 'usia; hanzi atau pinyin', '岁 suì (nada 4), dipakai setelah angka untuk usia.'),
        add('这个字___么读？ (bagaimana; hanya karakter pertama)', ['zen', '怎'], 'zěn (怎)', '怎么 = bagaimana. ' + E('这 个 字 怎么 写 ？', '{这:Huruf ini} {个:} {字:} {怎么:bagaimana} {写:menulis}?'), 'bagaimana; hanzi atau pinyin', '怎 zěn (nada 3), selalu berpasangan dengan 么.'),
        add('下___星期我去北京。 (penggolong)', ['ge', '个'], 'ge / gè (个)', '下个星期 = minggu depan. ' + E('下 个 月 我 想 去 中国 。', '{下:Depan} {个:} {月:bulan} {我:aku} {想:ingin} {去:pergi ke} {中国:Tiongkok}.'), 'penggolong; hanzi atau pinyin', '个 dibaca ge (netral) atau gè (nada 4); keduanya diterima.'),
        add('过生日的___，我吃面条儿。 (saat; hanya karakter terakhir)', ['hou', '候'], 'hòu / hou (候)', '……的时候 = pada saat …. ' + E('下班 的 时候 ， 我 很 高兴 。', '{下班:Pulang kerja} {的:} {时候:saat}, {我:aku} {很:sangat} {高兴:senang}.'), 'waktu; hanzi atau pinyin', '候 hou netral: 时候 shí hou.'),
        add('我想___家休息。 (pulang)', ['hui', '回'], 'huí (回)', '回家 = pulang. ' + E('下班 了 ， 我 回家 。', '{下班:Pulang kerja} {了:}, {我:aku} {回家:pulang}.'), 'pulang; hanzi atau pinyin', '回 huí (nada 2).'),
        add('商店___有很多水果。 (dalam)', ['li', '里'], 'lǐ (里)', 'tempat + 里 + 有. ' + E('商店 里 有 很 多 东西 。', '{商店:Toko} {里:dalam} {有:ada} {很:sangat} {多:banyak} {东西:barang}.'), 'dalam; hanzi atau pinyin', '里 lǐ (nada 3, di dalam) berbeda dengan 离 lí (nada 2, berjarak dari).'),
    ]
    fill = dict(t='fill', title='Isian: grammar', instr='Ketik hanzi atau pinyin tanpa nada, lalu Periksa.', qs=fills)
    return [mcq, fill]
