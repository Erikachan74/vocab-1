# -*- coding: utf-8 -*-
"""Data Grammar+Writing 47 (Inggris B2+, Rabu 30 Des 2026): perbandingan dan struktur proporsional (utama); bentuk masa depan lanjutan (pendukung); bahasa data dan tren (pendukung). Tema Food Systems, Nutrition, and Food Waste."""
def ex(en, idn): return '<div class="exl"><div>%s</div><div class="gloss tr" lang="id">%s</div></div>' % (en, idn)
def art(head, mean, exs, note):
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head, mean, ''.join(ex(a, b) for a, b in exs), note)
def table(rows, heads=('Makna', 'Pola', 'Contoh')):
    h = '<div class="tw"><table><thead><tr>' + ''.join('<th>%s</th>' % x for x in heads) + '</tr></thead><tbody>'
    for a, b, c in rows: h += '<tr><td lang="id">%s</td><td>%s</td><td>%s</td></tr>' % (a, b, c)
    return h + '</tbody></table></div>'

POLA1 = ('<h3 lang="id">Pola utama: perbandingan dan struktur proporsional</h3>'
 '<p class="instr" lang="id">Level B2 sampai C1. Tema sama dengan Listening 48 dan Vocab 47 hari ini: sistem pangan, gizi, dan sampah makanan. Tulisan tentang pangan penuh dengan <b>angka dan perbandingan</b>: berapa kali lipat, seberapa jauh lebih banyak, dan bagaimana dua hal berubah bersamaan (<i>the more …, the less …</i>). Kuasai pola di bawah supaya perbandingan tepat dan tidak berulang-ulang.</p>'
 + table([
  ('Kelipatan dan pecahan', 'twice / three times / half + as + adj/adv + as', 'Households waste twice as much food as restaurants.'),
  ('Tingkat perbedaan', 'far / much / slightly / considerably + comparative', 'Frozen peas are far cheaper than fresh ones.'),
  ('Perubahan bersamaan', 'the + comparative …, the + comparative …', 'The more we cook at home, the less we waste.'),
  ('Perubahan bertahap', 'comparative and comparative / increasingly + adj', 'Food is getting more and more expensive.'),
  ('Paling', 'by far / easily / one of the + superlative (+ in / of)', 'This is by far the largest food bank in the region.'),
  ('Tidak sebanding', 'not nearly / nowhere near / not quite + as … as', 'Imported fruit is not nearly as fresh as local fruit.'),
 ]) + '<div class="exs" style="gap:12px;margin-top:12px">'
 + art('Kelipatan dan pecahan: twice as … as, three times as many … as, half as much … as',
  'Gunakan <b>as + adjektiva/adverbia + as</b> dengan pengali di depan: <i>twice as much as</i> (tak terhitung), <i>twice as many as</i> (terhitung), <i>half as expensive as</i>, <i>three times as likely as</i>. Jangan <i>twice more than</i> atau <i>two times more as</i>. Alternatif: <i>double the amount of</i>, <i>three times the size of</i>, <i>a fifth of</i>. Bila tingkat perbedaan hendak dihaluskan, pakai <i>about / roughly / nearly</i> di depan pengali.',
  [('A family of four throws away nearly twice as much bread as a couple does.', 'Keluarga beranggota empat membuang roti hampir dua kali lipat lebih banyak daripada pasangan.'), ('Vegetables cost roughly half as much at the market as in the supermarket.', 'Sayuran harganya kira-kira separuh di pasar dibanding di supermarket.'), ('The city has three times as many food banks as it had five years ago.', 'Kota itu punya tiga kali lebih banyak bank makanan daripada lima tahun lalu.')],
  'Formal: <i>Consumption of processed food is almost three times as high as it was in 1990.</i> Sehari-hari: <i>We eat way more ready meals than we used to.</i> Jangan: <i>twice more expensive than</i>; benar: <i>twice as expensive as</i> atau <i>twice the price of</i>.')
 + art('Perbandingan bertingkat dan paralel: far cheaper, the more …, the less …, more and more',
  'Penguat <b>far / much / a lot / considerably / slightly / a bit</b> ditaruh sebelum bentuk komparatif (<i>far more expensive</i>); <i>very</i> tidak dipakai dengan komparatif. Struktur <b>the + komparatif …, the + komparatif …</b> menunjukkan dua perubahan yang berjalan bersamaan: <i>The longer food stays in the fridge, the greater the risk.</i> (kata kerja <i>be</i> boleh dihilangkan). <b>Komparatif ganda</b> (<i>more and more, cheaper and cheaper</i>) menandai perubahan terus-menerus.',
  [('Organic carrots are slightly more expensive than ordinary ones.', 'Wortel organik sedikit lebih mahal daripada wortel biasa.'), ('The fewer ingredients you buy, the less you throw away.', 'Makin sedikit bahan yang kamu beli, makin sedikit yang kamu buang.'), ('Shoppers are paying more and more attention to labels.', 'Para pembeli makin lama makin memperhatikan label.')],
  'Formal: <i>The greater the quantity of food imported, the higher the cost to the environment.</i> Sehari-hari: <i>The more we buy, the more we chuck.</i> Jangan: <i>The more you eat the more fatter</i>; benar: <i>The more you eat, the fatter you get</i> (the + komparatif di kedua klausa, tanpa more ganda).')
 + art('Paling dan tidak sebanding: by far the, one of the, not nearly as … as',
  'Penguat superlatif: <b>by far the</b>, <b>easily the</b>, <b>much the</b> (<i>by far the biggest</i>). Superlatif diikuti <i>in</i> + tempat/kelompok atau <i>of</i> + kumpulan: <i>the cheapest in the shop; the most popular of all</i>. <b>Tidak sebanding</b>: <i>not as … as</i>, diperkuat dengan <i>not nearly / nowhere near / not quite / not half</i>: <i>not nearly as filling as</i> (jauh lebih tidak …). Jangan campur <i>as … than</i>: benar <i>as … as</i> dan <i>-er than</i>.',
  [('Rice is by far the most important staple crop in Southeast Asia.', 'Beras adalah tanaman pokok yang paling penting di Asia Tenggara dengan selisih jauh.'), ('Her cooking is nowhere near as spicy as her mother’s.', 'Masakannya sama sekali tidak sepedas masakan ibunya.'), ('This is one of the largest community kitchens in the country.', 'Ini salah satu dapur komunitas terbesar di negara ini.')],
  'Formal: <i>Wheat remains the single most widely grown cereal worldwide.</i> Sehari-hari: <i>It’s easily the best bakery in town.</i> Jangan: <i>the most big</i>, <i>as cheap than</i>; benar: <i>the biggest</i>, <i>as cheap as</i> / <i>cheaper than</i>.')
 + '</div>')

