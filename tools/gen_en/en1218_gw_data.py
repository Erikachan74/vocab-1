# -*- coding: utf-8 -*-
"""Data Grammar+Writing 31 (Inggris B2+, Jumat 18 Des 2026): wishes dan hypothetical meaning (utama), relative clauses lanjut dan quantifiers + agreement (pendukung). Tema perumahan dan kehidupan kota."""
from html import escape as e

def ex(en, idn): return '<div class="exl"><div>%s</div><div class="gloss tr" lang="id">%s</div></div>' % (en, idn)
def art(head, mean, exs, note):
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head, mean, ''.join(ex(a, b) for a, b in exs), note)

POLA1 = ('<h3 lang="id">Pola utama: wishes dan hypothetical meaning (wish, if only, would rather, it’s (high) time, as if)</h3>'
 '<p class="instr" lang="id">Level B2 sampai C1. Tema sama dengan Listening 32 dan Vocab 31 hari ini: perumahan dan kehidupan kota. Semua pola di sini memakai <b>tense yang “mundur satu langkah”</b> untuk menyatakan sesuatu yang <b>tidak nyata atau tidak sesuai kenyataan sekarang</b>: bentuk lampau untuk situasi sekarang, past perfect untuk penyesalan masa lalu, dan <i>would</i> untuk keluhan atau harapan perubahan perilaku orang lain.</p>'
 '<div class="tw"><table><thead><tr><th>Pola</th><th>Contoh</th><th>Makna</th></tr></thead><tbody>'
 '<tr><td>wish / if only + past simple</td><td>I wish I lived closer to the station.</td><td lang="id">menyesali keadaan sekarang (kenyataannya tidak)</td></tr>'
 '<tr><td>wish / if only + past perfect</td><td>If only we had bought a flat ten years ago.</td><td lang="id">menyesali masa lalu</td></tr>'
 '<tr><td>wish + would</td><td>I wish the neighbours would turn the music down.</td><td lang="id">keluhan terhadap perilaku orang lain atau keadaan yang mengganggu</td></tr>'
 '<tr><td>would rather + V1 (satu subjek)</td><td>I would rather rent than take out a mortgage.</td><td lang="id">lebih suka, preferensi sendiri</td></tr>'
 '<tr><td>would rather + subjek baru + past</td><td>She would rather her landlord didn’t visit so often.</td><td lang="id">lebih suka orang lain bertindak berbeda</td></tr>'
 '<tr><td>it’s (high / about) time + past simple</td><td>It’s high time the council built more homes.</td><td lang="id">sudah waktunya (dan terlambat)</td></tr>'
 '<tr><td>as if / as though + past</td><td>He talks as if he owned the whole street.</td><td lang="id">seolah-olah (tidak benar)</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('wish dan if only: sekarang, masa lalu, dan keluhan',
  '<i>Wish / if only + past simple</i> menyatakan keinginan yang bertentangan dengan keadaan <b>sekarang</b> (<i>I wish I had a garden</i> = kenyataannya aku tidak punya). <i>Wish / if only + past perfect</i> menyesali <b>masa lalu</b> (<i>I wish I had saved earlier</i>). <i>Wish + would</i> dipakai untuk keluhan atau permintaan agar orang lain/keadaan berubah, dan <b>tidak dipakai untuk diri sendiri</b>: bukan <i>I wish I would …</i>. Untuk <i>be</i>, <i>were</i> boleh dipakai untuk semua subjek dalam bahasa formal: <i>I wish it were cheaper</i>; <i>was</i> lazim dalam percakapan.',
  [('I wish I could afford a flat in the city centre.', 'Andai aku mampu membeli flat di pusat kota.'), ('If only we had read the tenancy agreement more carefully before signing.', 'Andai saja kami membaca perjanjian sewa lebih teliti sebelum menandatangani.'), ('I wish the landlord would repair the heating before winter.', 'Semoga pemilik rumah mau memperbaiki pemanas sebelum musim dingin.')],
  'Formal: <i>I wish that the authorities were more transparent.</i> Sehari-hari: <i>If only I’d got that flat!</i> Jangan: <i>I wish I can afford it</i>; benar: <i>I wish I could afford it</i>. Jangan: <i>I wish I would move</i>; benar: <i>I wish I could move</i>.')
 + art('would rather, it’s time, dan as if',
  '<i>would rather + V1 (tanpa to)</i> untuk preferensi sendiri; bila subjeknya berbeda, kata kerja sesudahnya <b>lampau</b>: <i>I’d rather you paid me today</i>. <i>It’s (high / about) time + subjek + past simple</i> berarti hal itu sudah semestinya dilakukan, dan <i>high</i> menambah nada kritik. <i>As if / as though + past simple</i> untuk perbandingan yang tak nyata sekarang, dan <i>past perfect</i> untuk masa lalu: <i>He looked as if he had seen a ghost</i>. Bila keadaannya mungkin benar, bentuk <i>is/does</i> pun dipakai: <i>It looks as if it is going to rain</i>.',
  [('I would rather live in a small flat in the centre than in a big house in the suburbs.', 'Aku lebih suka tinggal di flat kecil di pusat kota daripada di rumah besar di pinggiran.'), ('It is high time the government invested in affordable housing.', 'Sudah waktunya pemerintah berinvestasi pada perumahan terjangkau.'), ('The street looks as if nobody had lived there for years.', 'Jalan itu tampak seolah-olah tak seorang pun tinggal di sana bertahun-tahun.')],
  'Formal: <i>It is high time that the authorities took action.</i> Sehari-hari: <i>I’d rather not.</i> Jangan: <i>It’s time the council builds</i>; benar: <i>It’s time the council built</i>. Jangan: <i>I would rather to rent</i>; benar: <i>I would rather rent</i>.')
 + art('suppose / supposing dan imagine: pengandaian cepat',
  '<i>Suppose / supposing + past simple</i> mengajak membayangkan sesuatu yang tak nyata: <i>Suppose you lost your job, how would you pay the rent?</i> <i>Imagine + past simple</i> sering diikuti klausa <i>would</i>. Dalam bahasa lisan, pola ini dipakai untuk menguji sebuah rencana atau argumen, dan di essay untuk memunculkan skenario.',
  [('Suppose rents doubled next year, what would you do?', 'Bayangkan sewa naik dua kali lipat tahun depan, apa yang akan kamu lakukan?'), ('Supposing the council had not demolished the old estate, would people still live there?', 'Seandainya pemerintah daerah tidak membongkar perumahan lama itu, apakah orang masih tinggal di sana?'), ('Imagine you could design your own neighbourhood from scratch.', 'Bayangkan kamu bisa merancang lingkunganmu sendiri dari nol.')],
  'Formal: <i>Were rents to double, many households would be forced to move.</i> Sehari-hari: <i>What if the rent goes up?</i> (what if + present untuk kemungkinan nyata). Jangan: <i>Suppose rents will double</i>; benar: <i>Suppose rents doubled</i>.')
 + '</div>')

