"""Evaluasi Fase 1 (review-19): soal baru yang ditulis sendiri: Listening minggu 28-31 Des, Writing, dan Kalimat Vocab."""
from zh0101_lib import *

zhlib.LEX.update({'很多': 'hěn duō', '打开': 'dǎ kāi', '件': 'jiàn', '衣服': 'yī fu', '电影院': 'diàn yǐng yuàn', '那': 'nà', '去': 'qù', '大卫': 'dà wèi', '小红': 'xiǎo hóng',
                  '小明': 'xiǎo míng', '三月': 'sān yuè', '一月': 'yī yuè', '电话': 'diàn huà', '打电话': 'dǎ diàn huà', '想你': 'xiǎng nǐ', '会': 'huì', '经常': 'jīng cháng'})
COPY = []   # (sumber relatif root, tujuan di audio/)

LA = {
    'l49s1': ('Kamis 31 Des · Listening 49, Cerita 1 (dari sekolah ke kantor)', 'listening-49/2026-12/audio/l49-zh-s1.mp3', '../../listening-49/2026-12/listening-49_kamis_31_12_2026.html'),
    'l49s2': ('Kamis 31 Des · Listening 49, Cerita 2 (rencana ke Tiongkok)', 'listening-49/2026-12/audio/l49-zh-s2.mp3', '../../listening-49/2026-12/listening-49_kamis_31_12_2026.html'),
}


def aud(k):
    lab, src, page = LA[k]
    dst = 'r19-' + os.path.basename(src)
    COPY.append((src, dst))
    return ('<span style="display:block;margin:0 0 10px"><b lang="id">%s</b><audio controls preload="metadata" src="audio/%s" style="display:block;width:100%%;margin:6px 0 2px"></audio>'
            '<a class="dl" href="audio/%s" download>Unduh mp3</a> · <a href="%s">transkrip di kelas aslinya</a></span>') % (lab, dst, dst, page)


def listening_w5():
    qs = []
    q = mq('<span style="display:block">%s<span lang="id">Apa yang Xiao Hong lakukan tahun ini (dibandingkan tahun lalu)?</span></span>' % aud('l49s1'),
           G(S('在 公司 工作'), S('在 学校 学习'), S('在 医院 工作'), S('在 家 休息')), 0,
           ['Benar (tersurat). “去年我在学校学习，今年我在公司工作”: tahun lalu belajar, tahun ini bekerja di perusahaan. ' + E('今年 我 在 公司 工作 。', '{今年:Tahun ini} {我:aku} {在:di} {公司:perusahaan} {工作:bekerja}.'),
            '在学校学习 adalah kegiatan Xiao Hong TAHUN LALU (去年), bukan tahun ini. ' + E('去年 我 在 学校 学习 。', '{去年:Tahun lalu} {我:aku} {在:di} {学校:sekolah} {学习:belajar}.'),
            'Rumah sakit tidak disebut di cerita; Xiao Hong bekerja di perusahaan. ' + E('我 妈妈 在 医院 工作 。', '{我:Ibuku} {妈妈:} {在:di} {医院:rumah sakit} {工作:bekerja}.'),
            'Xiao Hong justru berkata pekerjaannya sibuk dan ia tidak punya waktu istirahat. ' + E('我 想 在 家 休息 。', '{我:Aku} {想:ingin} {在:di} {家:rumah} {休息:istirahat}.')],
           'Waspadai kata waktu: 去年 (tahun lalu) dan 今年 (tahun ini) membalik jawabannya. Dengarkan kata waktu sebelum kegiatannya.')
    qs.append(q)
    q = mq('<span style="display:block">%s<span lang="id">Mengapa Xiao Ming berkata akan sering menelepon ayah dan ibunya?</span></span>' % aud('l49s2'),
           ['Karena ia tahu orang tuanya akan merindukannya dan ingin menenangkan mereka', 'Karena ia tidak punya teman di Tiongkok', 'Karena orang tuanya sedang sakit di rumah sakit', 'Karena ia lupa membeli tiket pesawat'], 0,
           ['Benar (tersirat). Orang tuanya berkata kami sangat merindukanmu; Xiao Ming menjawab akan sering menelepon. Ia tidak menyebut alasannya, tetapi jawabannya menenangkan mereka. ' + E('我 会 经常 打电话 。', '{我:Aku} {会:akan} {经常:sering} {打电话:menelepon}.'),
            'Cerita tidak menyebut teman di Tiongkok; alasan menelepon adalah rindu orang tua. ' + E('我 在 中国 有 一 个 朋友 。', '{我:Aku} {在:di} {中国:Tiongkok} {有:punya} {一:satu} {个:} {朋友:teman}.'),
            'Tidak ada orang yang sakit di cerita ini. ' + E('爸爸 生病 了 ， 在 医院 。', '{爸爸:Ayah} {生病:sakit} {了:}, {在:di} {医院:rumah sakit}.'),
            'Tiket pesawat memang akan dibeli bulan Januari, tetapi itu tidak berhubungan dengan alasan menelepon. ' + E('我 想 买 飞机 票 。', '{我:Aku} {想:ingin} {买:membeli} {飞机:pesawat} {票:tiket}.')],
           'Soal tersirat: hubungkan kalimat orang tua (“kami sangat merindukanmu”) dengan jawaban Xiao Ming (“aku akan sering menelepon”): jawaban itu menenangkan.')
    qs.append(q)
    return qs


