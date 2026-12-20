# -*- coding: utf-8 -*-
"""Data Grammar+Writing 33 (Inggris B2+, Senin 21 Des 2026): klausa tujuan, hasil, dan kontras (utama); prediksi dan hedging, nominalisasi (pendukung). Tema climate change and the energy transition."""
from html import escape as e

def ex(en, idn): return '<div class="exl"><div>%s</div><div class="gloss tr" lang="id">%s</div></div>' % (en, idn)
def art(head, mean, exs, note):
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head, mean, ''.join(ex(a, b) for a, b in exs), note)

POLA1 = ('<h3 lang="id">Pola utama: klausa tujuan, hasil, dan kontras (in order to, so that, so … that, such … that, despite, whereas)</h3>'
 '<p class="instr" lang="id">Level B2 sampai C1. Tema sama dengan Listening 34 dan Vocab 33 hari ini: perubahan iklim dan transisi energi. Pola-pola ini menghubungkan gagasan dalam esai: <b>mengapa</b> sesuatu dilakukan (tujuan), <b>apa akibatnya</b> (hasil), dan <b>apa yang berlawanan</b> (kontras). Memilih penghubung yang tepat membuat argumen terasa rapi dan meyakinkan.</p>'
 '<div class="tw"><table><thead><tr><th>Fungsi</th><th>Pola</th><th>Contoh</th></tr></thead><tbody>'
 '<tr><td lang="id">Tujuan (subjek sama)</td><td>to / in order to / so as to + V1</td><td>She insulated the loft in order to cut her bills.</td></tr>'
 '<tr><td lang="id">Tujuan (negatif)</td><td>in order not to / so as not to + V1</td><td>They switched off the lights so as not to waste energy.</td></tr>'
 '<tr><td lang="id">Tujuan (subjek beda)</td><td>so that / in order that + klausa (+ can, could, will, would)</td><td>The council published the data so that residents could comment.</td></tr>'
 '<tr><td lang="id">Hasil</td><td>so + adj/adv + that;  such + (a/an) + (adj) + nomina + that</td><td>It was such a hot summer that the river dried up.</td></tr>'
 '<tr><td lang="id">Hasil (ringkas)</td><td>, so + klausa;  as a result / consequently</td><td>Prices rose, so many households cut back.</td></tr>'
 '<tr><td lang="id">Kontras (+ nomina / V-ing)</td><td>despite / in spite of + noun / V-ing</td><td>Despite the rise in prices, demand for solar panels grew.</td></tr>'
 '<tr><td lang="id">Kontras (+ klausa)</td><td>although / even though / whereas / while + klausa</td><td>Solar use is growing, whereas coal use is falling.</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('Tujuan: to, in order to, so as to, dan so that',
  '<i>To / in order to / so as to + V1</i> dipakai bila subjek kedua klausa <b>sama</b>: <i>The council closed the plant in order to reduce emissions</i>. Bentuk negatifnya <i>in order not to / so as not to</i> (bukan <i>to not</i>). Bila subjeknya <b>berbeda</b>, pakai <i>so that / in order that + subjek + modal</i>: <i>The council published the plan so that residents could comment</i>. Setelah <i>so that</i> kata kerja tidak memakai <i>to</i>.',
  [('Many firms are investing in wind power in order to meet their carbon targets.', 'Banyak perusahaan berinvestasi pada tenaga angin untuk memenuhi target karbon mereka.'), ('Households should insulate their lofts so as not to lose heat.', 'Rumah tangga sebaiknya mengisolasi loteng agar tidak kehilangan panas.'), ('The data were made public so that anyone could check the figures.', 'Datanya dipublikasikan agar siapa pun dapat memeriksa angka-angkanya.')],
  'Formal: <i>The plant was closed in order to reduce emissions.</i> Sehari-hari: <i>They shut it down to cut pollution.</i> Jangan: <i>in order to not waste</i>; benar: <i>in order not to waste</i>. Jangan: <i>so that to reduce</i>; benar: <i>so that we can reduce</i>.')
 + art('Hasil: so … that dan such … that',
  '<i>So + adjektiva/adverbia + that</i> dan <i>such (a/an) + (adjektiva) + nomina + that</i> menyatakan akibat yang kuat. Perbedaannya: <i>so</i> diikuti adjektiva atau adverbia saja (<i>so quickly</i>), sedangkan <i>such</i> diikuti nomina (<i>such a rapid change</i>). Bila nomina tak terhitung atau jamak, tidak ada a/an: <i>such strong winds that</i>. Dalam tulisan formal, <i>so</i> di awal kalimat bisa memicu inversi: <i>So severe was the drought that …</i>.',
  [('The turbines are so efficient that a single one can power a village.', 'Turbin itu begitu efisien sehingga satu turbin saja dapat memberi daya bagi satu desa.'), ('It was such a severe drought that farmers lost most of their crops.', 'Itu kekeringan yang begitu parah sehingga petani kehilangan sebagian besar hasil panennya.'), ('Energy prices rose so steeply that many families could not pay their bills.', 'Harga energi naik begitu tajam sehingga banyak keluarga tak sanggup membayar tagihan.')],
  'Formal: <i>So severe was the shortage that rationing was introduced.</i> Sehari-hari: <i>It got so hot that I couldn’t sleep.</i> Jangan: <i>so a hot summer that</i>; benar: <i>such a hot summer that</i>. Jangan: <i>such expensive that</i>; benar: <i>so expensive that</i>.')
 + art('Kontras: despite, in spite of, although, whereas, while',
  '<i>Despite / in spite of</i> diikuti <b>nomina atau V-ing</b>, bukan klausa lengkap: <i>despite the cost, despite being expensive</i>. <i>Although / even though</i> diikuti klausa lengkap. <i>Whereas / while</i> mempertentangkan dua hal dalam satu kalimat (biasanya dengan koma): <i>Wind power is growing, whereas coal is declining</i>. <i>Despite the fact that + klausa</i> juga mungkin, tetapi lebih panjang.',
  [('Despite the high cost of installation, solar panels are becoming popular.', 'Meskipun biaya pemasangannya tinggi, panel surya makin populer.'), ('Although emissions have fallen, they are still too high.', 'Meskipun emisi sudah turun, jumlahnya masih terlalu tinggi.'), ('Rich countries have cut their coal use, whereas poorer ones are still expanding it.', 'Negara kaya telah mengurangi pemakaian batu bara, sedangkan negara miskin masih memperluasnya.')],
  'Formal: <i>Notwithstanding the progress made, emissions remain excessive.</i> Sehari-hari: <i>Even though it’s pricey, loads of people are buying them.</i> Jangan: <i>Despite it was expensive</i>; benar: <i>Despite being expensive / Although it was expensive</i>. Jangan: <i>Although … but …</i>; pilih salah satu.')
 + '</div>')

