# -*- coding: utf-8 -*-
"""Data Grammar+Writing 13 (Inggris B2+, Senin 7 Des 2026): inversion for emphasis dan cleft sentences, tema consumption/greenwashing."""
from html import escape as e

def ex(en, idn): return '<div class="exl"><div>%s</div><div class="gloss tr" lang="id">%s</div></div>' % (en, idn)
def art(head, mean, exs, note):
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head, mean, ''.join(ex(a, b) for a, b in exs), note)

POLA1 = ('<h3 lang="id">Pola utama: inversion for emphasis (inversi untuk penekanan)</h3>'
 '<p class="instr" lang="id">Level B2 ke atas. Tema sama dengan Listening 14 dan Vocab 13 hari ini: konsumsi berkelanjutan dan greenwashing. Bila kalimat diawali kata keterangan negatif atau pembatas (never, rarely, not only, hardly, only when), urutan subjek dan kata kerja bantu <b>dibalik</b> seperti pada pertanyaan. Efeknya formal, kuat, dan sering muncul di tulisan akademik, pidato, dan soal ujian.</p>'
 '<div class="tw"><table><thead><tr><th>Kalimat biasa</th><th>Inversi</th><th>Catatan</th></tr></thead><tbody>'
 '<tr><td>I have never seen such waste.</td><td>Never have I seen such waste.</td><td lang="id">kata bantu + subjek + V3</td></tr>'
 '<tr><td>She rarely checks the label.</td><td>Rarely does she check the label.</td><td lang="id">tanpa kata bantu: pakai do/does/did</td></tr>'
 '<tr><td>The firm not only lied, it also hid the data.</td><td>Not only did the firm lie, but it also hid the data.</td><td lang="id">inversi hanya di klausa pertama</td></tr>'
 '<tr><td>We had hardly arrived when the sale ended.</td><td>Hardly had we arrived when the sale ended.</td><td lang="id">hardly/scarcely … when; no sooner … than</td></tr>'
 '<tr><td>Customers complained and only then did it change.</td><td>Only when customers complained did the firm change.</td><td lang="id">only + keterangan waktu: inversi di klausa utama</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('Never / rarely / seldom / little + kata bantu + subjek',
  'Kata keterangan frekuensi negatif di awal kalimat menuntut kata bantu sebelum subjek. Tanpa kata bantu (present simple atau past simple), pakai <i>do/does/did</i> dan kata kerja kembali ke bentuk dasar.',
  [('Never have I seen such a misleading label.', 'Belum pernah saya melihat label sesesat ini.'), ('Rarely do shoppers read the small print.', 'Jarang sekali pembeli membaca tulisan kecilnya.'), ('Little did they know that the report was about to leak.', 'Mereka sama sekali tidak tahu bahwa laporan itu akan bocor.')],
  'Formal: <i>Seldom has a campaign attracted so much criticism.</i> Sehari-hari: <i>I’ve never seen such a misleading label.</i> Jangan tulis <i>Never I have seen</i> atau <i>Rarely shoppers do read</i>.')
 + art('Not only … but (also)',
  'Klausa pertama diinversi; klausa kedua memakai urutan biasa dan sering diawali <i>but … also</i>. Bila kalimat ini diawali kata kerja be, kata kerja be dipindah ke depan subjek.',
  [('Not only did the brand mislead customers, but it also ignored official warnings.', 'Merek itu tidak hanya menyesatkan pelanggan, tetapi juga mengabaikan peringatan resmi.'), ('Not only is the coat expensive, but it is also poorly made.', 'Mantel itu tidak hanya mahal, tetapi juga dibuat asal-asalan.'), ('Not only have prices risen, but quality has fallen.', 'Harga tidak hanya naik, kualitas juga turun.')],
  'Formal: <i>Not only does this practice damage the environment, it also undermines public trust.</i> Sehari-hari: <i>The firm lied and hid the data as well.</i> Jangan membalik klausa kedua: <i>but also did it</i> salah.')
 + art('Hardly / scarcely … when; no sooner … than',
  'Dua kejadian beruntun di masa lampau: kejadian pertama memakai past perfect (inversi), kejadian kedua past simple. Pasangannya tetap: hardly/scarcely/barely … <b>when</b>, no sooner … <b>than</b>.',
  [('Hardly had the new range gone on sale when it sold out.', 'Begitu lini baru dijual, langsung habis.'), ('No sooner had she opened the parcel than she realised it was fake.', 'Begitu ia membuka paketnya, ia sadar itu palsu.'), ('Scarcely had the ad aired when complaints began.', 'Baru saja iklan tayang, keluhan sudah berdatangan.')],
  'Formal: <i>Barely had the report appeared when the minister resigned.</i> Sehari-hari: <i>As soon as the report came out, the minister resigned.</i> Salah: <i>No sooner … when</i>; benar: <i>no sooner … than</i>.')
 + art('Only + keterangan (only when / only after / only by) dan not until',
  'Setelah <i>only</i> + keterangan waktu atau cara di awal kalimat, klausa utama diinversi, bukan klausa <i>only when</i>-nya. Pola serupa: <i>Not until … did …</i>.',
  [('Only when customers complained did the company change its label.', 'Hanya ketika pelanggan mengeluh, perusahaan itu mengubah labelnya.'), ('Only by buying less can we reduce waste.', 'Hanya dengan membeli lebih sedikit kita bisa mengurangi sampah.'), ('Not until the audit was published did the truth emerge.', 'Baru setelah audit diterbitkan, kebenarannya terungkap.')],
  'Formal: <i>Only after a thorough investigation was the claim withdrawn.</i> Sehari-hari: <i>They didn’t withdraw the claim until they’d been investigated.</i> Klausa waktu tetap urutan biasa: <i>Only when customers complained</i> (customers + verb), lalu <i>did the firm change</i>.')
 + art('Under no circumstances / at no time / in no way',
  'Frasa negatif lain di awal kalimat juga memicu inversi, terutama pada tulisan formal dan peringatan.',
  [('Under no circumstances should you trust a label without a certificate.', 'Dalam keadaan apa pun jangan percaya label tanpa sertifikat.'), ('At no time did the manager mention the offsets.', 'Sama sekali tidak pernah manajer itu menyebut offset.'), ('In no way is this product biodegradable.', 'Produk ini sama sekali tidak biodegradable.')],
  'Formal: <i>On no account may the packaging be reused.</i> Sehari-hari: <i>Don’t ever trust a label without a certificate.</i>')
 + '</div>')

