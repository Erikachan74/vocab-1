# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from en_lib import *
from en1225_l42_data import STORIES, DIALOGS
ROOT = '/home/claude/clone-C'
OUT = ROOT + '/listening-42/2026-12/audio/'
ONLY = set(os.environ.get('ONLY','').split())
VOICE = {'f': 'af_heart', 'm': 'am_adam'}
def story(s):
    v = s['voice']
    def read():
        p = []
        for para, _ in s['paras']:
            for sent in sentences(para):
                p += [E(sent, v), sil(0.45)]
            p.append(sil(0.8))
        return p
    parts = [E(s['intro']), sil(1.5)] + read() + [sil(2.5), E('Now listen again.'), sil(1.5)] + read() + [sil(1.5), E('That is the end of ' + s['id'].replace('s', 'story ').replace('story 1', 'story one').replace('story 2', 'story two').replace('story 3', 'story three') + '.')]
    save(parts, OUT + 'l42-en-%s.mp3' % s['id'])
def dialog(d, perm):
    def read():
        p = []
        for sp, t, _ in d['lines']:
            p += [E(t, VOICE[sp]), sil(0.9)]
        return p
    q = d['q']
    opts = q['_o'] if '_o' in q else q['o']
    parts = [E(d['intro']), sil(1.2)] + read() + [sil(2), E('Now listen again.'), sil(1.2)] + read() + [sil(1.8), E('Question. ' + q['q']), sil(0.8)]
    for L, o in zip('ABCD', opts):
        parts += [E(L + '. ' + o), sil(0.7)]
    parts += [sil(5), E('That is the end of the dialogue.')]
    save(parts, OUT + 'l42-en-%s.mp3' % d['id'])
def check():
    bad = 0
    items = []
    for s in STORIES:
        for para, _ in s['paras']:
            for sent in sentences(para): items.append((sent, s['voice']))
    for d in DIALOGS:
        for sp, t, _ in d['lines']: items.append((t, VOICE[sp]))
    for t, v in items:
        r = asr(E(t, v)); k = ratio(t, r)
        flag = '' if k >= .85 else '  <<< PERIKSA'
        if flag: bad += 1
        print('%.2f %s -> %s%s' % (k, t[:70], r[:70], flag), flush=True)
    print('bermasalah:', bad)
if __name__ == '__main__':
    for a in sys.argv[1:]:
        if a == 'stories':
            for s in STORIES:
                if not ONLY or s['id'] in ONLY: story(s)
        elif a == 'dialogs':
            for d in DIALOGS:
                if not ONLY or d['id'] in ONLY: dialog(d, None)
        else: globals()[a]()
