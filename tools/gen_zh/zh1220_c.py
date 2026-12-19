"""Review-13: bagian 4 Pelafalan dan 5 Grammar (soal baru; kata, pasangan, dan baris tabel berbeda dari Review 11)."""
from zh1220_lib import *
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
    dst = 'r13-' + os.path.basename(it['a'])
    COPY.append((src, dst)); it['a'] = 'audio/' + dst
    it['n'] = (DAYN[vn] + '. ' + it.get('n', '')) if it.get('n') else DAYN[vn] + '.'
    return it


def pron():
    words = [take(22, 1, 1), take(22, 1, 8), take(22, 1, 17), take(24, 1, 4), take(24, 1, 6), take(26, 1, 2),
             take(26, 1, 14), take(28, 1, 4), take(28, 1, 11), take(30, 1, 7), take(30, 1, 14), take(30, 1, 19)]
    pairs = [take(22, 2, 1), take(24, 2, 1), take(26, 2, 3), take(28, 2, 2), take(30, 2, 0), take(30, 2, 1)]
    p1 = dict(t='pron', title='Dengar lalu tirukan: 12 kata dari kelas Senin sampai Jumat', instr='Putar, tirukan keras-keras, dan bandingkan dengan pinyin di bawah tiap kata. Audio sama dengan kelas aslinya (kata, jeda, kalimat contoh, jeda, kata lagi).', items=words)
    p2 = dict(t='pron', title='Pasangan bunyi mirip', instr='Dengarkan perbedaan tipis di tiap pasangan, lalu ulangi pelan-pelan.', items=pairs)
    base = laf(30)[0]['html']
    head = base[:base.index('<tbody>') + len('<tbody>')]
    tail = ('</tbody></table></div><p class="instr" lang="id">Baris tabel diambil dari kelas Vocab Senin sampai Jumat (baris yang berbeda dari evaluasi kemarin). '
            'Pasangan yang mudah tertukar: 睡 (shuì) dan 水 (shuǐ), 医生 (yī shēng) dan 先生 (xiān sheng), 住 (zhù) dan 找 (zhǎo), 回 (huí) dan 会 (huì), 她们 (tā men) dan 他们 (tā men, sama bunyinya!). Latihan ada di bawah.</p>')

    def row(vn, k):
        h = laf(vn)[0]['html']
        for r in re.findall(r'<tr>.*?</tr>', h, re.S):
            if 'fitur%d.mp3' % k in r:
                src = 'vocab-%d/2026-12/audio/v%d-zh-fitur%d.mp3' % (vn, vn, k)
                dst = 'r13-v%d-zh-fitur%d.mp3' % (vn, k)
                COPY.append((src, dst))
                return r.replace('audio/v%d-zh-fitur%d.mp3' % (vn, k), 'audio/' + dst)
        raise KeyError((vn, k))
    sel = [(22, 3), (22, 8), (22, 10), (24, 4), (24, 10), (26, 7), (26, 8), (28, 5), (28, 10), (30, 4), (30, 5), (30, 7)]
    tabel = head + ''.join(row(*x) for x in sel) + tail
    tabel = tabel.replace('Contoh hari ini', 'Contoh dari kelas minggu ini')
    assert tabel.count('<audio') == len(sel), tabel.count('<audio')
    chk = dict(t='pron', title='Daftar periksa pelafalan (dicentang sendiri)', instr='', items=[], check=[
        'Aku mengucapkan 不要 sebagai bú yào (不 berubah jadi nada 2 sebelum nada 4).',
        'Aku mengucapkan 一个 sebagai yí ge, bukan yī gè.',
        'Aku membedakan 睡觉 shuì jiào (tidur) dan 水 shuǐ (air) dari nadanya.',
        'Aku mengucapkan akhiran -ng (东西 dōng xi) dengan pangkal lidah ke belakang, berbeda dari -n (问题 wèn tí).',
        'Aku mengucapkan suku kedua 朋友 péng you ringan dan pendek (netral).',
        'Aku menirukan satu kalimat contoh (mis. 你什么时候有时间？) dengan nada yang sama dengan audio.'])
    q = []
    q.append(mq('不要 (jangan) diucapkan …', ['bú yào', 'bù yào', 'bǔ yào', 'bū yào'], 0,
        ['Benar. 不 bù (nada 4) berubah menjadi bú (nada 2) sebelum nada 4 (要 yào). ' + E('你 不要 去 。', '{你:Kamu} {不要:jangan} {去:pergi}.'),
         'bù yào hanya muncul bila 不 dibaca sendirian atau sebelum nada 1, 2, 3. Sebelum nada 4 ia berubah.', 'Nada 3 tidak dipakai untuk 不.', 'Nada 1 tidak dipakai untuk 不.'],
        'Aturan 不: 不 + nada 4 → bú. Contoh: 不是 bú shì, 不坐 bú zuò, 不对 bú duì. Tetapi 不好 bù hǎo tetap bù.'))
    q.append(mq('Kata mana yang berawal zh- (ujung lidah menggulung ke langit-langit)?', G(S('桌子'), S('做饭'), S('坐'), S('字')), 0,
        ['Benar. 桌 zhuō: zh- (lidah menggulung). ' + E('书 在 桌子 上 。', '{书:Buku} {在:ada di} {桌子:meja} {上:atas}.'),
         '做 zuò: z- (lidah rata, di belakang gigi depan). ' + E('妈妈 在 家 做饭 。', '{妈妈:Ibu} {在:di} {家:rumah} {做饭:memasak}.'),
         '坐 zuò: z- (lidah rata). ' + E('我 想 坐 火车 。', '{我:Aku} {想:ingin} {坐:naik} {火车:kereta api}.'),
         '字 zì: z- (lidah rata). ' + E('这 个 汉字 很 好 。', '{这:Huruf} {个:} {汉字:ini} {很:sangat} {好:bagus}.')],
        'zh- (lidah menggulung) vs z- (lidah rata): 桌 zhuō vs 坐/做 zuò; 住 zhù vs 字 zì.'))
    q.append(mq('一个 (satu buah) diucapkan …', ['yí ge', 'yī gè', 'yì ge', 'yǐ gè'], 0,
        ['Benar. 一 sebelum nada 4 (个 gè) dibaca yí; 个 sendiri sering netral: ge. ' + E('我 有 一|yí 个 问题 。', '{我:Aku} {有:punya} {一:satu} {个:buah} {问题:pertanyaan}.'),
         'yī gè adalah bentuk dasar, tetapi jarang dipakai dalam percakapan; 一 berubah sebelum 个.', 'yì dipakai sebelum nada 1, 2, 3 (一起 yì qǐ), bukan sebelum nada 4.', 'Nada 3 tidak dipakai untuk 一.'],
        '一 + nada 4 → yí; 一 + nada 1/2/3 → yì; 一 sendirian atau hitungan → yī.'))
    q.append(mq('Dalam 朋友 péng you, suku kata kedua (友) dibaca …', ['ringan dan pendek (netral)', 'nada 3 penuh, turun lalu naik', 'nada 4, turun tegas', 'nada 2, naik tinggi'], 0,
        ['Benar. Di dalam kata 朋友, 友 kehilangan nadanya dan dibaca ringan: péng you. ' + E('他 是 我 的 朋友 。', '{他:Dia} {是:adalah} {我:} {的:} {朋友:temanku}.'),
         'Nada 3 penuh adalah bentuk 友 sendirian (yǒu), bukan dalam 朋友.', 'Nada 4 salah; kata itu tidak punya tekanan di suku kedua.', 'Nada 2 salah.'],
        'Suku kata netral (tanpa tanda nada): 朋友 péng you, 时候 shí hou, 认识 rèn shi, 桌子 zhuō zi.'))
    q.append(mq('Kata mana yang suku pertamanya berakhiran -ng (pangkal lidah ke belakang)?', G(S('东西'), S('问题'), S('汉字'), S('现在')), 0,
        ['Benar. 东 dōng berakhiran -ng. ' + E('桌子 上 有 很 多 东西 。', '{桌子:Meja} {上:atas} {有:ada} {很:sangat} {多:banyak} {东西:barang}.'),
         '问 wèn berakhiran -n (ujung lidah menyentuh gusi). ' + E('我 想 问 老师 。', '{我:Aku} {想:ingin} {问:bertanya pada} {老师:guru}.'),
         '汉 hàn berakhiran -n. ' + E('我 会 写 汉字 。', '{我:Aku} {会:bisa} {写:menulis} {汉字:hanzi}.'),
         '现 xiàn berakhiran -n. ' + E('现在 十 点 。', '{现在:Sekarang} pukul {十:sepuluh}.')],
        '-n: ujung lidah naik ke gusi; -ng: pangkal lidah naik ke belakang, mulut tetap terbuka.'))
    q.append(mq('很冷 hěn lěng (dua nada 3 berurutan) diucapkan …', ['hén lěng', 'hěn lěng (keduanya nada 3 penuh)', 'hèn lěng', 'hēn lěng'], 0,
        ['Benar. Dua nada 3 berurutan: yang pertama berubah menjadi nada 2, pinyin tetap ditulis hěn lěng. ' + E('外边 很 冷 。', '{外边:Di luar} {很:sangat} {冷:dingin}.'),
         'Dua nada 3 penuh sulit diucapkan dan tidak dipakai.', 'Nada 4 pada hěn salah.', 'Nada 1 pada hěn salah.'],
        'Aturan 3 + 3 → 2 + 3. Contoh lain: 你好 ní hǎo, 我想 wó xiǎng, 有点儿 yóu diǎnr.'))
    q.append(mq('Kata mana yang berarti “air” dan diucapkan shuǐ (nada 3)?', G(S('水'), S('睡觉'), S('说话'), S('十')), 0,
        ['Benar. 水 shuǐ (nada 3, turun lalu naik tipis). ' + E('我 想 喝 水 。', '{我:Aku} {想:ingin} {喝:minum} {水:air}.'),
         '睡 shuì (nada 4) artinya tidur; bunyi awalnya sama (shu-), nadanya yang membedakan. ' + E('我 想 睡觉 。', '{我:Aku} {想:ingin} {睡觉:tidur}.'),
         '说 shuō (nada 1) = berbicara. ' + E('请 你 说话 。', '{请:Silakan} {你:kamu} {说话:berbicara}.'),
         '十 shí (nada 2) = sepuluh. ' + E('现在 十 点 。', '{现在:Sekarang} pukul {十:sepuluh}.')],
        '水 shuǐ (air, nada 3) vs 睡 shuì (tidur, nada 4): satu nada mengubah arti.'))
    return dict(tabel=dict(t='html', html=tabel), p1=p1, p2=p2, chk=chk, mcq=dict(t='mcq', title='Pilihan ganda: pelafalan', instr='Pembahasan muncul setelah menjawab.', qs=q))


