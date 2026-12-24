# -*- coding: utf-8 -*-
"""ASR SenseVoice pada mp3 klip Listening 42 (c1-c5): bandingkan dengan teks; ukur durasi. Pakai: python3 en1225_l42_asr_clips.py"""
import sys, os, subprocess
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from en_lib import asr, ratio
from en1225_l42_data import CLIPS
D = '/home/claude/clone-C/listening-42/2026-12/audio/'
for c in CLIPS:
    p = D + 'l42-en-%s.mp3' % c['id']
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', '24000', '-'], capture_output=True, check=True)
    a = np.frombuffer(r.stdout, dtype=np.float32)
    t = asr(a); exp = ' '.join(x for _, x, _ in c['lines']); k = ratio(exp, t)
    print(c['id'], 'durasi %.1f s' % (len(a) / 24000), 'ratio %.2f' % k, 'ok' if k >= .85 else 'PERIKSA', flush=True)
    if k < .85: print('  ASR:', t); print('  EXP:', exp)