POLA2 = ('<h3 lang="id">Pola pendukung 1: bentuk masa depan lanjutan (be due to, be set to, be bound to, be about to, will be + -ing, will have + V3)</h3>'
 '<p class="instr" lang="id">Selain <i>will</i> dan <i>going to</i>, bahasa Inggris B2 memakai banyak cara menyatakan masa depan: jadwal resmi, dugaan kuat, kejadian yang segera, dan kejadian yang sudah selesai pada waktu tertentu. Pilih sesuai maknanya.</p>'
 + table([
  ('Jadwal atau rencana resmi', 'be due to + V1 / be set to + V1', 'The new market is due to open in March.'),
  ('Hampir pasti terjadi', 'be bound to / be certain to / be sure to + V1', 'Prices are bound to rise after the poor harvest.'),
  ('Sangat segera', 'be about to + V1 / be on the point of + V-ing', 'The chef is about to announce the winner.'),
  ('Sedang berlangsung pada waktu nanti', 'will be + V-ing / will have been + V-ing', 'This time tomorrow, we will be harvesting the grapes.'),
  ('Sudah selesai sebelum waktu tertentu', 'will have + V3 (by / by the time)', 'By the time the shop closes, it will have sold every loaf.'),
  ('Klausa waktu masa depan', 'when / as soon as / once / by the time + Present Simple (bukan will)', 'Once the oven has heated up, we’ll put the bread in.'),
 ]) + '<div class="exs" style="gap:12px;margin-top:12px">'
 + art('be due to, be set to, be bound to, be about to',
  '<b>be due to + V1</b> = dijadwalkan (waktu sudah ditentukan), <b>be set to + V1</b> = diperkirakan akan, biasanya dalam berita, <b>be bound to + V1</b> = hampir pasti (keyakinan pembicara), <b>be about to + V1</b> = sebentar lagi. Bentuk lampau <i>was about to</i> + V1 = hendak (tetapi terpotong): <i>I was about to leave when the phone rang.</i> Negatif <i>not about to</i> = sama sekali tidak mau.',
  [('The supermarket is due to publish its waste figures next week.', 'Supermarket itu dijadwalkan menerbitkan data sampahnya pekan depan.'), ('Food prices are set to rise again this winter.', 'Harga pangan diperkirakan naik lagi musim dingin ini.'), ('He was about to throw the milk away when he noticed the date.', 'Ia hendak membuang susu itu ketika melihat tanggalnya.')],
  'Formal: <i>The regulations are due to come into force on 1 June.</i> Sehari-hari: <i>They’re bringing the new rules in on the first of June.</i> Jangan: <i>is due to will open</i>, <i>is bound that it rains</i>; benar: <i>is due to open</i>, <i>is bound to rain</i>.')
 + art('Future continuous, future perfect, dan klausa waktu',
  '<b>will be + V-ing</b> menyatakan kegiatan yang sedang berlangsung pada waktu tertentu atau rencana yang sudah pasti; <b>will have + V3</b> menyatakan sesuatu sudah selesai pada waktu itu (<i>by 2030, by the time</i>). Dalam klausa waktu masa depan (<i>when, as soon as, once, before, after, until, by the time</i>), pakai <b>Present Simple</b> atau <b>Present Perfect</b>, bukan <i>will</i>: <i>by the time she arrives, we will have finished</i>.',
  [('At noon tomorrow, volunteers will be sorting the donations.', 'Besok siang, para relawan akan sedang memilah sumbangan.'), ('By 2030, the city will have cut its food waste by half.', 'Pada 2030, kota itu akan sudah memangkas sampah makanannya hingga separuh.'), ('As soon as the harvest is in, the farmers will hold a festival.', 'Begitu panen masuk, para petani akan mengadakan festival.')],
  'Formal: <i>The target will have been met by the end of the decade.</i> Sehari-hari: <i>We’ll be done by then.</i> Jangan: <i>when the shop will open, we will go</i>; benar: <i>when the shop opens, we will go</i>.')
 + '</div>')

