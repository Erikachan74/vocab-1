# -*- coding: utf-8 -*-
"""Data Grammar+Writing 27 (Inggris B2+, Rabu 16 Des 2026): gerund vs infinitive (utama), causative have/get something done dan perbandingan (pendukung). Tema uang, tabungan, dan biaya hidup."""
from html import escape as e

def ex(en, idn): return '<div class="exl"><div>%s</div><div class="gloss tr" lang="id">%s</div></div>' % (en, idn)
def art(head, mean, exs, note):
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head, mean, ''.join(ex(a, b) for a, b in exs), note)

POLA1 = ('<h3 lang="id">Pola utama: gerund dan infinitive (verb patterns, termasuk perubahan makna)</h3>'
 '<p class="instr" lang="id">Level B2 sampai C1. Tema sama dengan Listening 28 dan Vocab 27 hari ini: uang, tabungan, dan biaya hidup. Setelah kata kerja tertentu, kata kerja kedua berbentuk <b>V-ing (gerund)</b> atau <b>to + V1 (infinitive)</b>. Tidak ada aturan makna yang bisa ditebak; polanya dihafal per kata kerja, ditambah beberapa kata kerja yang <b>berubah makna</b> menurut bentuknya. Setelah preposisi (<i>by, instead of, without, in addition to</i>) selalu V-ing.</p>'
 '<div class="tw"><table><thead><tr><th>Pola</th><th>Contoh</th><th>Catatan</th></tr></thead><tbody>'
 '<tr><td>verb + V-ing</td><td>She avoided spending money on takeaways.</td><td lang="id">avoid, admit, consider, dread, enjoy, keep, risk, suggest, deny, give up</td></tr>'
 '<tr><td>verb + to V1</td><td>They cannot afford to buy a house.</td><td lang="id">afford, agree, decide, expect, manage, refuse, plan, promise</td></tr>'
 '<tr><td>verb + object + to V1</td><td>The adviser told me to keep a record.</td><td lang="id">advise, allow, encourage, remind, persuade, tell</td></tr>'
 '<tr><td>remember / forget / regret + to V1</td><td>Remember to pay the rent on Friday.</td><td lang="id">tugas yang belum dilakukan (masa depan)</td></tr>'
 '<tr><td>remember / forget / regret + V-ing</td><td>I regret lending him the money.</td><td lang="id">peristiwa yang sudah terjadi (masa lalu)</td></tr>'
 '<tr><td>stop + V-ing / stop + to V1</td><td>He stopped checking his balance. / He stopped to check his balance.</td><td lang="id">berhenti melakukan vs berhenti untuk melakukan</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('Kata kerja + V-ing atau to + V1: pola yang harus dihafal',
  'Kelompok <i>V-ing</i>: <i>avoid, admit, consider, deny, dread, enjoy, keep, mind, miss, postpone, risk, suggest, give up, put off</i>. Kelompok <i>to + V1</i>: <i>afford, agree, aim, arrange, decide, expect, hope, manage, offer, plan, promise, refuse, seem, tend</i>. Beberapa kata kerja (<i>begin, start, continue, like, love, hate, prefer</i>) bisa memakai keduanya dengan makna hampir sama. Bentuk negatif: <i>not + V-ing</i> atau <i>not to + V1</i>.',
  [('Many graduates have put off buying a home until their thirties.', 'Banyak lulusan menunda pembelian rumah sampai usia tiga puluhan.'), ('We can’t afford to move to a bigger flat.', 'Kami tak mampu pindah ke flat yang lebih besar.'), ('She admitted spending more than she earned.', 'Ia mengaku membelanjakan lebih banyak daripada penghasilannya.')],
  'Formal: <i>The committee resolved not to raise fees.</i> Sehari-hari: <i>We’ve decided not to bother.</i> Jangan: <i>I suggested to save</i> (benar: <i>I suggested saving</i> atau <i>I suggested that she save/should save</i>); jangan: <i>avoid to spend</i>.')
 + art('Perubahan makna: remember, forget, regret, stop, try, go on',
  '<i>remember/forget + to V1</i>: tugas yang akan/belum dikerjakan. <i>remember/forget + V-ing</i>: kejadian yang sudah terjadi. <i>regret + V-ing</i>: menyesali hal yang sudah dilakukan; <i>regret to + V1</i> (formal): menyesal harus menyampaikan. <i>stop + V-ing</i> = berhenti; <i>stop + to V1</i> = berhenti untuk melakukan hal lain. <i>try + to V1</i> = berusaha; <i>try + V-ing</i> = mencoba sebagai percobaan. <i>go on + V-ing</i> = melanjutkan; <i>go on + to V1</i> = lalu beralih ke hal berikutnya.',
  [('Please remember to bring your bank statement tomorrow.', 'Tolong ingat membawa rekening koran besok.'), ('I’ll never forget receiving my first salary.', 'Saya takkan lupa menerima gaji pertama saya.'), ('We regret to inform you that your application was unsuccessful.', 'Dengan menyesal kami beri tahu bahwa permohonan Anda tidak berhasil.')],
  'Formal: <i>The bank regrets to announce a rise in charges.</i> Sehari-hari: <i>I wish I hadn’t spent it all!</i> Hati-hati: <i>She tried switching suppliers</i> (mencoba, sebagai percobaan) berbeda dari <i>She tried to switch suppliers</i> (berusaha, mungkin gagal).')
 + art('Setelah preposisi dan struktur tetap dengan V-ing',
  'Setelah preposisi selalu <b>V-ing</b>: <i>by saving, instead of buying, without paying, in spite of earning</i>. Ungkapan tetap + V-ing: <i>It’s no use / no good / no point (in) saving …, It’s worth + V-ing, can’t help + V-ing, look forward to + V-ing, be used to + V-ing, spend money/time + V-ing</i>. Perhatikan <i>to</i> sebagai preposisi: <i>look forward to hearing, object to paying</i>.',
  [('There is no point in saving if prices keep rising so fast.', 'Tak ada gunanya menabung jika harga terus naik secepat itu.'), ('She spends hours comparing prices online.', 'Ia menghabiskan berjam-jam membandingkan harga online.'), ('I’m looking forward to paying off the last instalment.', 'Saya menantikan pelunasan cicilan terakhir.')],
  'Formal: <i>The applicant is not accustomed to managing large sums.</i> Sehari-hari: <i>I can’t help buying things on sale.</i> Jangan: <i>look forward to hear</i>; benar: <i>look forward to hearing</i>.')
 + '</div>')

