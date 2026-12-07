# -*- coding: utf-8 -*-
import sys, os, html
sys.path.insert(0, os.path.dirname(__file__))
from en_page import *
import en1207_gw_data as G
import en1207_gw_q as Q
import en_email as EM
OUT = ROOT + '/grammar-writing-13/2026-12/grammar-writing-13_senin_7_12_2026.html'
SHELL = ROOT + '/grammar-writing-11/2026-12/grammar-writing-11_jumat_4_12_2026.html'
def place(qs, targets):
    for q, t in zip(qs, targets):
        a = q['ans']
        if a != t:
            q['opts'][a], q['opts'][t] = q['opts'][t], q['opts'][a]
            q['why'][a], q['why'][t] = q['why'][t], q['why'][a]
            q['ans'] = t
def mq(qs): return [dict(q=q['q'], opts=q['opts'], ans=q['ans'], why=q['why'], tip=q['tip']) for q in qs]
def build():
    place(G.CLOZE_QS, [1,3,0,2,1,3,2,0]); place(Q.MCQ, [1,0,2,3,1,2,0,3,1,3])
    W = Q.WRITING
    copy = ('Level: B2 (Inggris, Fase 1)\nKelas: Grammar+Writing 13, Senin 7 Desember 2026\nSoal: %s\n\nMy answer:\n{{ANSWER}}\n\n'
            'Tolong koreksi tulisan saya: taksir sebagai rentang plus level CEFR, beri skor per kriteria (content, communicative achievement, organisation, language), tunjukkan 3 sampai 5 perbaikan dalam bentuk “kalimat saya → kalimat lebih baik” dengan alasan dalam bahasa Indonesia santai, lalu beri satu paragraf contoh satu level di atasnya.') % W['prompt']
    data = {'tabs': [
      dict(id='pola', label='1 · Pola', blocks=[dict(t='html', html=G.POLA1), dict(t='html', html=G.POLA2), dict(t='html', html=G.POLA3)]),
      dict(id='latihan', label='2 · Latihan', blocks=[
        dict(t='html', html='<h3 lang="id">Multiple-choice cloze: Is “green” really greener?</h3><p class="instr" lang="id">Baca teks (%d kata), lalu pilih opsi terbaik untuk tiap celah 1 sampai 8 di bawah. Pola soal setara Cambridge B2 First, Part 1.</p><div class="summary" lang="en"><p>%s</p></div>' % (len(G.CLOZE_TEXT.split()), html.escape(G.CLOZE_TEXT))),
        dict(t='mcq', title='Multiple-choice cloze: gaps 1 sampai 8', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=mq(G.CLOZE_QS)),
        dict(t='mcq', title='Pilihan ganda: inversion, cleft sentences, so/neither', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=mq(Q.MCQ)),
        dict(t='fill', title='Key word transformation dan open cloze', instr='Lengkapi bagian kosong (1 sampai 5 kata) supaya maknanya sama. Ketik jawaban lalu tekan Periksa; huruf besar/kecil tidak berpengaruh. Soal bertanda kata dalam huruf kapital adalah word formation atau key word.', qs=Q.FILL)]),
      dict(id='writing', label='3 · Writing', blocks=[dict(t='writing', title=W['title'], level=W['level'], prompt=W['prompt'], placeholder=W['placeholder'], checks=W['checks'], model=W['model'], rubric=W['rubric'], copy=copy)]),
    ]}
    def wcopy(W, lvl):
        return ('Level: %s (Inggris, section Email Writing)\nKelas: Grammar+Writing 13, Senin 7 Desember 2026\nSoal: %s\n\nMy answer:\n{{ANSWER}}\n\n'
                'Tolong koreksi email saya: taksir sebagai rentang plus level CEFR, beri skor per kriteria (content, communicative achievement, organisation, language), tunjukkan 3 sampai 5 perbaikan dalam bentuk “kalimat saya → kalimat lebih baik” dengan alasan dalam bahasa Indonesia santai, periksa juga subject line, salam, penutup, dan register (hindari kontraksi), lalu beri satu paragraf contoh satu level di atasnya.') % (lvl, W['prompt'])
    def wb(W, lvl): return dict(t='writing', title=W['title'], level=W['level'], prompt=W['prompt'], placeholder=W['placeholder'], checks=W['checks'], model=W['model'], rubric=W['rubric'], copy=wcopy(W, lvl))
    data['tabs'].append(dict(id='email', label='4 · Email', blocks=[dict(t='html', html=EM.STRUKTUR), dict(t='html', html=EM.TANGGA), dict(t='html', html=EM.FRASA),
        dict(t='mcq', title='Pilihan ganda: register dan frasa email akademik (B1 sampai C2)', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.', qs=mq(EM.MCQ)),
        wb(EM.W1, 'B1-B2'), wb(EM.W2, 'C1-C2')]))
    shell_page(SHELL, OUT, 'Grammar+Writing 13 · Inggris B2 · Inversion dan Cleft Sentences',
      'Grammar+Writing 13: Inggris B2 · Inversion for emphasis dan cleft sentences',
      'Fase 1, Senin 7 Desember 2026. Pola utama inversion for emphasis (Never have I…, Not only did…, Hardly had… when, Only when… did); pola pendukung cleft sentences (It was… that, What… is) dan so/neither + inversi; tema konsumsi berkelanjutan dan greenwashing, sama dengan Listening 14 dan Vocab 13. Latihan lalu tugas Writing 150 sampai 200 kata. Section baru: Email Writing (academic English, B1 sampai C2) di tab 4.',
      ['Baca tab Pola dulu. Ada bentuk Formal dan Sehari-hari.', 'Kerjakan Latihan: cloze, pilihan ganda, dan key word transformation (isian 1 sampai 5 kata). Jawaban salah dibahas lengkap.', 'Tulis di tab Writing, cek mandiri, lalu salin untuk dikoreksi Claude di Project khusus.', 'Tab 4 · Email: pelajari struktur dan frasa email akademik, kerjakan pilihan ganda, lalu tulis dua email (B1-B2 dan C1-C2).'],
      'Sumber/acuan: CEFR B2 sampai C1 (Cambridge English Profile; pola soal setara Cambridge B2 First: multiple-choice cloze, open cloze, dan key word transformation, soal orisinal). Grammar: inversion after negative adverbials, cleft sentences, so/neither + auxiliary. Tema sama dengan Listening 14 dan Vocab 13 hari ini. Kelas dibuat dengan bantuan Claude.', data)
if __name__ == '__main__': build()
