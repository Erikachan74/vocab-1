# -*- coding: utf-8 -*-
import sys, os, html
sys.path.insert(0, os.path.dirname(__file__))
from en1228_page import *
from en1228_vocab_data import W, FORMAL, PAIRS, FITUR, PRON_MCQ
from en1228_vocab_q import MCQ, FILL
e = html.escape
ROOT = '/home/claude/vocab-1'
OUT = ROOT + '/vocab-43/2026-12/vocab-43_senin_28_12_2026.html'
SHELL = ROOT + '/vocab-11/2026-12/vocab-11_jumat_4_12_2026.html'

def place(qs, targets):
    for q, t in zip(qs, targets):
        a = q['ans']
        if a != t:
            q['opts'][a], q['opts'][t] = q['opts'][t], q['opts'][a]
            q['why'][a], q['why'][t] = q['why'][t], q['why'][a]
            q['ans'] = t
place(MCQ, [2,0,3,1,2,0,1,3,0,2,1])

def kartu():
    h = ('<h3 lang="id">15 kata tema “Digital Privacy, Data, and Cybersecurity”</h3><p class="instr" lang="id">Tema sama dengan Listening 44 dan Grammar+Writing 43 hari ini. Level B2 ke atas: ancaman dan keamanan (breach, phishing, identity theft, vulnerable, safeguard), data dan privasi (encryption, authentication, consent, surveillance, anonymous, invasion of privacy), serta phrasal verb dan idiom (opt out, sign up for, keep track of, red flag). IPA memakai aksen Amerika.</p><div class="vcs">')
    for w, ipa, m, pos, ex, tr, note in W:
        h += ('<div class="vc"><div class="vh">%s</div><div class="vb"><p><b>%s</b> · <span lang="id">%s</span> <span class="ir" lang="id">(%s)</span></p>'
              '<p class="exl2">%s<br><span class="ir tr" lang="id">%s</span></p></div></div>') % (e(w), e(ipa), e(m), e(pos), e(ex), e(tr))
    h += '</div>'
    f = '<h3 lang="id">Formal dan sehari-hari</h3><div class="vcs">'
    for fe, ft, se, st in FORMAL:
        f += ('<div class="vc2"><p><span class="pill" lang="id">Formal</span><br>%s<br><span class="ir tr" lang="id">Resmi: %s</span></p>'
              '<p><span class="pill" lang="id">Sehari-hari</span><br>%s<br><span class="ir tr" lang="id">Santai: %s</span></p></div>') % (e(fe), e(ft), e(se), e(st))
    f += '</div>'
    return [dict(t='html', html=h), dict(t='html', html=f)]

def pron_items():
    items = [dict(w='Semua kata berurutan', m='listen and repeat penuh', n='Satu file: tiap kata diikuti jeda untuk menirukan.', a='audio/vocab-43-semua.mp3')]
    for i, (w, ipa, m, pos, ex, tr, note) in enumerate(W, 1):
        items.append(dict(w='<b>%s</b> %s' % (e(w), e(ipa)), m=m, rd=[[w, ipa, m]], n=note, a='audio/vocab-43-w%02d.mp3' % i))
    return items

def fitur_table():
    h = '<h3 lang="id">Bunyi dan tekanan yang perlu dijaga</h3><p class="instr" lang="id">Tiap baris punya audio contoh cara ngomongnya: dengarkan, lalu tirukan saat jeda.</p><div class="tw"><table><thead><tr><th>Fitur</th><th>Contoh hari ini</th><th>Catatan</th></tr></thead><tbody>'
    for i, (f, ex, note, nar, words, contrast) in enumerate(FITUR, 1):
        h += '<tr><td>%s</td><td>%s</td><td lang="id">%s<br><audio controls preload="metadata" src="audio/vocab-43-fitur%d.mp3" style="width:100%%;margin-top:6px"></audio></td></tr>' % (e(f), e(ex), e(note), i)
    h += '</tbody></table></div><p class="instr" lang="id">Pasangan yang sering tertukar hari ini: breach/beach, consent/consensus, anonymous/unanimous, encrypt/decrypt. Latihan ada di bawah.</p>'
    return h