# =================== 5. GRAMMAR
def grammar():
    q = []
    q.append(mq('“Aku agak kedinginan.”', G(S('我 有点儿 冷'), S('我 冷 有点儿'), S('有点儿 我 冷'), S('我 一点儿 冷')), 0,
        ['Benar. 有点儿 + kata sifat = agak (biasanya keluhan). ' + E('我 有点儿 热 。', '{我:Aku} {有点儿:agak} {热:panas}.'),
         '有点儿 harus di depan kata sifatnya, bukan sesudahnya. ' + E('他 有点儿 忙 。', '{他:Dia} {有点儿:agak} {忙:sibuk}.'),
         '有点儿 tidak ditaruh sebelum subjek.', '一点儿 dipakai sesudah kata sifat/kata kerja (好一点儿 = sedikit lebih baik), bukan sebelum kata sifat. ' + E('你 好 一点儿 了 吗 ？', '{你:Kamu} {好:baik} {一点儿:sedikit} {了:} {吗:}?')],
        '有点儿 + sifat = agak (keluhan); sifat/kata kerja + 一点儿 = sedikit.'))
    q.append(mq('“Kemarin aku tidak pergi ke sekolah.”', G(S('我 昨天 没 去 学校'), S('我 昨天 不 去 学校'), S('我 没 昨天 去 学校'), S('我 昨天 去 没 学校')), 0,
        ['Benar. Peristiwa lampau yang tidak terjadi dinegasikan dengan 没(有), diletakkan sebelum kata kerja. ' + E('他 昨天 没 来 。', '{他:Dia} {昨天:kemarin} {没:tidak} {来:datang}.'),
         '不 meniadakan kebiasaan atau niat (sekarang/masa depan), bukan peristiwa lampau. ' + E('我 明天 不 去 学校 。', '{我:Aku} {明天:besok} {不:tidak} {去:pergi ke} {学校:sekolah}.'),
         'Kata waktu harus lebih dulu dari 没. ' + E('我 昨天 去 医院 了 。', '{我:Aku} {昨天:kemarin} {去:pergi ke} {医院:rumah sakit} {了:}.'),
         '没 tidak ditaruh di antara kata kerja dan tempat.'],
        '没(有) + kata kerja = tidak terjadi (lampau); 不 + kata kerja = tidak mau / tidak biasa (sekarang atau nanti).'))
    q.append(mq('“Buku-buku itu ada di atas meja.”', G(S('那些 书 在 桌子 上'), S('书 那些 在 桌子 上'), S('书 在 那些 桌子 上'), S('在 桌子 上 那些 书')), 0,
        ['Benar. 那些 + benda jamak. ' + E('这些 杯子 很 好 。', '{这些:Gelas-gelas ini} {杯子:} {很:sangat} {好:bagus}.'),
         '那些 adalah satu unit (itu, jamak): 那些书, bukan 那书些.', 'Kata arah 上 sesudah tempat (桌子上).', 'Kalimat tidak dibuka dengan 在; benda tertentu lebih dulu. ' + E('书 在 桌子 上 。', '{书:Buku} {在:ada di} {桌子:meja} {上:atas}.')],
        '这 / 那 + 些 + benda = “ini/itu” jamak. 有的 = ada yang, sebagian.'))
    q.append(mq('“Rumah temanku ada di depan rumah sakit.”', G(S('我 朋友 的 家 在 医院 前边'), S('我 朋友 家 医院 前边 在'), S('我 的 朋友 在 家 医院 前边'), S('医院 前边 在 我 朋友 的 家')), 0,
        ['Benar. Pemilik + 的 + benda, lalu 在 + tempat + kata arah. ' + E('我 朋友 的 家 在 学校 后边 。', '{我:Temanku} {朋友:} {的:} {家:rumah} {在:ada di} {学校:sekolah} {后边:belakang}.'),
         '在 harus sebelum tempat. ' + E('书店 在 医院 后边 。', '{书店:Toko buku} {在:ada di} {医院:rumah sakit} {后边:belakang}.'),
         '在 tidak ditaruh sebelum 家 (benda yang ditempatkan).', 'Benda yang dicari lebih dulu, lalu 在 dan tempat. ' + E('我 家 在 学校 前边 。', '{我:Rumahku} {家:} {在:ada di} {学校:sekolah} {前边:depan}.')],
        'Pola: pemilik + 的 + benda + 在 + tempat + kata arah (前边/后边/里/上).'))
    q.append(mq('“Aku pulang ke rumah pukul lima.”', G(S('我 五 点 回 家'), S('我 回 五 点 家'), S('回 家 我 五 点'), S('我 回 家 了 五 点')), 0,
        ['Benar. Kata waktu (五点) sebelum kata kerja (回家). ' + E('我 八 点 去 学校 。', '{我:Aku} pukul {八:delapan} {去:pergi ke} {学校:sekolah}.'),
         'Kata waktu tidak ditaruh di tengah kata kerja dan objeknya.', 'Subjek harus di depan.', 'Kata waktu tidak ditaruh sesudah objek. ' + E('我 昨天 回 家 了 。', '{我:Aku} {昨天:kemarin} {回:pulang} {家:rumah} {了:}.')],
        'Urutan: subjek + waktu + kata kerja + objek.'))
    q.append(mq('“Ayahku pergi bekerja dengan mengemudi.”', G(S('我 爸爸 开车 去 上班'), S('我 爸爸 去 上班 开车'), S('我 爸爸 去 开车 上班'), S('开车 我 爸爸 去 上班')), 0,
        ['Benar. Cara (开车) dulu, lalu tujuan atau kegiatan (去上班). ' + E('他 开车 来 学校 。', '{他:Dia} {开车:mengemudi} {来:datang ke} {学校:sekolah}.'),
         'Cara tidak ditaruh sesudah tujuan. ' + E('我 坐 火车 回 家 。', '{我:Aku} {坐:naik} {火车:kereta api} {回:pulang} {家:rumah}.'),
         '开车 tidak ditaruh di antara 去 dan 上班.', 'Subjek (我爸爸) lebih dulu.'],
        '开车 / 坐 + kendaraan + 去 / 来 / 回: urutan kata = urutan kejadian.'))
    q.append(mq('“Aku menelepon ibuku.”', G(S('我 给 妈妈 打电话'), S('我 打电话 妈妈 给'), S('我 妈妈 给 打电话'), S('给 我 打电话 妈妈')), 0,
        ['Benar. 给 + penerima + 打电话. ' + E('我 给 朋友 打电话 。', '{我:Aku} {给:kepada} {朋友:temanku} {打电话:menelepon}.'),
         '给 harus sebelum penerima dan kata kerja.', '给 tidak ditaruh sesudah penerima.', '给 + 我 berarti “kepadaku”, mengubah arti kalimat. ' + E('你 给 我 打电话 吧 。', '{你:Kamu} {给:kepada} {我:aku} {打电话:menelepon} {吧:ya}.')],
        'Pola 给 + orang + 打电话: penerima di depan kata kerja.'))
    q.append(mq('“Tolong tunggu sebentar.”', G(S('请 等 一下'), S('请 一下 等'), S('等 请 一下'), S('一下 请 等')), 0,
        ['Benar. 请 + kata kerja + 一下 (melunakkan permintaan). ' + E('请 看 一下 。', '{请:Tolong} {看:lihat} {一下:sebentar}.'),
         '一下 harus sesudah kata kerja. ' + E('我 想 问 你 一下 。', '{我:Aku} {想:ingin} {问:bertanya pada} {你:kamu} {一下:sebentar}.'),
         '请 harus di depan.', '请 tidak ditaruh sesudah kata kerja.'],
        '请 + kata kerja + 一下: sopan dan singkat. 一下 yí xià (一 sebelum nada 4).'))
    q.append(mq('“Kami semua adalah pelajar.”', G(S('我们 都 是 学生'), S('我们 是 都 学生'), S('都 我们 是 学生'), S('我们 是 学生 都')), 0,
        ['Benar. 都 sesudah subjek, sebelum kata kerja. ' + E('他们 都 是 老师 。', '{他们:Mereka} {都:semua} {是:adalah} {老师:guru}.'),
         '都 tidak boleh sesudah 是. ' + E('我们 都 去 。', '{我们:Kami} {都:semua} {去:pergi}.'),
         '都 tidak ditaruh sebelum subjek.', '都 tidak ditaruh di akhir kalimat.'],
        '们 menandai jamak orang; 都 = semua, selalu sebelum kata kerja (atau 是).'))
    q.append(mq('“Naik pesawat memakan waktu empat jam.”', G(S('坐 飞机 要 四 个 小时'), S('坐 飞机 四 个 小时 要'), S('要 坐 飞机 四 个 小时'), S('坐 要 飞机 四 个 小时')), 0,
        ['Benar. 要 + lama waktu (angka + 个 + 小时). ' + E('坐 火车 要 三 个 小时 。', '{坐:Naik} {火车:kereta api} {要:memakan} {三:tiga} {个:} {小时:jam}.'),
         '要 harus sebelum lama waktu.', '要 di awal kalimat mengubah arti menjadi “ingin naik pesawat”.', '坐 harus langsung diikuti kendaraan.'],
        'Lama waktu: 要 + angka + 个小时 / 分钟. Jam tertentu: angka + 点.'))
    mcq = dict(t='mcq', title='Pilihan ganda: pola grammar minggu ini (soal baru)', instr='Pola dari Senin sampai Jumat: 有点儿 dan 一点儿, 不 dan 没(有), 这些/那些, 的 + 在, kata waktu sebelum kata kerja, 开车/坐 + 去, 给 + orang + 打电话, 请 + 一下, 们/都, serta lama waktu dengan 要. Opsi sudah diacak.', qs=q)

    def add(q, ans, show, e, hint, tip): return dict(q=q, ans=ans, show=show, e=kw(e), hint=hint, tip=tip)
    fills = [
        add('我昨天___去学校。 (tidak, lampau)', ['mei', '没'], 'méi (没)', '没 + kata kerja = tidak terjadi. ' + E('他 昨天 没 来 。', '{他:Dia} {昨天:kemarin} {没:tidak} {来:datang}.'), 'tidak (lampau); hanzi atau pinyin', '没 méi (nada 2); bedakan dari 不 bù.'),
        add('爸爸___车去上班。 (mengemudi)', ['kai', '开'], 'kāi (开)', '开车 = mengemudi. ' + E('爸爸 开车 去 上班 。', '{爸爸:Ayah} {开车:mengemudi} {去:pergi} {上班:bekerja}.'), 'mengemudi; hanzi atau pinyin', '开 kāi (nada 1): 开车, 开 (berangkat).'),
        add('我___朋友打电话。 (kepada)', ['gei', '给'], 'gěi (给)', '给 + orang + 打电话. ' + E('我 给 妈妈 打电话 。', '{我:Aku} {给:kepada} {妈妈:ibu} {打电话:menelepon}.'), 'kepada; hanzi atau pinyin', '给 gěi (nada 3), di depan penerima.'),
        add('我们___是学生。 (semua)', ['dou', '都'], 'dōu (都)', '都 sebelum kata kerja. ' + E('我们 都 去 医院 。', '{我们:Kami} {都:semua} {去:pergi ke} {医院:rumah sakit}.'), 'semua; hanzi atau pinyin', '都 dōu (nada 1).'),
        add('我有点儿___。 (dingin)', ['leng', '冷'], 'lěng (冷)', '有点儿 + sifat = agak. ' + E('我 有点儿 冷 。', '{我:Aku} {有点儿:agak} {冷:dingin}.'), 'dingin; hanzi atau pinyin', '冷 lěng (nada 3); 有点儿 yǒu diǎnr diucapkan yóu diǎnr.'),
    ]
    fill = dict(t='fill', title='Isian: grammar', instr='Ketik hanzi atau pinyin tanpa nada, lalu Periksa.', qs=fills)
    return [mcq, fill]