POLA2 = ('<h3 lang="id">Pola pendukung 1: causative have / get something done</h3>'
 '<p class="instr" lang="id">Dipakai ketika <b>orang lain yang melakukan pekerjaan itu untuk kita</b> (biasanya jasa berbayar), atau ketika sesuatu terjadi pada kita. Rumus: <b>have / get + objek + V3</b>. <i>Get</i> lebih sehari-hari. Bentuk lain: <b>have + orang + V1</b> (menyuruh orang) dan <b>get + orang + to V1</b>.</p>'
 '<div class="tw"><table><thead><tr><th>Bentuk</th><th>Contoh</th><th>Makna</th></tr></thead><tbody>'
 '<tr><td>have + objek + V3</td><td>We had the boiler serviced last week.</td><td lang="id">kita membayar orang lain mengerjakannya</td></tr>'
 '<tr><td>get + objek + V3</td><td>She got her tax return done by an accountant.</td><td lang="id">lebih santai; sering untuk hasil/usaha</td></tr>'
 '<tr><td>have + orang + V1</td><td>He had a plumber fix the sink.</td><td lang="id">menyuruh/mempekerjakan orang</td></tr>'
 '<tr><td>get + orang + to V1</td><td>I got my brother to lend me some money.</td><td lang="id">membujuk orang melakukan</td></tr>'
 '<tr><td>have + objek + V3 (kejadian buruk)</td><td>They had their wallets stolen on holiday.</td><td lang="id">sesuatu menimpa kita</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('Have / get something done: jasa dan hal yang menimpa kita',
  'Subjek tidak mengerjakan sendiri. Kata kerja kedua selalu V3 (past participle). Pelaku boleh ditambah dengan <i>by + orang</i>. Untuk kejadian tak diinginkan, hanya <i>have</i> yang lazim: <i>He had his phone stolen.</i> Bentuk negatif dan pertanyaan memakai bantu: <i>Did you have your roof repaired?</i>',
  [('They are having their kitchen redesigned for six thousand pounds.', 'Mereka sedang merombak dapur seharga enam ribu pound.'), ('I need to get my finances checked by a professional.', 'Saya perlu meminta keuangan saya diperiksa oleh profesional.'), ('Have you ever had your card cloned?', 'Pernahkah kartumu diduplikasi (dicuri datanya)?')],
  'Formal: <i>The company had its accounts audited annually.</i> Sehari-hari: <i>I’m getting the car fixed on Friday.</i> Jangan: <i>I repaired my roof</i> bila kamu membayar tukang (itu <i>I had my roof repaired</i>).')
 + art('Have + orang + V1 dan get + orang + to V1',
  '<i>Have + orang + V1</i> (tanpa to) memberi kesan menyuruh atau memerintahkan orang yang memang bertugas. <i>Get + orang + to V1</i> menyiratkan perlu membujuk. Pasif <i>have/get done</i> lebih umum daripada kedua bentuk ini dalam bahasa tulis.',
  [('The manager had the team send the figures by noon.', 'Manajer meminta tim mengirim angka-angkanya sebelum siang.'), ('I got the bank to waive the late fee.', 'Saya berhasil meminta bank membebaskan denda keterlambatan.'), ('She’ll have her assistant book the tickets.', 'Ia akan menyuruh asistennya memesan tiket.')],
  'Formal: <i>The director had the report revised before publication.</i> Sehari-hari: <i>I’ll get Sam to sort it out.</i> Jangan: <i>I had him to do it</i>; benar: <i>I had him do it</i>.')
 + '</div>')