POLA3 = ('<h3 lang="id">Pola pendukung 2: bahasa data dan tren (rise by / to, account for, from … to …)</h3>'
 '<p class="instr" lang="id">Laporan, esai, dan soal Writing B2 sering meminta kamu menjelaskan angka. Tiga hal yang harus dibedakan: <b>arah perubahan</b> (kata kerja dan nomina), <b>seberapa besar</b> (kata keterangan), dan <b>kata depan</b> yang menunjukkan selisih atau titik akhir (<i>by, to, from, at</i>).</p>'
 + table([
  ('Naik', 'rise / increase / climb / go up (a rise, an increase)', 'Consumption of oat milk has risen sharply.'),
  ('Turun', 'fall / decrease / drop / decline (a fall, a drop)', 'Beef sales fell by ten per cent.'),
  ('Tetap', 'remain stable / level off / stand at / stay the same', 'The figure stood at four million tonnes.'),
  ('Berubah naik turun', 'fluctuate / peak at / reach a low of', 'Prices fluctuated before peaking at £3.'),
  ('Selisih dan titik akhir', 'by (selisih) / to (titik akhir) / from … to … / at (angka)', 'Sales rose by 5 per cent, from 200 to 210 units.'),
  ('Proporsi', 'account for / make up / represent / a third of / the majority of', 'Plant-based foods account for 15 per cent of sales.'),
 ]) + '<div class="exs" style="gap:12px;margin-top:12px">'
 + art('Kata kerja dan kata keterangan tren; by vs to',
  'Kata kerja tren memakai kata keterangan untuk ukuran: <b>sharply, dramatically, steadily, gradually, slightly, significantly</b>. Perhatikan kata depan: <b>rise by 5%</b> = naik sebesar 5% (selisih), <b>rise to 5%</b> = naik hingga mencapai 5% (titik akhir), <b>rise from 3% to 5%</b>, <b>stand at 5%</b>. Nomina: <i>a sharp rise in sales</i>, <i>a steady decline in waste</i> (kata depan <i>in</i> dipakai untuk yang berubah).',
  [('The price of rice rose by twelve per cent, from £1.50 to £1.68.', 'Harga beras naik dua belas persen, dari £1,50 menjadi £1,68.'), ('There has been a steady decline in the amount of bread thrown away.', 'Ada penurunan yang stabil dalam jumlah roti yang dibuang.'), ('Sales peaked at 500 boxes in July and then fell sharply.', 'Penjualan memuncak pada 500 kotak di bulan Juli lalu turun tajam.')],
  'Formal: <i>The proportion of households wasting food fell from 40 to 28 per cent between 2018 and 2024.</i> Sehari-hari: <i>Fewer people are chucking food now, about 28 per cent instead of 40.</i> Jangan: <i>rose to ten per cent</i> bila maksudnya selisih; benar: <i>rose by ten per cent</i>.')
 + art('account for, make up, dan proporsi',
  '<b>account for / make up / represent / constitute</b> + persentase atau pecahan menyatakan bagian dari keseluruhan: <i>Dairy accounts for 12 per cent of the budget.</i> Sebaliknya, <i>The budget is made up of …</i>. Hindari <i>consists of</i> untuk persentase. Padanan formal pecahan: <i>a third of / the majority of / the remainder / a small minority</i>. Untuk ketidakpastian: <i>roughly, approximately, just under, well over</i>.',
  [('Vegetables make up about a third of the average shopping basket.', 'Sayuran merupakan sekitar sepertiga isi keranjang belanja rata-rata.'), ('Households account for more than half of all food waste.', 'Rumah tangga menyumbang lebih dari separuh seluruh sampah makanan.'), ('Just under a fifth of respondents said that they never plan their meals.', 'Sedikit di bawah seperlima responden berkata mereka tak pernah merencanakan makanan.')],
  'Formal: <i>Imports represent the remainder of total supply.</i> Sehari-hari: <i>The rest comes from abroad.</i> Jangan: <i>Vegetables are accounted for a third</i>; benar: <i>Vegetables account for a third</i> (kata kerja aktif).')
 + '</div>')

