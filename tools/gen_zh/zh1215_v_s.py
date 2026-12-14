"""Leksikon Vocab-24 Mandarin (Selasa 15 Des 2026): Di Rumah: Kamar dan Barang (HSK 1). Dasar = zh1215_gw_s (LEX + warna tetap sama dengan Grammar+Writing-24)."""
import zhlib
from zhlib import Sent
import zh1215_gw_s  # LEX dasar + FIX tema hari ini
from zh1209_s import disp

zhlib.LEX.update({'东西': 'dōng xi', '北京': 'běi jīng', '本': 'běn', '个': 'ge', '很小': 'hěn xiǎo'})
S = Sent
