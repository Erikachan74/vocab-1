# -*- coding: utf-8 -*-
"""Audio klip Listening 42 bagian C: hanya klip (10-15 detik), tanpa pertanyaan. Pakai: python3 en1207_l14_c_audio.py audio|check"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from en_lib import *
from en1225_l42_data import CLIPS
ROOT = '/home/claude/clone-C'
OUT = ROOT + '/listening-42/2026-12/audio/'
VOICE = {'f': 'af_heart', 'm': 'am_adam'}
def audio():
    for c in CLIPS:
        p = []
        for sp, t, _ in c['lines']: p += [E(t, VOICE[sp]), sil(1.0 if c['id'] == 'c4' else 0.6)]
        save(p[:-1], OUT + 'l42-en-%s.mp3' % c['id'])
def check():
    bad = 0
    for c in CLIPS:
        for sp, t, _ in c['lines']:
            r = asr(E(t, VOICE[sp])); k = ratio(t, r)
            print('%.2f %s -> %s%s' % (k, t[:60], r[:60], '' if k >= .85 else '  <<< PERIKSA'), flush=True)
            bad += k < .85
    print('bermasalah:', bad)
if __name__ == '__main__':
    for a in sys.argv[1:]: globals()[a]()