POLA2 = ('<h3 lang="id">Pola pendukung 1: cleft sentences (kalimat belah)</h3>'
 '<p class="instr" lang="id">Cleft sentence memecah satu klausa menjadi dua bagian supaya satu informasi mendapat penekanan. Dua jenis utama: <b>it-cleft</b> (<i>It is/was … that/who …</i>) dan <b>wh-cleft</b> (<i>What … is/was …</i>).</p>'
 '<div class="tw"><table><thead><tr><th>Kalimat biasa</th><th>Cleft</th><th>Jenis</th></tr></thead><tbody>'
 '<tr><td>The label misled me.</td><td>It was the label that misled me.</td><td lang="id">it-cleft (subjek ditekankan)</td></tr>'
 '<tr><td>I bought the jacket in March.</td><td>It was in March that I bought the jacket.</td><td lang="id">it-cleft (keterangan ditekankan)</td></tr>'
 '<tr><td>Hidden costs annoy me.</td><td>What annoys me is the hidden costs.</td><td lang="id">wh-cleft</td></tr>'
 '<tr><td>The firm hid the figures.</td><td>What the firm did was (to) hide the figures.</td><td lang="id">wh-cleft dengan did</td></tr>'
 '<tr><td>I want a clear label.</td><td>All I want is a clear label.</td><td lang="id">all-cleft</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('It-cleft: It is/was + yang ditekankan + that/who + sisa kalimat',
  'Bagian yang ingin ditekankan ditaruh setelah <i>It is/was</i>. Untuk orang boleh pakai <i>who</i> atau <i>that</i>; untuk benda atau keterangan pakai <i>that</i>. Kata kerja be mengikuti waktu kalimat (is/was).',
  [('It was the fast-fashion industry that created this problem.', 'Industri fast fashion-lah yang menciptakan masalah ini.'), ('It is consumers who can change the market.', 'Konsumenlah yang dapat mengubah pasar.'), ('It wasn’t until last year that the law changed.', 'Baru tahun lalu hukumnya berubah.')],
  'Formal: <i>It is transparency that builds trust.</i> Sehari-hari: <i>It’s the price that puts people off.</i> Salah: <i>It was the label what misled me</i>; benar: <i>that</i>.')
 + art('Wh-cleft: What … is/was …',
  'Klausa <i>What …</i> berfungsi sebagai subjek; informasi yang ditekankan ada setelah <i>is/was</i>. Sering dipakai untuk menyatakan keluhan, opini, atau kesimpulan. Bisa dibalik: <i>The lack of transparency is what annoys me.</i>',
  [('What really worries me is the lack of evidence.', 'Yang sungguh mengkhawatirkan saya adalah kurangnya bukti.'), ('What the firm did was hide the figures.', 'Yang dilakukan perusahaan itu adalah menyembunyikan angka-angkanya.'), ('All I want is a label that tells the truth.', 'Yang saya inginkan hanyalah label yang jujur.')],
  'Formal: <i>What is needed is a legally binding standard.</i> Sehari-hari: <i>The thing that bugs me is the price.</i> Setelah <i>What … did was</i> boleh dengan atau tanpa <i>to</i>.')
 + '</div>')