POLA2 = ('<h3 lang="id">Pola pendukung 1: relative clauses lanjut (non-defining, whose, preposition + whom/which, sentence relative)</h3>'
 '<p class="instr" lang="id"><b>Defining</b> (tanpa koma) mengidentifikasi benda atau orang yang dimaksud; <b>non-defining</b> (dengan koma) hanya menambah keterangan dan tidak boleh memakai <i>that</i>. Setelah koma dipakai <b>who/whom/whose/which</b>. Di bahasa formal, preposisi bisa dipindah di depan: <i>the landlord to whom I paid the rent</i>.</p>'
 '<div class="tw"><table><thead><tr><th>Bentuk</th><th>Contoh</th><th>Catatan</th></tr></thead><tbody>'
 '<tr><td>whose + nomina</td><td>The tenants, whose flat was damaged, were rehoused.</td><td lang="id">kepemilikan; untuk orang dan benda</td></tr>'
 '<tr><td>non-defining which</td><td>The old station, which closed in 1990, is now a market.</td><td lang="id">tanda koma, tidak boleh that</td></tr>'
 '<tr><td>preposition + whom / which</td><td>The agency through which we found the flat charged a high fee.</td><td lang="id">formal; informal: the agency we found the flat through</td></tr>'
 '<tr><td>quantifier + of whom / which</td><td>Several tenants, most of whom were students, signed the petition.</td><td lang="id">many/some/most/none + of whom (orang) atau which (benda)</td></tr>'
 '<tr><td>sentence relative: , which</td><td>Rents have skyrocketed, which has left many families anxious.</td><td lang="id">which merujuk pada seluruh klausa sebelumnya</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('Non-defining dan whose',
  'Klausa non-defining diapit koma dan hanya memberi tambahan informasi; bila dihapus, kalimat utama tetap utuh. <i>That</i> dan <i>what</i> tidak dipakai di sini. <i>Whose</i> menggantikan <i>his/her/their/its</i> dan langsung diikuti nomina: <i>a neighbour whose dog barks all night</i>. Setelah <i>whose</i> tidak ada artikel tambahan.',
  [('My landlord, who lives in Spain, rarely visits the building.', 'Pemilik rumahku, yang tinggal di Spanyol, jarang mengunjungi gedung itu.'), ('The family, whose house was flooded last winter, has moved to the suburbs.', 'Keluarga itu, yang rumahnya kebanjiran musim dingin lalu, telah pindah ke pinggiran kota.'), ('The estate, which was built in the 1960s, is now partly derelict.', 'Kompleks perumahan itu, yang dibangun pada 1960-an, kini sebagian terbengkalai.')],
  'Formal: <i>The report, which was commissioned by the council, criticises the plan.</i> Sehari-hari: <i>My landlord, the one who lives abroad, never answers.</i> Jangan: <i>My flat, that is small, …</i>; benar: <i>My flat, which is small, …</i>. Jangan: <i>whose his</i>; benar: <i>whose</i>.')
 + art('Preposition + whom/which, quantifier + of whom/which, dan sentence relative',
  'Di bahasa formal, preposisi berada di depan <i>whom</i> (orang) atau <i>which</i> (benda): <i>the people with whom she shares the flat</i>. Di bahasa sehari-hari, preposisi digeser ke akhir: <i>the people she shares the flat with</i>, dan <i>who</i> menggantikan <i>whom</i>. Quantifier dipasang di depan <i>of whom / of which</i>: <i>many of whom, none of which</i>. <i>, which</i> sesudah klausa penuh memberi komentar pada seluruh kalimat itu.',
  [('The council, to which residents sent a petition, has not replied.', 'Pemerintah daerah, kepada siapa warga mengirim petisi, belum membalas.'), ('There are 300 homes in the block, a third of which are vacant.', 'Ada 300 rumah di blok itu, sepertiganya kosong.'), ('Rents have gone up by twenty per cent, which means that many students can no longer afford to stay.', 'Sewa naik dua puluh persen, yang berarti banyak mahasiswa tak lagi mampu bertahan.')],
  'Formal: <i>The tenants, several of whom had been evicted, protested.</i> Sehari-hari: <i>Loads of people left, which is a shame.</i> Jangan: <i>the people with who</i>; benar: <i>the people with whom</i>. Jangan: <i>which was a surprise</i> diganti <i>what was a surprise</i> setelah klausa; benar: <i>, which</i>.')
 + '</div>')

