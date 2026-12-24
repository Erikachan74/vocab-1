# -*- coding: utf-8 -*-
import sys, os, html
sys.path.insert(0, os.path.dirname(__file__))
from en1225_page import *
import en1225_gw_data as G
import en1225_gw_q as Q
import en1225_email as EM
ROOT = '/home/claude/clone-D'
OUT = ROOT + '/grammar-writing-41/2026-12/grammar-writing-41_jumat_25_12_2026.html'
SHELL = ROOT + '/grammar-writing-13/2026-12/grammar-writing-13_senin_7_12_2026.html'
SENT_JS = open(os.path.join(os.path.dirname(__file__), 'en1225_sent5.js'), encoding='utf-8').read()
def place(qs, targets):
    for q, t in zip(qs, targets):
        a = q['ans']
        if a != t:
            q['opts'][a], q['opts'][t] = q['opts'][t], q['opts'][a]
            q['why'][a], q['why'][t] = q['why'][t], q['why'][a]
            q['ans'] = t
def mq(qs): return [dict(q=q['q'], opts=q['opts'], ans=q['ans'], why=q['why'], tip=q['tip']) for q in qs]
def build():
    place(G.CLOZE_QS, [2,0,3,1,3,2,1,0]); place(Q.MCQ, [1,3,0,2,3,1,0,2,1,3])
    for q in Q.MCQ:
        pass
    W = Q.WRITING
    copy = ('Level: B2 (Inggris, Fase 1)\nKelas: Grammar+Writing 41, Jumat 25 Desember 2026\nSoal: %s\n\nMy answer:\n{{ANSWER}}\n\n'
            'Tolong koreksi tulisan saya: taksir sebagai rentang plus level CEFR, beri skor per kriteria (content, communicative achievement, organisation, language), tunjukkan 3 sampai 5 perbaikan dalam bentuk “kalimat saya → kalimat lebih baik” dengan alasan dalam bahasa Indonesia santai, lalu beri satu paragraf contoh satu level di atasnya.') % W['prompt']
    def wcopy(W, lvl):
        return ('Level: %s (Inggris, section Email Writing)\nKelas: Grammar+Writing 41, Jumat 25 Desember 2026\nSoal: %s\n\nMy answer:\n{{ANSWER}}\n\n'
                'Tolong koreksi email saya: taksir sebagai rentang plus level CEFR, beri skor per kriteria (content, communicative achievement, organisation, language), tunjukkan 3 sampai 5 perbaikan dalam bentuk “kalimat saya → kalimat lebih baik” dengan alasan dalam bahasa Indonesia santai, periksa juga subject line, salam, penutup, dan register (hindari kontraksi), lalu beri satu paragraf contoh satu level di atasnya.') % (lvl, W['prompt'])
    def wb(W, lvl): return dict(t='writing', title=W['title'], level=W['level'], prompt=W['prompt'], placeholder=W['placeholder'], checks=W['checks'], model=W['model'], rubric=W['rubric'], copy=wcopy(W, lvl))
    sent = dict(t='sent5', title='5 soal: buat kalimat dari vocab hari ini (Vocab 41)', level='B2+ (Inggris): satu kalimat lengkap per soal, minimal 10 kata',
        instr='Pilih bebas isi kalimatmu sesuai konteks. Tulis SATU kalimat dalam bahasa Inggris yang memakai kata target; boleh juga memakai pola grammar hari ini (the + adjektiva, modal must / have to / needn’t / ought to / be supposed to, atau klausa nomina dengan whether / how / what). Centang otomatis hanya memeriksa hal yang bisa dihitung.',
        items=Q.SENT5,
        copy_head='Level: B2+ (Inggris, Fase 1)\nKelas: Grammar+Writing 41, Jumat 25 Desember 2026\nBagian: 5 kalimat dari vocab hari ini (Vocab 41, tema kesehatan masyarakat, kesehatan mental, dan akses layanan kesehatan)',
        copy_tail='Tolong koreksi tiap kalimat saya: tunjukkan kesalahan beserta alasannya dalam bahasa Indonesia santai, beri versi perbaikan, beri skor per kriteria (pemakaian kata target, grammar, kolokasi dan kewajaran, level B2+), lalu tulis 3 catatan prioritas untuk saya perbaiki.')
    data = {'tabs': [
      dict(id='pola', label='1 · Pola', blocks=[dict(t='html', html=G.POLA1), dict(t='html', html=G.POLA2), dict(t='html', html=G.POLA3)]),
      dict(id='latihan', label='2 · Latihan', blocks=[
        dict(t='html', html='<h3 lang="id">Multiple-choice cloze: A Flu Outbreak in a Small Town</h3><p class="instr" lang="id">Baca teks (%d kata), lalu pilih opsi terbaik untuk tiap celah 1 sampai 8 di bawah. Pola soal setara Cambridge B2 First, Part 1.</p><div class="summary" lang="en"><p>%s</p></div>' % (len(G.CLOZE_TEXT.split()), html.escape(G.CLOZE_TEXT))),
        dict(t='mcq', title='Multiple-choice cloze: gaps 1 sampai 8', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=mq(G.CLOZE_QS)),
        dict(t='mcq', title='Pilihan ganda: artikel, modal, dan klausa nomina', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=mq(Q.MCQ)),
        dict(t='html', html='<h3 lang="id">Open cloze: Mental Health and the Workplace</h3><p class="instr" lang="id">Baca teks (%d kata), lalu isi tiap celah 1 sampai 6 dengan SATU kata pada bagian isian berikutnya. Pola soal setara Cambridge B2 First, Part 2.</p><div class="summary" lang="en"><p>%s</p></div>' % (len(G.OPEN_TEXT.split()), html.escape(G.OPEN_TEXT))),
        dict(t='fill', title='Open cloze: gaps 1 sampai 6', instr='Isi dengan SATU kata. Ketik jawaban lalu tekan Periksa; huruf besar/kecil tidak berpengaruh.', qs=G.OPEN_QS),
        dict(t='fill', title='Key word transformation dan word formation', instr='Lengkapi bagian kosong (1 sampai 2 kata) supaya maknanya sama. Ketik jawaban lalu tekan Periksa; huruf besar/kecil tidak berpengaruh. Soal bertanda kata dalam huruf kapital adalah word formation atau key word.', qs=Q.FILL)]),
      dict(id='writing', label='3 · Writing', blocks=[dict(t='writing', title=W['title'], level=W['level'], prompt=W['prompt'], placeholder=W['placeholder'], checks=W['checks'], model=W['model'], rubric=W['rubric'], copy=copy)]),
      dict(id='email', label='4 · Email', blocks=[dict(t='html', html=EM.STRUKTUR), dict(t='html', html=EM.TANGGA), dict(t='html', html=EM.FRASA),
        dict(t='mcq', title='Pilihan ganda: register dan frasa email akademik (B1 sampai C2)', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=mq(EM.MCQ)),
        wb(EM.W1, 'B1-B2'), wb(EM.W2, 'C1-C2')]),
      dict(id='kalimat', label='5 · Kalimat Vocab', blocks=[sent]),
    ]}
    shell_page(SHELL, OUT, 'Grammar+Writing 41 · Inggris B2 · Artikel, Modal, dan Klausa Nomina',
      'Grammar+Writing 41: Inggris B2 · Artikel dan the + adjektiva, modal kewajiban dan saran, klausa nomina',
      'Fase 1, Jumat 25 Desember 2026. Pola utama artikel dan penentu (a / an / the / tanpa artikel, nomina tak terhitung, the + adjektiva untuk kelompok orang); pola pendukung modal kewajiban, larangan, dan saran (must, have to, mustn’t, don’t have to, needn’t, ought to, had better, be supposed to) dan klausa nomina serta pertanyaan tidak langsung (whether, if, wh- + urutan kata biasa); tema kesehatan masyarakat, kesehatan mental, dan akses layanan kesehatan, sama dengan Listening 42 dan Vocab 41. Latihan lalu tugas Writing 150 sampai 200 kata. Tab 4: Email Writing (academic English, B1 sampai C2). Tab 5: 5 soal membuat kalimat dari vocab hari ini.',
      ['Baca tab Pola dulu. Ada bentuk Formal dan Sehari-hari.', 'Kerjakan Latihan: multiple-choice cloze, open cloze, pilihan ganda, dan key word transformation. Jawaban salah dibahas lengkap.', 'Tulis di tab Writing, cek mandiri, lalu salin untuk dikoreksi Claude di Project khusus.', 'Tab 4 · Email: pelajari struktur dan frasa email akademik (perpanjangan tenggat ke pembimbing dan surat pengantar revisi ke editor jurnal), kerjakan pilihan ganda, lalu tulis dua email (B1-B2 dan C1-C2).', 'Tab 5 · Kalimat Vocab: tulis satu kalimat untuk tiap kata dari Vocab 41, lihat centang cek mandiri, lalu salin semuanya untuk dikoreksi Claude.'],
      'Sumber/acuan: CEFR B2 sampai C1 (Cambridge English Profile; pola soal setara Cambridge B2 First: multiple-choice cloze, open cloze, dan key word transformation, soal orisinal). Grammar: artikel dan the + adjektiva; modal kewajiban, larangan, dan saran; klausa nomina dan pertanyaan tidak langsung. Tema sama dengan Listening 42 dan Vocab 41 hari ini. Kelas dibuat dengan bantuan Claude.', data)
    s = open(OUT, encoding='utf-8').read()
    marker = 'var tabs=D.tabs;'
    assert marker in s and "else if(b.t==='writing')writing(card,b);" in s
    s = s.replace(marker, SENT_JS + marker, 1)
    s = s.replace("else if(b.t==='writing')writing(card,b);", "else if(b.t==='writing')writing(card,b);\n    else if(b.t==='sent5')sent5(card,b);", 1)
    open(OUT, 'w', encoding='utf-8').write(s)
    print('patched sent5')
if __name__ == '__main__': build()