POLA2 = ('<h3 lang="id">Pola pendukung 1: prediksi dan bahasa berhati-hati (is likely to, is set to, will have + V3, hedging)</h3>'
 '<p class="instr" lang="id">Tulisan akademik jarang menyatakan prediksi sebagai fakta mutlak. Penulis memakai struktur yang menyatakan <b>seberapa yakin</b> ia: <i>is likely to / is bound to / is set to / is expected to + V1</i>, <i>will have + V3</i> untuk hal yang sudah selesai pada titik waktu tertentu, dan kata pelunak (hedging) seperti <i>may well, tend to, appear to, seem to, to some extent, arguably</i>.</p>'
 '<div class="tw"><table><thead><tr><th>Bentuk</th><th>Contoh</th><th>Makna</th></tr></thead><tbody>'
 '<tr><td>is / are likely to + V1</td><td>Energy prices are likely to stay high.</td><td lang="id">kemungkinan besar</td></tr>'
 '<tr><td>is / are set to + V1</td><td>Offshore wind is set to double by 2030.</td><td lang="id">diperkirakan; jadwal sudah tampak pasti</td></tr>'
 '<tr><td>is expected to / is predicted to + V1</td><td>Demand is expected to peak next decade.</td><td lang="id">diperkirakan oleh pihak lain</td></tr>'
 '<tr><td>will have + V3 (future perfect)</td><td>By 2035 the town will have closed its last coal plant.</td><td lang="id">sudah terjadi pada titik waktu itu</td></tr>'
 '<tr><td>will be + V-ing (future continuous)</td><td>This time next year, we will be fitting panels on the school roof.</td><td lang="id">sedang berlangsung pada waktu itu</td></tr>'
 '<tr><td>may well / might well + V1</td><td>The scheme may well fail without subsidies.</td><td lang="id">sangat mungkin</td></tr>'
 '<tr><td>tend to / appear to / seem to + V1</td><td>Renewables appear to be cheaper than expected.</td><td lang="id">melunakkan klaim</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('Memprediksi: likely, set, expected, dan future perfect',
  '<i>Is likely to</i> menyatakan kemungkinan tinggi, <i>is set to</i> menunjukkan perkiraan yang sudah dijadwalkan, dan <i>is expected to</i> menunjukkan perkiraan yang berasal dari pihak lain. Untuk sesuatu yang <b>sudah selesai pada titik waktu tertentu</b>, pakai <i>will have + V3</i> dengan keterangan waktu <i>by …</i>: <i>By 2030, emissions will have fallen by half</i>. Untuk hal yang <b>sedang berlangsung</b> pada waktu itu, pakai <i>will be + V-ing</i>.',
  [('Electric cars are likely to become cheaper than petrol cars within five years.', 'Mobil listrik kemungkinan menjadi lebih murah daripada mobil bensin dalam lima tahun.'), ('The government is set to announce a new subsidy in the spring.', 'Pemerintah diperkirakan akan mengumumkan subsidi baru pada musim semi.'), ('By the end of the decade, the city will have phased out all diesel buses.', 'Pada akhir dekade ini, kota itu sudah menghentikan seluruh bus diesel.')],
  'Formal: <i>It is widely predicted that demand will have peaked by 2040.</i> Sehari-hari: <i>It’ll probably get cheaper soon.</i> Jangan: <i>will have fall</i>; benar: <i>will have fallen</i>. Jangan: <i>is likely that to rise</i>; benar: <i>is likely to rise / it is likely that prices will rise</i>.')
 + art('Hedging: may well, tend to, appear to, to some extent',
  'Hedging membuat klaim lebih akurat dan sopan: tulis <i>Renewables tend to be cheaper</i> alih-alih <i>Renewables are always cheaper</i>. Pola: <i>appear/seem to + V1</i> (kesan), <i>appear/seem to have + V3</i> (kesan tentang masa lalu), <i>may well + V1</i> (kemungkinan kuat), <i>to some extent / to a large extent</i> (sampai taraf tertentu), <i>arguably</i> (dapat diperdebatkan). Jangan memakai hedging di setiap kalimat; cukup di klaim yang tidak bisa dibuktikan penuh.',
  [('Solar power appears to have become the cheapest form of new electricity.', 'Tenaga surya tampaknya telah menjadi bentuk listrik baru yang termurah.'), ('Public opinion may well shift once the costs become clear.', 'Opini publik sangat mungkin bergeser begitu biayanya jelas.'), ('To some extent, the new tax has reduced the use of private cars.', 'Sampai taraf tertentu, pajak baru itu telah mengurangi pemakaian mobil pribadi.')],
  'Formal: <i>The evidence would seem to suggest that the policy has been effective.</i> Sehari-hari: <i>It looks like it’s working.</i> Jangan: <i>It is absolutely certain that prices will double</i> tanpa bukti; benar: <i>Prices are likely to double.</i>')
 + '</div>')