POLA3 = ('<h3 lang="id">Pola pendukung 2: inversi dengan so / neither / nor dan so … that</h3>'
 '<p class="instr" lang="id">Pola pendek yang sering muncul di percakapan dan esai: setuju atau menambahkan informasi pada pernyataan sebelumnya. Inversi bersyarat (<i>Had I known</i>, <i>Were it not for</i>) sudah dibahas di kelas conditionals (Grammar+Writing 7).</p>'
 '<div class="tw"><table><thead><tr><th>Fungsi</th><th>Pola</th><th>Contoh</th></tr></thead><tbody>'
 '<tr><td lang="id">setuju (positif)</td><td>So + kata bantu + subjek</td><td>“I buy second-hand.” “So do I.”</td></tr>'
 '<tr><td lang="id">setuju (negatif)</td><td>Neither/Nor + kata bantu + subjek</td><td>“I don’t trust the label.” “Neither do I.”</td></tr>'
 '<tr><td lang="id">akibat berlebihan</td><td>So/Such … that, di awal kalimat dengan inversi</td><td>So misleading was the advert that it was withdrawn.</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('So do I / Neither do I',
  'Kata bantu mengikuti kalimat pertama: be → am/is/are, have → have/has, kata kerja biasa → do/does/did, modal → modal yang sama.',
  [('She has cut down on meat, and so have I.', 'Dia sudah mengurangi daging, begitu juga saya.'), ('He doesn’t buy fast fashion. Neither does his sister.', 'Dia tidak membeli fast fashion. Saudarinya pun tidak.'), ('I can’t afford organic food, nor can my flatmates.', 'Saya tidak mampu beli makanan organik, teman serumah saya pun tidak.')],
  'Formal: <i>The first firm withdrew the claim, as did the second.</i> Sehari-hari: <i>Me too. / Me neither.</i> Salah: <i>So I do</i> dengan arti “saya juga”; yang benar: <i>So do I</i>.')
 + art('So + adjektiva + be + subjek + that …',
  'Inversi dipakai ketika <i>so/such</i> diletakkan di awal untuk penekanan pada tingkat atau akibat.',
  [('So great was the demand that the store ran out of stock.', 'Permintaan begitu besar sehingga toko kehabisan stok.'), ('Such was the anger that the company apologised publicly.', 'Kemarahan begitu besar sehingga perusahaan meminta maaf secara terbuka.')],
  'Formal/tulis: <i>So severe was the damage that production stopped.</i> Sehari-hari: <i>The damage was so bad that production stopped.</i>')
 + '</div>')