# =================== WRITING
def writing():
    m = S('我 叫 小明 ， 今年 二十四 岁 。 我 在 公司 工作 ， 工作 很 忙 。 我 家 有 四 个 人 ， 我 喜欢 和 家人 一起 吃饭 。 我 喜欢 看 电影 ， 也 喜欢 听 歌 。 明年 我 想 去 中国 学习 汉语 。')
    tr = ('{我:Aku} {叫:bernama} {小明:Xiao Ming}, {今年:tahun ini} {二十四:dua puluh empat} {岁:tahun}. {我:Aku} {在:di} {公司:perusahaan} {工作:bekerja}, {工作:pekerjaan} {很:sangat} {忙:sibuk}. '
          '{我:Keluargaku} {家:} {有:ada} {四:empat} {个:} {人:orang}, {我:aku} {喜欢:suka} {和:bersama} {家人:keluarga} {一起:} {吃饭:makan}. {我:Aku} {喜欢:suka} {看:menonton} {电影:film}, {也:juga} {喜欢:suka} {听:mendengarkan} {歌:lagu}. '
          '{明年:Tahun depan} {我:aku} {想:ingin} {去:pergi ke} {中国:Tiongkok} {学习:belajar} {汉语:bahasa Mandarin}.')
    prompt = ('Perkenalkan dirimu dan rencanamu dalam 3 sampai 6 kalimat sederhana: (1) nama dan usia (我叫……，今年……岁), (2) bekerja atau belajar di mana (在……工作 / 学习), '
              '(3) keluarga atau teman (和家人 / 朋友一起……), (4) apa yang kamu suka (喜欢 + kata kerja: 看电影, 听歌, 踢足球), dan (5) rencana tahun depan (明年我想……). Akhiri tiap kalimat dengan 。！？')
    copy = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Evaluasi Fase 1 (Review 19), bagian Writing\nSoal: ' + prompt + '\n\nJawaban saya:\n{{ANSWER}}\n\n'
            'Tolong koreksi jawaban saya: tunjukkan setiap kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (isi, pola, kosakata, hanzi dan tanda baca), dan beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='writing', title='Writing: perkenalkan dirimu dan rencana tahun depan', level='HSK 1: 3 sampai 6 kalimat sederhana', prompt=prompt, placeholder='Contoh awal: 我叫小明，今年二十四岁。',
        checks=[dict(label='3 sampai 6 kalimat', kind='sent', min=3, max=6),
                dict(label='Menyebut nama atau usia (叫 / 岁)', kind='re', re='叫|岁'),
                dict(label='Menyebut tempat kerja atau belajar (在 / 工作 / 学习)', kind='re', re='在|工作|学习'),
                dict(label='Menyebut keluarga atau teman (家人 / 朋友 / 爸爸 / 妈妈)', kind='re', re='家人|朋友|爸爸|妈妈|哥哥|姐姐|弟弟|妹妹|家'),
                dict(label='Menyebut hal yang disukai (喜欢 / 爱)', kind='re', re='喜欢|爱'),
                dict(label='Menyebut rencana (明年 / 想 / 要)', kind='re', re='明年|想|要'),
                dict(label='Berakhir dengan tanda baca (。！？)', kind='end')],
        model=m.glyph() + '<br><span class="ir" lang="id">' + m.tr(tr) + '</span><br><span class="ir">' + m.py + '</span>',
        rubric=['Isi (2 poin): nama dan usia, tempat kerja atau belajar, keluarga atau teman, hal yang disukai, dan rencana tahun depan.',
                'Pola (2 poin): 我叫……; 今年……岁; 在 + tempat + 工作; 和……一起 + kata kerja; 喜欢 + kata kerja; 明年 + 想 + kata kerja.',
                'Kosakata dan hanzi (1 poin): kata dari seluruh Fase 1, tanda baca 。！？ di akhir kalimat.'],
        copy=copy)