POLA3 = ('<h3 lang="id">Pola pendukung 2: nominalisasi dan frasa nomina akademik (a rise in, a reduction in, a shift towards)</h3>'
 '<p class="instr" lang="id">Tulisan akademik sering mengubah kata kerja atau adjektiva menjadi <b>nomina</b> supaya ringkas: <i>emissions rose sharply → a sharp rise in emissions</i>. Nomina ini hampir selalu punya <b>preposisi tetap</b>, dan memilih preposisi yang benar adalah kunci akurasi.</p>'
 '<div class="tw"><table><thead><tr><th>Kata kerja / adjektiva</th><th>Nomina</th><th>Kolokasi</th></tr></thead><tbody>'
 '<tr><td>rise / increase / fall / drop</td><td>a rise / increase / fall / drop</td><td>a rise <b>in</b> prices; a fall <b>of</b> 5% (angka: of)</td></tr>'
 '<tr><td>reduce / cut</td><td>a reduction / cut</td><td>a reduction <b>in</b> emissions; a cut <b>in</b> funding</td></tr>'
 '<tr><td>demand</td><td>demand</td><td>demand <b>for</b> electric cars</td></tr>'
 '<tr><td>depend on</td><td>dependence</td><td>dependence <b>on</b> fossil fuels</td></tr>'
 '<tr><td>shift / switch</td><td>a shift / switch</td><td>a shift <b>towards</b> renewables; a switch <b>to</b> gas</td></tr>'
 '<tr><td>close</td><td>closure</td><td>the closure <b>of</b> the plant</td></tr>'
 '<tr><td>invest</td><td>investment</td><td>investment <b>in</b> wind power</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('Perubahan angka: rise in, fall of, shift towards',
  'Setelah nomina perubahan, pakai <b>in</b> untuk hal yang berubah (<i>a rise in prices</i>) dan <b>of</b> untuk besarnya (<i>a rise of 10 per cent</i>). Tambahkan adjektiva dan adverbia derajat: <i>a sharp / steady / gradual / dramatic rise</i>. Setelah <i>shift / move / transition</i>, pakai <i>towards / to</i>: <i>a shift towards solar</i>.',
  [('There has been a sharp rise in the demand for heat pumps.', 'Telah terjadi kenaikan tajam permintaan pompa panas.'), ('A reduction of twenty per cent in emissions was recorded last year.', 'Penurunan dua puluh persen pada emisi tercatat tahun lalu.'), ('The transition to renewable energy has created new jobs.', 'Transisi ke energi terbarukan telah menciptakan lapangan kerja baru.')],
  'Formal: <i>The period saw a marked decline in the use of coal.</i> Sehari-hari: <i>We’re using way less coal now.</i> Jangan: <i>a rise of prices</i>; benar: <i>a rise in prices</i>. Jangan: <i>demand of electric cars</i>; benar: <i>demand for electric cars</i>.')
 + art('Dari kalimat ke frasa nomina: closure, dependence, investment',
  'Nominalisasi memadatkan klausa menjadi frasa: <i>The council closed the plant, which led to job losses → The closure of the plant led to job losses</i>. Pola <i>the + nomina + of + objek</i> sering dipakai sebagai subjek kalimat akademik. Waspadai kata sambung berlebih: satu frasa nomina yang padat lebih rapi daripada tiga klausa pendek.',
  [('Our dependence on imported gas leaves households exposed to price shocks.', 'Ketergantungan kita pada gas impor membuat rumah tangga rentan terhadap lonjakan harga.'), ('Investment in insulation is cheaper than investment in new power stations.', 'Investasi pada isolasi lebih murah daripada investasi pada pembangkit baru.'), ('The closure of the mine caused a decline in local employment.', 'Penutupan tambang menyebabkan penurunan lapangan kerja setempat.')],
  'Formal: <i>The expansion of renewable capacity has resulted in a substantial fall in wholesale prices.</i> Sehari-hari: <i>Since we built more wind farms, prices have dropped a lot.</i> Jangan: <i>dependence of fossil fuels</i>; benar: <i>dependence on fossil fuels</i>.')
 + '</div>')