POLA3 = ('<h3 lang="id">Pola pendukung 2: perbandingan (the more … the more, modifier, as … as)</h3>'
 '<p class="instr" lang="id">Perbandingan berguna untuk menjelaskan tren harga, penghasilan, dan pengeluaran. Penekan: <b>far / much / considerably / significantly / slightly + comparative</b>; kesamaan: <b>as … as, twice as … as, not nearly as … as</b>; hubungan sebab-akibat: <b>the + comparative …, the + comparative …</b>.</p>'
 '<div class="tw"><table><thead><tr><th>Struktur</th><th>Contoh</th><th>Fungsi</th></tr></thead><tbody>'
 '<tr><td>the + comp., the + comp.</td><td>The sooner you start saving, the more you will have.</td><td lang="id">makin … makin …</td></tr>'
 '<tr><td>far / much / slightly + comp.</td><td>Rents are far higher than a decade ago.</td><td lang="id">besar atau kecilnya selisih</td></tr>'
 '<tr><td>twice / three times as … as</td><td>Renting here costs twice as much as in Leeds.</td><td lang="id">kelipatan</td></tr>'
 '<tr><td>not nearly as … as</td><td>The fixed rate is not nearly as risky as the variable one.</td><td lang="id">jauh kurang dari</td></tr>'
 '<tr><td>fewer + hitung / less + tak hitung</td><td>fewer coins, less money</td><td lang="id">jumlah lebih sedikit</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('The + comparative, the + comparative',
  'Dua klausa dengan <i>the</i> + bentuk komparatif menyatakan bahwa perubahan satu hal diikuti perubahan hal lain. Urutan: <i>the + comp. + subjek + verb, the + comp. + subjek + verb</i>. Kata kerja <i>be</i> sering dihilangkan: <i>The bigger, the better.</i> Tidak memakai <i>than</i>.',
  [('The more you earn, the more tax you pay.', 'Makin banyak kamu berpenghasilan, makin banyak pajak yang kamu bayar.'), ('The longer the loan, the higher the total interest.', 'Makin panjang pinjaman, makin tinggi total bunganya.'), ('The less she spent, the more she felt in control.', 'Makin sedikit ia membelanjakan, makin ia merasa memegang kendali.')],
  'Formal: <i>The greater the expenditure, the more urgent the need for review.</i> Sehari-hari: <i>The cheaper, the better.</i> Jangan: <i>the more you save, more you will have</i> (kedua klausa butuh <i>the</i>).')
 + art('Penekan perbandingan, as … as, dan kelipatan',
  '<i>Far, much, a lot, considerably, significantly</i> memperbesar selisih; <i>slightly, a little, marginally</i> memperkecil. Kelipatan memakai <i>twice / three times / half + as + adj + as</i> atau <i>twice + the + noun</i>. <i>Not nearly as … as</i> = jauh kurang dari. Hindari <i>more … than</i> ganda seperti <i>more faster</i>.',
  [('Prices have risen considerably faster than wages.', 'Harga naik jauh lebih cepat daripada upah.'), ('Housing costs here are three times as high as in the countryside.', 'Biaya perumahan di sini tiga kali lebih tinggi daripada di pedesaan.'), ('Her new flat is not nearly as expensive as the old one.', 'Flat barunya tidak sebegitu mahal seperti yang lama.')],
  'Formal: <i>Expenditure has risen significantly more quickly than income.</i> Sehari-hari: <i>Everything’s way pricier now.</i> Jangan: <i>much more faster</i>; benar: <i>much faster</i>.')
 + '</div>')