KAL = [
 dict(hz='认识', py='rèn shi', ar='mengenal; berkenalan', cls='kata kerja', ctx='Katakan tahun ini kamu berkenalan dengan banyak teman baru.', re='认识', minc=8,
      model=S('今年 我 认识 了 很多 新 朋友 。'), tr='{今年:Tahun ini} {我:aku} {认识:berkenalan dengan} {了:} {很多:banyak} {新:} {朋友:teman baru}.',
      note='认识 + orang; 了 sesudah 认识 menandai perkenalan yang sudah terjadi; 很多 + benda = banyak.', err='我 认识 了 朋友 新 很多 (kata sifat 新 sebelum benda: 很多新朋友).'),
 dict(hz='电影', py='diàn yǐng', ar='film', cls='kata benda', ctx='Katakan kamu suka menonton film di bioskop bersama teman.', re='电影', minc=8,
      model=S('我 喜欢 和 朋友 去 电影院 看 电影 。'), tr='{我:Aku} {喜欢:suka} {和:bersama} {朋友:teman} {去:pergi ke} {电影院:bioskop} {看:menonton} {电影:film}.',
      note='看电影 = menonton film; 和 + teman + 去 + tempat + kata kerja (pola 连动句: pergi ke tempat untuk melakukan sesuatu).', err='我 喜欢 看 去 电影院 电影 (urutan: 去 + tempat, baru 看电影).'),
 dict(hz='便宜', py='pián yi', ar='murah', cls='kata sifat', ctx='Katakan baju di toko itu murah.', re='便宜', minc=7,
      model=S('那 件 衣服 很 便宜 。'), tr='{那:Baju itu} {件:} {衣服:} {很:sangat} {便宜:murah}.',
      note='便宜 kata sifat: pakai 很 dan tanpa 是; penggolong baju adalah 件.', err='那 件 衣服 是 便宜 (kata sifat tidak memakai 是: 那件衣服很便宜).'),
 dict(hz='明年', py='míng nián', ar='tahun depan', cls='kata waktu', ctx='Katakan tahun depan kamu ingin pergi ke Tiongkok belajar bahasa Mandarin.', re='明年', minc=8,
      model=S('明年 我 想 去 中国 学习 汉语 。'), tr='{明年:Tahun depan} {我:aku} {想:ingin} {去:pergi ke} {中国:Tiongkok} {学习:belajar} {汉语:bahasa Mandarin}.',
      note='Kata waktu (明年) di depan kalimat atau sesudah subjek, sebelum kata kerja; 想 + 去 + tempat + kata kerja.', err='我 学习 汉语 想 去 中国 明年 (kata waktu di depan, 想 sebelum 去).'),
 dict(hz='帮', py='bāng', ar='membantu', cls='kata kerja', ctx='Minta temanmu membantu membuka komputer.', re='帮', minc=7,
      model=S('请 你 帮 我 打开 电脑 。'), tr='{请:Tolong} {你:kamu} {帮:bantu} {我:aku} {打开:membuka} {电脑:komputer}.',
      note='请 + orang + 帮 + penerima + kata kerja: 帮我 = membantu aku; kalimat permintaan sopan.', err='请 你 我 帮 打开 电脑 (帮 sebelum 我: 帮我打开电脑).'),
]


def kalimat(allowed):
    items = []
    for k in KAL:
        wh = word(k['hz'], k['py']).glyph()
        trh = k['model'].tr(k['tr'])
        items.append(dict(hz=k['hz'], wh=wh + ' <span class="hw w%d"><b>%s</b></span> · <span lang="id">%s</span> <span class="ir" lang="id">(%s)</span>' % (word(k['hz']).toks[0]['col'], disp(k['py']), k['ar'], k['cls']),
                          ctx=k['ctx'], re=k['re'], minc=k['minc'],
                          model=k['model'].glyph() + '<br><span class="ir">%s</span><br><span class="ir" lang="id">%s</span>' % (k['model'].py, trh),
                          note=k['note'], err=k['err'], plain='%s (%s, %s)' % (k['hz'], disp(k['py']), k['ar'])))
    head = ('Tingkat: HSK 1 (Mandarin, Fase 1)\nKelas: Evaluasi Fase 1 (Review 19), kata dari seluruh Fase 1 (30 Nov sampai 31 Des 2026)\n'
            'Latihan: buat SATU kalimat HSK 1 dalam bahasa Mandarin untuk tiap kata vocab di bawah.\n')
    tail = ('\nTolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya, tuliskan versi perbaikannya (hanzi plus pinyin), beri skor per kriteria (kata target dipakai dengan tepat, pola/urutan kata, kosakata HSK 1, hanzi dan tanda baca), '
            'lalu beri 3 catatan prioritas untuk latihan berikutnya.')
    return dict(t='kalimat', title='Buat kalimat dari vocab Fase 1', level='HSK 1: 5 kalimat, satu kata per soal',
                intro='Tulis SATU kalimat bahasa Mandarin yang memakai kata target di tiap soal. Boleh juga memakai pola grammar yang pernah diajarkan. Cek mandiri hanya berupa centang per kriteria karena kalimat bebas tidak bisa dinilai benar/salah mutlak; hasil lengkapnya dikoreksi Claude lewat tombol salin di bawah. Skor evaluasi tidak dihitung dari bagian ini.',
                items=items, allowed=allowed, copy_head=head, copy_tail=tail)