def pairs_items():
    its = []
    for i, (t, m, rd, n, aw) in enumerate(PAIRS, 1):
        its.append(dict(w='<b>%s</b>' % e(t), m=m, rd=[list(x) for x in rd], n=n, a='audio/vocab-43-pair%d.mp3' % i))
    return its

def build():
    data = {'tabs': []}
    data['tabs'].append(dict(id='kartu', label='1 · Kartu', blocks=kartu()))
    data['tabs'].append(dict(id='pilihan', label='2 · Pilihan ganda', blocks=[dict(t='mcq', title='Pilihan ganda: kosakata B2', instr='Pilih satu jawaban. Pembahasan muncul setelah menjawab.',
        qs=[dict(q=q['q'], opts=q['opts'], ans=q['ans'], why=q['why'], tip=q['tip']) for q in MCQ])]))
    data['tabs'].append(dict(id='isian', label='3 · Isian', blocks=[dict(t='fill', title='Isian', instr='Ketik jawaban lalu tekan Periksa. Huruf besar/kecil tidak berpengaruh. Soal bertanda kata dalam huruf kapital adalah word formation: ubah bentuk kata itu.', qs=FILL)]))
    place(PRON_MCQ, [2,0,1,3,0,2])
    data['tabs'].append(dict(id='lafal', label='4 · Pronunciation', blocks=[
        dict(t='html', html=fitur_table()),
        dict(t='pron', title='Listen and repeat: 15 kata', instr='Setiap audio: kata, jeda 2 detik, kata lagi, jeda 2 detik. Tirukan keras-keras.', items=pron_items()),
        dict(t='pron', title='Pasangan bunyi dan tekanan', instr='Dengarkan perbedaannya, lalu tirukan.', items=pairs_items(), check=[
            'Saya mengucap tekanan encryption di -CRYP- dan authentication di -CA-.',
            'Saya membedakan breach (ada /r/) dan beach, serta consent dan consensus.',
            'Saya membedakan anonymous (tekanan di -NON-) dan unanimous (tekanan di -NAN-).',
            'Saya mengucap th pada authentication dan theft sebagai /θ/, bukan /t/.',
            'Saya mengucap bunyi /ʒ/ pada invasion dan /ʃ/ pada phishing.',
            'Saya menyambung opt out, sign up for, dan keep track of dengan lancar.',
            'Saya bisa mengucap seluruh daftar 15 kata tanpa melihat teks.']),
        dict(t='mcq', title='Pilihan ganda: pronunciation', instr='Pilih satu jawaban.', qs=[dict(q=q['q'], opts=q['opts'], ans=q['ans'], why=q['why'], tip=q['tip']) for q in PRON_MCQ])]))
    shell_page(SHELL, OUT, 'Vocab 43 · Inggris B2 · Digital Privacy, Data, and Cybersecurity',
      'Vocab 43: Inggris B2 · Digital Privacy, Data, and Cybersecurity',
      'Fase 1, Senin 28 Desember 2026. 15 kata dan ungkapan tema privasi digital, data pribadi, dan keamanan siber (sama dengan Listening 44 dan Grammar+Writing 43), pilihan ganda, isian, dan bagian Pronunciation dengan IPA, tekanan kata, dan audio “listen and repeat”.',
      ['Mulai dari tab Kartu: kata, IPA, arti, dan contoh. Tombol Terjemahan On/Off menyembunyikan terjemahan Indonesia.',
       'Kerjakan Pilihan ganda dan Isian. Setiap jawaban salah dibahas: kenapa salah, jawaban benar, contoh, dan tip.',
       'Buka tab Pronunciation: putar audio (tiap baris tabel punya audio sendiri), tirukan, lalu centang daftar periksa. Daftar itu penilaian mandiri, bukan penilaian suara otomatis.'],
      'Sumber/acuan: CEFR B2 sampai C1 (Cambridge English Profile, topik technology, privacy, dan security), Cambridge Dictionary untuk IPA (aksen Amerika). Audio: Kokoro TTS, suara bawaan af_heart (Inggris Amerika); kata tunggal lewat kalimat pembawa lalu dipotong. Kelas dibuat dengan bantuan Claude.', data)
if __name__ == '__main__':
    build(); patch_pron(OUT)