CLOZE_TEXT = ("Until last spring, the town of Marlow depended on a coal-fired power station that employed nearly a thousand people. The council has now hired consultants (1) ____ residents can help decide how the empty site is used. The closure was announced so (2) ____ that many workers had no time to plan, and it was (3) ____ a shock that an advice centre opened within a week. In order (4) ____ lose its skilled engineers, the town is funding retraining, and the government has promised new investment in offshore wind. (5) ____ a sharp rise in energy prices last winter, support for renewables has grown, (6) ____ support for coal has fallen steadily. Analysts say Marlow is (7) ____ to create more than a thousand green jobs, although the benefits will not be felt overnight. If the plan succeeds, the town’s emissions (8) ____ by a third by 2035, and young people may no longer feel that they have to leave in order to find work.")
CLOZE_QS = [
 dict(q="Gap 1: “The council has now hired consultants (1) ____ residents can help decide how the empty site is used.”", opts=["so that", "so as to", "in order to", "such that"], ans=0,
  why=["Benar. so that + subjek baru + modal untuk tujuan dengan subjek berbeda (consultants ≠ residents). Contoh: “They published the report so that people could read it.”",
       "so as to + V1 hanya dipakai bila subjek sama dan diikuti kata kerja, bukan klausa. Contoh: “She left early so as to avoid the traffic.”",
       "in order to + V1 juga hanya untuk subjek sama. Contoh: “We recycled in order to save energy.”",
       "such that bermakna hasil yang formal, bukan tujuan. Contoh: “The rules are such that nobody can refuse.”"],
  tip="Subjek beda → so that + klausa; subjek sama → to / in order to / so as to + V1."),
 dict(q="Gap 2: “The closure was announced so (2) ____ that many workers had no time to plan…”", opts=["suddenly", "sudden", "a sudden", "suddenness"], ans=0,
  why=["Benar. so + adverbia + that: announced so suddenly that … Contoh: “She spoke so quickly that nobody understood.”",
       "so + adjektiva dipakai dengan kata kerja to be (so sudden that), tetapi sesudah announced diperlukan adverbia. Contoh: “The news was so sudden that …”.",
       "so a sudden salah; bentuk yang benar such a sudden announcement. Contoh: “It was such a sudden decision that …”.",
       "suddenness adalah nomina dan tidak cocok setelah so. Contoh: “the suddenness of the decision”."],
  tip="so + adj/adv + that; such + a/an + (adj) + nomina + that."),
 dict(q="Gap 3: “…and it was (3) ____ a shock that an advice centre opened within a week.”", opts=["such", "so", "very", "too"], ans=0,
  why=["Benar. such a + nomina (shock) + that. Contoh: “It was such a hot day that we stayed inside.”",
       "so tidak dipakai langsung sebelum a + nomina; harus so shocking atau such a shock. Contoh: “It was so shocking that …”.",
       "very a shock tidak gramatikal. Contoh: “It was a very big shock.”",
       "too a shock tidak gramatikal. Contoh: “It was too much of a shock.”"],
  tip="such a + nomina; so + adjektiva."),
 dict(q="Gap 4: “In order (4) ____ lose its skilled engineers, the town is funding retraining…”", opts=["not to", "to be not", "for not to", "that not to"], ans=0,
  why=["Benar. in order not to + V1 (negatif tujuan). Contoh: “He left early in order not to miss the train.”",
       "to be not tidak gramatikal; bentuk benar in order not to + V1. Contoh: “in order not to waste time”.",
       "for not to tidak ada. Contoh: “in order for us to start” (for + subjek + to).",
       "that not to tidak gramatikal. Contoh: “in order that we do not lose …” (that + klausa)."],
  tip="in order not to / so as not to + V1."),
 dict(q="Gap 5: “(5) ____ a sharp rise in energy prices last winter, support for renewables has grown…”", opts=["Despite", "Although", "However", "Because"], ans=0,
  why=["Benar. Despite + frasa nomina (a sharp rise in energy prices). Contoh: “Despite the cost, many families bought panels.”",
       "Although harus diikuti klausa lengkap (subjek + kata kerja). Contoh: “Although prices rose, support grew.”",
       "However adalah penghubung antarkalimat, bukan di awal frasa nomina. Contoh: “Prices rose. However, support grew.”",
       "Because menyatakan sebab, bertentangan dengan makna kontras. Contoh: “Because prices rose, demand fell.”"],
  tip="Despite / in spite of + noun or V-ing; although + clause."),
 dict(q="Gap 6: “…support for renewables has grown, (6) ____ support for coal has fallen steadily.”", opts=["whereas", "unless", "so that", "in case"], ans=0,
  why=["Benar. whereas mempertentangkan dua kenyataan dalam satu kalimat. Contoh: “Wind is growing, whereas coal is declining.”",
       "unless = kecuali jika; menyatakan syarat. Contoh: “Unless prices fall, few will buy.”",
       "so that = agar; menyatakan tujuan. Contoh: “so that people can see the data”.",
       "in case = untuk berjaga-jaga. Contoh: “Take a coat in case it rains.”"],
  tip="whereas / while = sedangkan (kontras antara dua hal)."),
 dict(q="Gap 7: “Analysts say Marlow is (7) ____ to create more than a thousand green jobs…”", opts=["likely", "probable", "possibly", "certainly"], ans=0,
  why=["Benar. be likely to + V1. Contoh: “Prices are likely to rise.”",
       "probable tidak dipakai dengan to + V1; harus it is probable that + klausa. Contoh: “It is probable that prices will rise.”",
       "possibly adalah adverbia dan tidak mengikuti is. Contoh: “It may possibly rise.”",
       "certainly juga adverbia; is certain to + V1 yang benar. Contoh: “It is certain to rise.”"],
  tip="likely / bound / set / expected + to + V1; probable dan possible tidak."),
 dict(q="Gap 8: “If the plan succeeds, the town’s emissions (8) ____ by a third by 2035…”", opts=["will have fallen", "will be falling", "are falling", "would have fallen"], ans=0,
  why=["Benar. will have + V3 + by + waktu: sudah selesai pada tahun 2035. Contoh: “By 2030 we will have closed the mine.”",
       "will be falling (future continuous) menyatakan proses yang sedang berlangsung, bukan hasil yang sudah selesai pada 2035. Contoh: “This time next year, prices will be falling.”",
       "are falling adalah present continuous dan tidak cocok dengan konteks masa depan. Contoh: “Prices are falling now.”",
       "would have fallen untuk situasi masa lalu yang tak terjadi. Contoh: “If we had acted, they would have fallen.”"],
  tip="by + waktu mendatang → will have + V3."),
]