CLOZE_TEXT = ("For many young adults, the dream of owning a home has become (1) ____ expensive that they hardly dare to think about it. House prices have risen far (2) ____ quickly than salaries, and rents leave little to put aside each month. (3) ____ for a deposit has proved almost impossible for many of them, and several graduates admit that they gave up after their bills kept growing. Others have decided (4) ____ renting for the foreseeable future, which they see as the safest option. Financial experts advise people to avoid (5) ____ money on credit cards, because the interest builds up month after month. They also recommend having a financial plan (6) ____ by a professional adviser, even if it costs a modest fee. The (7) ____ you start saving, the (8) ____ you will have when you finally decide to buy. Nobody expects the process to be easy, but small steps taken early can make a real difference over the years.")
CLOZE_QS = [
 dict(q="Gap 1: “…has become (1) ____ expensive that they hardly dare to think about it.”", opts=["so", "such", "too", "very"], ans=0,
  why=["Benar. so + adjektiva + that = begitu … sehingga. Contoh: “It was so cold that we stayed in.” = Begitu dingin sehingga kami tinggal di dalam.",
       "such dipakai sebelum nomina (such a high price), bukan langsung sebelum adjektiva. Contoh: “It was such a cold day.”",
       "too + adjektiva = terlalu, tanpa that-clause hasil. Contoh: “It is too expensive.” = Terlalu mahal.",
       "very tidak bisa dipasangkan dengan that-clause hasil. Contoh: “It is very expensive.” = Sangat mahal."],
  tip="so + adj + that / such + (a) + adj + noun + that."),
 dict(q="Gap 2: “House prices have risen far (2) ____ quickly than salaries…”", opts=["more", "most", "much", "very"], ans=0,
  why=["Benar. far more quickly than = jauh lebih cepat daripada (perbandingan dengan than). Contoh: “Costs rose far more quickly than income.” = Biaya naik jauh lebih cepat daripada penghasilan.",
       "most = paling (superlatif), tidak dengan than. Contoh: “the most quickly of all”.",
       "much sudah diwakili oleh far; “far much” tidak lazim. Contoh: “much faster” (tanpa far).",
       "very tidak dipakai dalam perbandingan dengan than. Contoh: “very quickly” (tanpa than)."],
  tip="far/much + comparative + than."),
 dict(q="Gap 3: “(3) ____ for a deposit has proved almost impossible for many of them.”", opts=["Saving", "Save", "To saving", "Saved"], ans=0,
  why=["Benar. Gerund sebagai subjek kalimat: Saving …. Contoh: “Buying a house is expensive.” = Membeli rumah itu mahal.",
       "Save (bentuk dasar) tidak bisa menjadi subjek tanpa to. Contoh: “To save is hard.” (infinitive formal).",
       "to + V-ing keliru; to di sini bukan preposisi. Contoh: “look forward to saving” (to preposisi).",
       "Saved (V3) adalah partisip pasif. Contoh: “Saved money” = uang yang sudah ditabung."],
  tip="Gerund (V-ing) sebagai subjek: Saving, Renting, Paying."),
 dict(q="Gap 4: “Others have decided (4) ____ renting for the foreseeable future…”", opts=["to carry on", "carrying on", "carry on", "to carrying on"], ans=0,
  why=["Benar. decide + to V1: decided to carry on = memutuskan untuk melanjutkan. Contoh: “She decided to stay.” = Ia memutuskan tinggal.",
       "decide tidak diikuti V-ing. Contoh: “She decided against staying.” (preposisi against + V-ing).",
       "Setelah decided harus ada to. Contoh: “decided to leave”.",
       "to carrying keliru; setelah to infinitive memakai V1, bukan V-ing. Contoh: “to carry”."],
  tip="decide / agree / plan / manage + to V1."),
 dict(q="Gap 5: “Financial experts advise people to avoid (5) ____ money on credit cards…”", opts=["borrowing", "to borrow", "borrow", "borrowed"], ans=0,
  why=["Benar. avoid + V-ing. Contoh: “avoid spending too much” = hindari membelanjakan terlalu banyak.",
       "avoid tidak diikuti to-infinitive. Contoh: “try to avoid debt”: to ada karena try, bukan avoid.",
       "Bentuk dasar tidak dipakai setelah avoid. Contoh: “avoid paying”.",
       "borrowed (V3) tidak membentuk gerund. Contoh: “borrowed money” = uang pinjaman."],
  tip="avoid, admit, consider, risk, suggest + V-ing."),
 dict(q="Gap 6: “They also recommend having a financial plan (6) ____ by a professional adviser…”", opts=["checked", "checking", "to check", "check"], ans=0,
  why=["Benar. have + objek + V3 (causative): have a plan checked = meminta rencana diperiksa orang lain. Contoh: “have your car serviced”.",
       "checking (V-ing) tidak dipakai dalam causative dengan objek benda. Contoh: “have someone checking” (makna lain).",
       "to check tidak dipakai setelah have + objek. Contoh: “get someone to check” (get + orang + to V1).",
       "check (V1) dipakai hanya dengan orang: have someone check. Contoh: “have the bank check it”."],
  tip="have / get + objek benda + V3."),
 dict(q="Gap 7: “The (7) ____ you start saving, the (8) ____ you will have…” (gap 7)", opts=["sooner", "soon", "soonest", "more soon"], ans=0,
  why=["Benar. The + comparative: the sooner. Contoh: “The sooner, the better.” = Makin cepat makin baik.",
       "soon adalah bentuk dasar, bukan komparatif. Contoh: “Come soon.” = Datanglah segera.",
       "soonest adalah superlatif dan butuh the + noun. Contoh: “at the soonest” = paling cepat.",
       "more soon tidak ada; komparatif adverbia pendek memakai -er. Contoh: “sooner”."],
  tip="the + comparative, the + comparative."),
 dict(q="Gap 8: “The (7) ____ you start saving, the (8) ____ you will have…” (gap 8)", opts=["more", "most", "much", "many"], ans=0,
  why=["Benar. the more (money) = makin banyak, komparatif dari much. Contoh: “The more you earn, the more you spend.” = Makin banyak kamu berpenghasilan, makin banyak kamu belanja.",
       "most = paling banyak (superlatif), bukan pasangan the + comparative. Contoh: “the most money” = uang terbanyak.",
       "much bukan komparatif. Contoh: “much money”.",
       "many bukan komparatif dan untuk nomina hitung. Contoh: “many coins”."],
  tip="more = komparatif much/many."),
]
