"""Leksikon Vocab-36 Mandarin (Rabu 23 Des 2026): Ulang Tahun, Hadiah, dan Hari Raya (HSK 1; beberapa kata HSK 2 ditandai baru). Dasar = zh1214_s (LEX umum); warna tetap (FIX) untuk tema hari ini."""
import zhlib
from zhlib import Sent
import zh1214_s  # LEX dasar
from zh1209_s import disp

zhlib.LEX.update({'生日': 'shēng rì', '快乐': 'kuài lè', '过': 'guò', '送': 'sòng', '花': 'huā', '过年': 'guò nián', '面条儿': 'miàn tiáo r', '话': 'huà', '这些': 'zhè xiē', '国': 'guó', '明年': 'míng nián',
                  '这': 'zhè', '太': 'tài', '贵': 'guì', '不是': 'bú shì', '哪': 'nǎ', '人': 'rén', '书': 'shū', '本': 'běn', '一': 'yī'})
zhlib.FIX.clear()
# warna tetap per kata kunci (kata dalam satu kalimat dibuat berbeda)
zhlib.FIX.update({'生日': 1, '快乐': 2, '过': 3, '送': 4, '花': 5, '过年': 6, '日': 7, '说': 1, '女朋友': 2, '男朋友': 3, '面条儿': 4, '不客气': 5, '下': 6, '大': 7, '再': 1,
                  '买': 2, '给': 3, '谢谢': 4, '喜欢': 5})
S = Sent