POLA3 = ('<h3 lang="id">Pola pendukung 2: quantifiers dan subject-verb agreement (a number of, the number of, each, either, neither)</h3>'
 '<p class="instr" lang="id">Kesalahan paling umum pada tulisan B2 adalah kata kerja yang tidak cocok dengan subjek. <b>A number of + nomina jamak</b> memakai kata kerja jamak; <b>the number of + nomina jamak</b> memakai kata kerja tunggal. Kata <i>each, every, either, neither</i> diikuti nomina tunggal dan kata kerja tunggal, sedangkan <i>the majority of / a proportion of</i> mengikuti nomina sesudah <i>of</i>.</p>'
 '<div class="tw"><table><thead><tr><th>Struktur</th><th>Contoh</th><th>Kata kerja</th></tr></thead><tbody>'
 '<tr><td>a number of + jamak</td><td>A number of residents have moved out.</td><td lang="id">jamak (have)</td></tr>'
 '<tr><td>the number of + jamak</td><td>The number of vacant homes is rising.</td><td lang="id">tunggal (is)</td></tr>'
 '<tr><td>each / every + tunggal</td><td>Each tenant has a separate key.</td><td lang="id">tunggal</td></tr>'
 '<tr><td>either / neither of + jamak</td><td>Neither of the flats was affordable.</td><td lang="id">tunggal (formal), jamak (informal)</td></tr>'
 '<tr><td>the majority / a proportion of + nomina</td><td>The majority of tenants are students.</td><td lang="id">menurut nomina setelah of</td></tr>'
 '<tr><td>a great deal of / a large amount of + tak hitung</td><td>A great deal of money has been spent on regeneration.</td><td lang="id">tunggal</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('A number of vs the number of',
  '<i>A number of</i> berarti “beberapa/sejumlah”, jadi nomina jamaknyalah yang menentukan kata kerja jamak. <i>The number of</i> membicarakan “jumlahnya”, yaitu satu hal yang diukur, sehingga kata kerja tunggal. Hal yang sama pada <i>a variety of</i> (jamak) vs <i>the variety of</i> (tunggal), <i>a couple of</i> (jamak).',
  [('A number of buildings in the old quarter have been left vacant.', 'Sejumlah bangunan di kawasan tua dibiarkan kosong.'), ('The number of people sleeping rough has risen sharply.', 'Jumlah orang yang tidur di jalanan naik tajam.'), ('A growing number of young adults are living with their parents.', 'Semakin banyak orang dewasa muda tinggal bersama orang tuanya.')],
  'Formal: <i>The number of applications has increased considerably.</i> Sehari-hari: <i>Loads of people are looking for flats.</i> Jangan: <i>The number of vacant homes are rising</i>; benar: <i>is rising</i>.')
 + art('Each, every, either, neither, dan the majority of',
  '<i>Each / every + nomina tunggal + kata kerja tunggal</i>. <i>Either / neither of + nomina jamak</i> secara formal memakai kata kerja tunggal (<i>Neither of the flats is cheap</i>), tetapi bentuk jamak sering muncul di lisan. <i>The majority of / a proportion of / a third of + nomina</i>: kata kerja cocok dengan nomina sesudah <i>of</i> (<i>The majority of the money was wasted</i>; <i>The majority of tenants are young</i>). <i>Neither … nor</i> mengikuti subjek yang lebih dekat: <i>Neither the landlord nor the tenants were told</i>.',
  [('Each flat in the building has its own balcony.', 'Setiap flat di gedung itu punya balkon sendiri.'), ('Neither of the two proposals is likely to reduce rents quickly.', 'Tak satu pun dari dua usulan itu mungkin menurunkan sewa dengan cepat.'), ('The majority of residents were against the plan, but a small minority was in favour.', 'Mayoritas penghuni menentang rencana itu, tetapi sebagian kecil mendukung.')],
  'Formal: <i>Every resident is entitled to a copy of the contract.</i> Sehari-hari: <i>Everyone’s got their own room.</i> Jangan: <i>Each of the tenants have</i>; benar: <i>Each of the tenants has</i>. Jangan: <i>a great deal of people</i>; benar: <i>a great number of people / a great deal of money</i>.')
 + '</div>')