CLOZE_TEXT = ("Food waste has become one of the most (1) ____ discussed problems in modern cities. According to a recent survey, households in the region throw away (2) ____ as much food as restaurants do, and the figure is expected to (3) ____ by a further ten per cent over the next five years. Supermarkets are due (4) ____ announce a new target next month: by the time the scheme ends in 2030, they will (5) ____ halved the amount of edible food they send to landfill. The more shops reduce waste, (6) ____ cheaper everyday food should become, according to the study’s authors, although critics warn that prices are bound to rise first. Most shoppers seem to accept that this would be a fair price to pay. Sales of loose vegetables have climbed (7) ____ twenty per cent since 2022, while sales of pre-packed salads have fallen sharply and now account (8) ____ only a small share of the market. Whether the new target is ambitious enough remains an open question, but nobody doubts that attitudes are changing quickly.")
CLOZE_QS = [
 dict(q="Gap 1: “…one of the most (1) ____ discussed problems in modern cities.”", opts=["widely", "wide", "widest", "wider"], ans=0,
  why=["Benar. Adverbia widely memodifikasi participle discussed: most widely discussed = paling banyak dibahas. Contoh: “a widely used app”.",
       "wide adalah adjektiva dan tidak dapat memodifikasi participle. Contoh: “a wide road”.",
       "widest adalah superlatif adjektiva, dan sudah ada most. Contoh: “the widest river”.",
       "wider adalah komparatif; tidak cocok dengan most. Contoh: “a wider range of products”."],
  tip="most + adverbia + participle: most widely used / discussed / known."),
 dict(q="Gap 2: “…households in the region throw away (2) ____ as much food as restaurants do…”", opts=["twice", "double", "dual", "second"], ans=0,
  why=["Benar. twice as much as = dua kali lipat. Contoh: “twice as many people as last year”.",
       "double dipakai tanpa as: double the amount of food. Contoh: “double the price”, bukan “double as much as”.",
       "dual berarti ganda (dua bagian): dual role. Contoh: “a dual carriageway”.",
       "second = kedua (urutan), tidak membentuk kelipatan. Contoh: “the second largest city”."],
  tip="twice as + adj/much/many + as; atau double the + nomina."),
 dict(q="Gap 3: “…the figure is expected to (3) ____ by a further ten per cent…”", opts=["rise", "raise", "arise", "lift"], ans=0,
  why=["Benar. rise (intransitif) = naik dengan sendirinya; ‘rise by ten per cent’. Contoh: “Prices will rise.”",
       "raise bersifat transitif dan butuh objek: raise prices. Contoh: “They raised the price.”",
       "arise = muncul (masalah). Contoh: “Problems may arise.”",
       "lift = mengangkat benda. Contoh: “lift a box”."],
  tip="rise (tanpa objek) vs raise (dengan objek)."),
 dict(q="Gap 4: “Supermarkets are due (4) ____ announce a new target next month…”", opts=["to", "for", "on", "at"], ans=0,
  why=["Benar. be due to + V1 = dijadwalkan. Contoh: “The train is due to arrive at six.”",
       "due for + nomina (due for a rest), bukan sebelum kata kerja. Contoh: “due for a review”.",
       "due on + tanggal (due on Friday), bukan sebelum kata kerja. Contoh: “The report is due on Monday.”",
       "due at + waktu atau tempat. Contoh: “due at noon”."],
  tip="be due to + V1; be due on / at / for + nomina."),
 dict(q="Gap 5: “…by the time the scheme ends in 2030, they will (5) ____ halved the amount…”", opts=["have", "be", "had", "being"], ans=0,
  why=["Benar. will have + V3 (future perfect) = sudah selesai pada 2030. Contoh: “She will have left by then.”",
       "will be halved membutuhkan pasif, dan dengan ‘they … the amount’ pelakunya aktif. Contoh: “The amount will be halved.”",
       "will had bukan bentuk yang benar. Contoh: “would have halved” memerlukan would.",
       "will being tidak bisa dipakai. Contoh: “will be being checked” sangat jarang."],
  tip="by + waktu / by the time + Present Simple → will have + V3."),
 dict(q="Gap 6: “The more shops reduce waste, (6) ____ cheaper everyday food should become…”", opts=["the", "more", "so", "as"], ans=0,
  why=["Benar. the + komparatif …, the + komparatif …: The more …, the cheaper … Contoh: “The sooner, the better.”",
       "more cheaper adalah komparatif ganda yang salah. Contoh: “much cheaper”.",
       "so cheaper tidak membentuk pola proporsional. Contoh: “so cheap that …”.",
       "as bukan penanda pola the … the …. Contoh: “as cheap as”."],
  tip="The more …, the + komparatif: dua klausa paralel."),
 dict(q="Gap 7: “Sales of loose vegetables have climbed (7) ____ twenty per cent since 2022…”", opts=["by", "to", "at", "with"], ans=0,
  why=["Benar. climb by 20% = naik sebesar 20% (selisih). Contoh: “Sales rose by 5%.”",
       "climb to twenty per cent berarti mencapai titik 20%, bukan selisih kenaikan. Contoh: “rose to 20%”.",
       "at dipakai dengan stand at / peak at (titik tetap), bukan climbed at. Contoh: “stood at 20%”.",
       "with tidak dipakai untuk selisih. Contoh: “an increase with 20%” salah."],
  tip="by = selisih; to = titik akhir; at = angka saat ini."),
 dict(q="Gap 8: “…and now account (8) ____ only a small share of the market.”", opts=["for", "to", "of", "in"], ans=0,
  why=["Benar. account for + persentase atau bagian. Contoh: “Cars account for 40% of emissions.”",
       "account to dipakai jarang (account to someone = bertanggung jawab kepada). Contoh: “account to a manager”.",
       "account of berarti laporan atau kisah: an account of the event. Contoh: “an account of the trip”.",
       "account in tidak dipakai untuk proporsi. Contoh: “a bank account in London”."],
  tip="account for + bagian dari keseluruhan."),
]
OPEN_TEXT = ("Every autumn, the farmers in our village hold a harvest festival, and this year’s event is expected to be (1) ____ biggest in its history. The number of stalls has risen from twelve to thirty in just ten years, and more than two thousand visitors are due to arrive. By the time the gates open at nine, volunteers (2) ____ have baked over three hundred loaves of bread, and the cooks will be preparing soup for the lunchtime queue. (3) ____ more popular the festival becomes, the more helpers it needs, so the organisers are asking local people to (4) ____ out on the day. Last year, visitors ate far (5) ____ than anyone had predicted, and the soup ran out before noon. Nobody expects that to happen again, because the cooks are bound (6) ____ order extra ingredients this time. If all goes well, the festival will raise enough money to repair the roof of the village hall before next winter, which is certainly something to look forward to.")
OPEN_QS = [
 dict(q="Gap 1: “…this year’s event is expected to be (1) ____ biggest in its history.”", ans=["the"], show="<b>the</b>",
  e="superlatif memakai the: the biggest in its history. Contoh: “the largest festival in the region”.", hint="satu kata", tip="the + superlatif + in + kelompok."),
 dict(q="Gap 2: “By the time the gates open at nine, volunteers (2) ____ have baked over three hundred loaves…”", ans=["will"], show="<b>will</b>",
  e="by the time + Present Simple → will have + V3. Contoh: “By the time you arrive, I will have finished.”", hint="satu kata", tip="will have baked."),
 dict(q="Gap 3: “(3) ____ more popular the festival becomes, the more helpers it needs…”", ans=["the"], show="<b>the</b>",
  e="the more …, the more …. Contoh: “The harder you work, the more you earn.”", hint="satu kata", tip="The + komparatif …, the + komparatif …."),
 dict(q="Gap 4: “…asking local people to (4) ____ out on the day.”", ans=["help"], show="<b>help</b>",
  e="help out = membantu (secara sukarela). Contoh: “help out at the café”.", hint="satu kata", tip="help out (phrasal verb)."),
 dict(q="Gap 5: “…visitors ate far (5) ____ than anyone had predicted…”", ans=["more"], show="<b>more</b>",
  e="far + komparatif: far more than. Contoh: “far more expensive than expected”.", hint="satu kata", tip="far more than."),
 dict(q="Gap 6: “…the cooks are bound (6) ____ order extra ingredients this time.”", ans=["to"], show="<b>to</b>",
  e="be bound to + V1 = hampir pasti. Contoh: “She is bound to win.”", hint="satu kata", tip="be bound to + V1."),
]