CLOZE_TEXT = ("Over the past decade, a (1) ____ number of brands have started to describe their products as sustainable. Rarely (2) ____ shoppers stop to ask what those words actually mean, and critics argue that this is exactly what many companies are counting on. Packaging often features leaves, globes and the word “natural”, yet none of these symbols is regulated in most countries. Not only (3) ____ some firms exaggerated small improvements, but they have also (4) ____ important facts, such as how much carbon their factories still produce. No sooner had one scandal been exposed (5) ____ another appeared. What really worries campaigners (6) ____ that regulators have been slow to act. It was only last year (7) ____ the first fines for misleading environmental claims were issued in several countries. Only when customers (8) ____ proof will companies be forced to change. Until then, experts advise us to read labels carefully and to buy fewer, better things that will last.")
CLOZE_QS = [
 dict(q="Gap 1: “a (1) ____ number of brands”", opts=["growing", "expanding", "enlarging", "lengthening"], ans=0,
  why=["Benar. a growing number of = semakin banyak. Contoh: “A growing number of people are choosing second-hand clothes.” = Semakin banyak orang memilih pakaian bekas.", "expanding dipakai untuk benda yang membesar (pasar, wilayah), bukan “number of”. Contoh: “an expanding market” = pasar yang meluas.", "enlarge = memperbesar ukuran fisik. Contoh: “enlarge a photo” = memperbesar foto.", "lengthening dipakai untuk panjang atau durasi. Contoh: “the lengthening queue” = antrean yang memanjang."],
  tip="a growing/increasing number of + noun jamak."),
 dict(q="Gap 2: “Rarely (2) ____ shoppers stop to ask…”", opts=["do", "are", "does", "have"], ans=0,
  why=["Benar. Rarely di awal menuntut inversi: Rarely + do + subjek + kata kerja dasar. Contoh: “Rarely do we eat out.” = Jarang sekali kami makan di luar.", "are + stop salah: setelah are butuh -ing atau pasif. Contoh: “Rarely are they asked.” (pasif).", "does tidak cocok dengan subjek jamak shoppers. Contoh: “Rarely does she complain.” = Jarang sekali dia mengeluh.", "have + stop salah: setelah have butuh V3 (stopped). Contoh: “Rarely have they stopped.”"],
  tip="Present simple + inversi → do/does + kata kerja dasar."),
 dict(q="Gap 3: “Not only (3) ____ some firms exaggerated small improvements…”", opts=["have", "do", "are", "has"], ans=0,
  why=["Benar. Teks memakai present perfect (exaggerated = V3), jadi have. Contoh: “Not only have prices risen, but wages have fallen.” = Harga tidak hanya naik, upah juga turun.", "do + exaggerated salah: setelah do butuh kata kerja dasar. Contoh: “Not only do they exaggerate…”", "are + exaggerated mengubahnya menjadi pasif yang tidak cocok. Contoh: “Not only are prices rising…”", "has tidak cocok dengan some firms (jamak). Contoh: “Not only has the firm lied…”"],
  tip="Lihat bentuk kata kerja sesudah celah (V3 → have/has, V1 → do/does)."),
 dict(q="Gap 4: “…they have also (4) ____ important facts”", opts=["omitted", "admitted", "committed", "permitted"], ans=0,
  why=["Benar. omit = menghilangkan atau tidak menyebutkan. Contoh: “The report omitted two key facts.” = Laporan itu melewatkan dua fakta penting.", "admit = mengaku; tidak cocok dengan makna menyembunyikan. Contoh: “She admitted the mistake.” = Dia mengakui kesalahannya.", "commit dipakai untuk kejahatan atau komitmen. Contoh: “commit a crime” = melakukan kejahatan.", "permit = mengizinkan. Contoh: “The law permits it.” = Hukum mengizinkannya."],
  tip="Hati-hati dengan kata bentuk mirip (omit/admit/commit/permit): beda arti total."),
 dict(q="Gap 5: “No sooner had one scandal been exposed (5) ____ another appeared.”", opts=["than", "when", "that", "then"], ans=0,
  why=["Benar. Pasangan tetap: no sooner … than. Contoh: “No sooner had I left than it rained.” = Begitu saya pergi, hujan turun.", "when berpasangan dengan hardly/scarcely, bukan no sooner. Contoh: “Hardly had I left when it rained.”", "that dipakai pada pola so/such … that atau it-cleft. Contoh: “So tired was he that he fell asleep.”", "then bukan konjungsi. Contoh: “He left, and then it rained.”"],
  tip="no sooner … THAN; hardly/scarcely … WHEN."),
 dict(q="Gap 6: “What really worries campaigners (6) ____ that regulators have been slow to act.”", opts=["is", "are", "does", "has"], ans=0,
  why=["Benar. Wh-cleft: What + klausa + is + yang ditekankan. Contoh: “What annoys me is the noise.” = Yang mengganggu saya adalah kebisingan.", "are tidak dipakai karena klausa “What …” dihitung tunggal. Contoh: “What I need is two more days.”", "does + that-klausa tidak membentuk wh-cleft. Contoh: “What does she need?” (pertanyaan).", "has + that-klausa salah. Contoh: “What has happened is that…” (arti lain, tetap butuh is setelahnya)."],
  tip="What-klausa sebagai subjek diikuti is/was."),
 dict(q="Gap 7: “It was only last year (7) ____ the first fines … were issued”", opts=["that", "what", "whose", "whom"], ans=0,
  why=["Benar. It-cleft: It was + keterangan waktu + that + klausa. Contoh: “It was in 2019 that she moved.” = Baru pada 2019 dia pindah.", "what tidak dipakai di it-cleft. Contoh: “It was the price that surprised me.” (bukan what).", "whose menunjukkan kepemilikan. Contoh: “the firm whose label was banned” = perusahaan yang labelnya dilarang.", "whom adalah objek orang. Contoh: “the man whom I met” = pria yang saya temui."],
  tip="It-cleft hampir selalu memakai that (atau who untuk orang)."),
 dict(q="Gap 8: “Only when customers (8) ____ proof will companies be forced to change.”", opts=["demand", "will demand", "would demand", "demanding"], ans=0,
  why=["Benar. Klausa waktu setelah only when memakai present simple untuk masa depan; inversi ada di klausa utama (will companies). Contoh: “Only when she arrives will we start.” = Hanya ketika dia tiba, kita mulai.", "will tidak dipakai dalam klausa waktu. Contoh: “When she arrives, we’ll start.” (bukan when she will arrive).", "would demand menyiratkan masa lampau atau hipotesis. Contoh: “They said they would demand proof.”", "demanding tidak punya kata bantu sehingga bukan kalimat lengkap. Contoh: “customers demanding proof” (frasa)."],
  tip="Setelah only when/after/if, klausa waktu urutan biasa dan present simple; klausa utama diinversi."),
]