CLOZE_TEXT = ("When Clara moved to the capital five years ago, she often wished she (1) ____ a bigger flat, but her budget was tight. The two-bedroom flat, (2) ____ roof leaks whenever it rains, belongs to a landlord who lives abroad. Clara would rather (3) ____ somewhere cheaper, but the number of affordable homes in the city (4) ____ falling every year, and it is high time the council (5) ____ something about it. Her neighbours, most of (6) ____ have lived in the street for decades, tell similar stories: rents have skyrocketed, (7) ____ has left the whole community anxious. A number of residents (8) ____ already moved out, priced out by landlords who prefer to rent to wealthier newcomers. Local officials admit that a large proportion of the homes in the old quarter stand vacant, and they promise that regeneration projects will bring better infrastructure and new amenities. Nobody doubts that the area needs investment, but many residents fear that it will benefit only those who can afford the higher prices.")
CLOZE_QS = [
 dict(q="Gap 1: “…she often wished she (1) ____ a bigger flat, but her budget was tight.”", opts=["had", "has", "would have", "will have"], ans=0,
  why=["Benar. wish + past simple untuk keinginan yang bertentangan dengan keadaan sekarang. Contoh: “I wish I had a garden.” = Andai aku punya taman.",
       "has adalah present simple dan tidak dipakai setelah wished. Contoh: “She wishes she had …”, bukan “she wishes she has …”.",
       "would have dipakai untuk masa lalu dengan pola “would have + V3”, bukan setelah wish tentang keadaan sekarang. Contoh: “She would have bought it if …”.",
       "will have tidak dipakai setelah wish. Contoh: “I wish I had more time.”"],
  tip="wish + past simple (sekarang), wish + past perfect (masa lalu), wish + would (keluhan)."),
 dict(q="Gap 2: “The two-bedroom flat, (2) ____ roof leaks whenever it rains, belongs to a landlord who lives abroad.”", opts=["whose", "which", "that", "its"], ans=0,
  why=["Benar. whose + nomina menggantikan kepemilikan (the flat’s roof). Contoh: “a man whose car was stolen” = seorang pria yang mobilnya dicuri.",
       "which roof leaks berarti “roof yang bocor”, bukan “atap milik flat itu”; maknanya lain dan tidak lazim. Contoh: “the flat, which is small, …”.",
       "that tidak dipakai setelah koma (non-defining), dan tidak menunjukkan kepemilikan. Contoh: “the flat that I rented”.",
       "its tidak menghubungkan dua klausa; kalimat menjadi dua klausa tanpa penghubung. Contoh: “The flat is old. Its roof leaks.”"],
  tip="whose + nomina = pemilik; setelah koma tidak ada that."),
 dict(q="Gap 3: “Clara would rather (3) ____ somewhere cheaper…”", opts=["live", "to live", "living", "lived"], ans=0,
  why=["Benar. would rather + V1 (tanpa to), satu subjek. Contoh: “I would rather stay at home.” = Aku lebih suka tinggal di rumah.",
       "would rather tidak memakai to. Contoh: “would prefer to live” memakai to, tetapi “would rather live” tidak.",
       "living tidak dipakai setelah would rather. Contoh: “I prefer living in town.”",
       "lived hanya dipakai bila subjek kedua berbeda (I’d rather you lived …). Contoh: “I’d rather she lived closer.”"],
  tip="would rather + V1; would rather + subjek baru + past."),
 dict(q="Gap 4: “…the number of affordable homes in the city (4) ____ falling every year…”", opts=["is", "are", "were", "have been"], ans=0,
  why=["Benar. the number of + nomina jamak memakai kata kerja tunggal, karena yang dibahas adalah “jumlah”. Contoh: “The number of students is rising.”",
       "are cocok dengan a number of, bukan the number of. Contoh: “A number of students are late.”",
       "were adalah lampau dan jamak; kalimat membahas kebiasaan sekarang (every year). Contoh: “The number was falling.”",
       "have been jamak dan present perfect; the number of memakai bentuk tunggal. Contoh: “The number has been falling.”"],
  tip="the number of + jamak → tunggal; a number of + jamak → jamak."),
 dict(q="Gap 5: “…and it is high time the council (5) ____ something about it.”", opts=["did", "does", "do", "will do"], ans=0,
  why=["Benar. it’s high time + subjek + past simple (nada kritik: sudah semestinya). Contoh: “It’s high time we left.” = Sudah waktunya kita pergi.",
       "does (present) tidak dipakai setelah it’s high time. Contoh: “It’s high time he did his homework.”",
       "do (bentuk dasar) juga tidak dipakai; kata kerjanya harus lampau. Contoh: “It’s time you did …”.",
       "will do tidak dipakai setelah it’s high time. Contoh: “It’s time they did …”."],
  tip="It’s (high / about) time + subjek + past simple."),
 dict(q="Gap 6: “Her neighbours, most of (6) ____ have lived in the street for decades, tell similar stories…”", opts=["whom", "who", "which", "them"], ans=0,
  why=["Benar. most of whom: quantifier + of whom untuk orang. Contoh: “The tenants, most of whom were students, left.”",
       "who tidak bisa mengikuti preposisi of. Contoh: “the people who left”; tetapi “most of who” salah.",
       "which dipakai untuk benda, bukan orang. Contoh: “most of which are vacant”.",
       "them adalah pronomina, tidak menghubungkan klausa. Contoh: “Most of them have lived there.” (kalimat baru)."],
  tip="many/most/none + of whom (orang), of which (benda)."),
 dict(q="Gap 7: “…rents have skyrocketed, (7) ____ has left the whole community anxious.”", opts=["which", "what", "that", "it"], ans=0,
  why=["Benar. , which merujuk pada seluruh klausa sebelumnya (rents have skyrocketed). Contoh: “It rained all day, which spoiled the picnic.”",
       "what tidak dipakai sebagai relative pronoun setelah koma. Contoh: “what I need” (tanpa koma, sebagai objek).",
       "that tidak dipakai setelah koma. Contoh: “the rent that I paid”.",
       "it tidak menghubungkan; menjadi dua klausa tanpa penghubung. Contoh: “Rents have skyrocketed. It has left…” (dua kalimat)."],
  tip=", which = komentar atas seluruh klausa."),
 dict(q="Gap 8: “A number of residents (8) ____ already moved out…”", opts=["have", "has", "is", "was"], ans=0,
  why=["Benar. a number of + nomina jamak → kata kerja jamak (have). Contoh: “A number of people have complained.”",
       "has tunggal; kebalikan dari the number of. Contoh: “The number of residents has fallen.”",
       "is tunggal dan present; tidak cocok. Contoh: “Each resident is …”.",
       "was tunggal dan lampau. Contoh: “The number was small.”"],
  tip="a number of + jamak → jamak; the number of → tunggal."),
]
