"""Leksikon bersama kelas Mandarin Senin 14 Des 2026: Kesehatan, ke dokter dan sakit (HSK 1). Dasar = LEX zh1211 (impor zh1211_l_lex dulu); warna tetap (FIX) untuk tema hari ini."""
import zhlib
from zhlib import Sent
import zh1211_l_lex  # LEX dasar + GLOSS (harus diimpor sebelum FIX di bawah)
from zh1209_s import disp

zhlib.LEX.update({'病': 'bìng', '话': 'huà'})
zhlib.FIX.clear()
zhlib.FIX.update({'医院': 1, '医生': 2, '生病': 3, '病': 3, '看病': 3, '休息': 4, '睡觉': 5, '没事': 6, '没关系': 6, '对不起': 7, '打电话': 2, '热': 1, '冷': 2})
S = Sent
