# -*- coding: utf-8 -*-
"""Data Grammar+Writing 17 (Inggris B2+, Rabu 9 Des 2026): participle clauses (utama), reduced relative clauses dan causative have/get (pendukung). Tema overtourism."""
from html import escape as e

def ex(en, idn): return '<div class="exl"><div>%s</div><div class="gloss tr" lang="id">%s</div></div>' % (en, idn)
def art(head, mean, exs, note):
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head, mean, ''.join(ex(a, b) for a, b in exs), note)

POLA1 = ('<h3 lang="id">Pola utama: participle clauses (klausa partisip)</h3>'
 '<p class="instr" lang="id">Level B2 sampai C1. Tema sama dengan Listening 18 dan Vocab 17 hari ini: overtourism dan travel yang bertanggung jawab. Klausa partisip (<i>V-ing</i>, <i>V3</i>, <i>having + V3</i>) menggantikan klausa keterangan (waktu, sebab, kondisi) supaya kalimat lebih ringkas dan formal. Aturan emas: <b>subjek klausa partisip = subjek klausa utama</b>.</p>'
 '<div class="tw"><table><thead><tr><th>Klausa lengkap</th><th>Klausa partisip</th><th>Catatan</th></tr></thead><tbody>'
 '<tr><td>While we were walking through the old town, we noticed the queues.</td><td>Walking through the old town, we noticed the queues.</td><td lang="id">V-ing: serentak</td></tr>'
 '<tr><td>Because she had booked online, she skipped the queue.</td><td>Having booked online, she skipped the queue.</td><td lang="id">having + V3: kejadian lebih dulu</td></tr>'
 '<tr><td>Because the town was overwhelmed by visitors, it introduced a cap.</td><td>Overwhelmed by visitors, the town introduced a cap.</td><td lang="id">V3: makna pasif</td></tr>'
 '<tr><td>As he did not want to add to the crowds, he stayed away.</td><td>Not wanting to add to the crowds, he stayed away.</td><td lang="id">negatif: not di depan</td></tr>'
 '<tr><td>After they had visited the cathedral, they had lunch.</td><td>After visiting the cathedral, they had lunch.</td><td lang="id">konjungsi + V-ing: after, before, while, on</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('Present participle (V-ing): kegiatan serentak atau sebab',
  'Dipakai bila dua kegiatan terjadi bersamaan atau yang pertama menjadi sebab. Subjek yang sama melakukan keduanya. Bisa diawali konjungsi <i>while, before, after, on/upon</i>.',
  [('Walking through the old town, we noticed how many shops sold only souvenirs.', 'Sambil berjalan di kota tua, kami memperhatikan betapa banyak toko hanya menjual suvenir.'), ('Realising the beach was full, they went hiking instead.', 'Menyadari pantai itu penuh, mereka mendaki saja.'), ('On arriving at the hotel, we found that our room had been given away.', 'Begitu tiba di hotel, kami mendapati kamar kami sudah diberikan ke orang lain.')],
  'Formal: <i>Having reached the summit, the climbers rested.</i> Sehari-hari: <i>When they got to the top, they took a break.</i> Jangan campur subjek: <i>Walking down the street, the cathedral came into view</i> salah (katedral tidak berjalan).')
 + art('Perfect participle (Having + V3 / Having been + V3): kejadian lebih dulu',
  'Dipakai bila kejadian di klausa partisip selesai sebelum kejadian di klausa utama. Aktif: <i>Having + V3</i>; pasif: <i>Having been + V3</i>. Hampir selalu menyiratkan sebab.',
  [('Having booked tickets in advance, we walked straight into the museum.', 'Karena sudah memesan tiket sebelumnya, kami langsung masuk museum.'), ('Having been warned about the crowds, they arrived at dawn.', 'Karena sudah diperingatkan soal keramaian, mereka tiba saat fajar.'), ('Not having planned an itinerary, we simply followed the locals.', 'Karena belum menyusun rencana perjalanan, kami sekadar mengikuti warga.')],
  'Formal: <i>Having considered all the evidence, the council voted for a cap.</i> Sehari-hari: <i>After they’d looked at everything, the council voted for a cap.</i> Salah: <i>Having booked, the tickets were cheap</i> (subjek tiket tidak memesan).')
 + art('Past participle (V3): makna pasif, “dikenai”',
  'Klausa V3 di awal kalimat bermakna pasif: subjek dikenai sesuatu. Setara dengan <i>Because/As + subjek + was/were + V3</i>. Bisa juga <i>Being + V3</i> untuk menekankan proses.',
  [('Overwhelmed by visitors, the town introduced a daily cap.', 'Kewalahan oleh pengunjung, kota itu memberlakukan batas harian.'), ('Built in the twelfth century, the castle attracts thousands every week.', 'Dibangun pada abad kedua belas, kastil itu menarik ribuan orang tiap minggu.'), ('Being priced out of the centre, many families moved away.', 'Karena tersingkir oleh harga dari pusat kota, banyak keluarga pindah.')],
  'Formal: <i>Exhausted by the heat, the tourists sought shade.</i> Sehari-hari: <i>They were worn out by the heat, so they found some shade.</i> Past participle = pasif; jangan tulis <i>Overwhelming by visitors</i>.')
 + art('Dengan konjungsi dan bentuk negatif',
  'Konjungsi tetap bisa dipertahankan untuk kejelasan: <i>while, when, before, after, since, although, once, if</i> + V-ing/V3. Bentuk negatif: <i>Not + V-ing</i> atau <i>Not having + V3</i>.',
  [('Although located in a quiet valley, the village receives over a million visitors a year.', 'Walaupun terletak di lembah yang tenang, desa itu menerima lebih dari satu juta pengunjung per tahun.'), ('Before booking, check whether the hotel is locally owned.', 'Sebelum memesan, periksa apakah hotel itu dimiliki warga setempat.'), ('Not wanting to add to the crowds, she visited in November.', 'Tidak ingin menambah keramaian, ia berkunjung pada November.')],
  'Formal: <i>Once approved, the levy will apply to all overnight stays.</i> Sehari-hari: <i>Once they approve it, the charge applies to everyone who stays.</i> Hindari klausa partisip bila subjeknya berbeda dan membingungkan: <i>The bus being late, we missed the train</i> (absolute construction, formal dan jarang).')
 + '</div>')

POLA2 = ('<h3 lang="id">Pola pendukung 1: reduced relative clauses</h3>'
 '<p class="instr" lang="id">Klausa relatif bisa diperpendek dengan membuang pronomina relatif (<i>who, which, that</i>) dan kata kerja <i>be</i>. Hasilnya adalah frasa V-ing, V3, atau frasa preposisi setelah nomina. Ini sering muncul di tulisan akademik dan teks berita karena padat.</p>'
 '<div class="tw"><table><thead><tr><th>Klausa relatif lengkap</th><th>Versi singkat</th><th>Jenis</th></tr></thead><tbody>'
 '<tr><td>The tourists who are queuing outside are from a cruise ship.</td><td>The tourists queuing outside are from a cruise ship.</td><td lang="id">aktif: V-ing</td></tr>'
 '<tr><td>The ban that was introduced last year has reduced traffic.</td><td>The ban introduced last year has reduced traffic.</td><td lang="id">pasif: V3</td></tr>'
 '<tr><td>The hotel that is next to the station is cheap.</td><td>The hotel next to the station is cheap.</td><td lang="id">frasa preposisi</td></tr>'
 '<tr><td>Lisbon, which is the capital of Portugal, is packed in summer.</td><td>Lisbon, the capital of Portugal, is packed in summer.</td><td lang="id">apositif (non-defining)</td></tr>'
 '<tr><td>The café (that) we visited was run by a family.</td><td>The café we visited was run by a family.</td><td lang="id">relatif objek: that dibuang</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('Aktif dan pasif: V-ing dan V3 setelah nomina',
  'Aktif (kebiasaan atau kejadian berlangsung) → V-ing; pasif → V3. Pembuangan pronomina boleh bila pronomina itu <b>subjek</b> klausa relatif.',
  [('Visitors arriving after four are admitted free of charge.', 'Pengunjung yang tiba setelah pukul empat masuk gratis.'), ('The restrictions imposed last summer are still in force.', 'Pembatasan yang diberlakukan musim panas lalu masih berlaku.'), ('Residents living near the harbour complain about the noise.', 'Warga yang tinggal dekat pelabuhan mengeluh soal kebisingan.')],
  'Formal: <i>Passengers wishing to cancel should contact the office.</i> Sehari-hari: <i>If you want to cancel, call the office.</i> Tidak bisa dipersingkat untuk kejadian tunggal lampau: <i>The man who stole my wallet …</i> bukan <i>The man stealing my wallet</i> (artinya berbeda).')
 + art('Relatif objek (contact clause) dan frasa preposisi',
  'Bila pronomina relatif adalah <b>objek</b>, <i>that/which/whom</i> boleh dibuang (contact clause). Frasa preposisi dan apositif juga memadatkan informasi tanpa kata kerja.',
  [('The district most visitors never see is where the best food is.', 'Distrik yang tidak pernah dilihat kebanyakan pengunjung adalah tempat makanan terbaik berada.'), ('The guide, a retired teacher, knows every street.', 'Pemandu itu, seorang guru pensiunan, mengenal setiap jalan.'), ('The hotel on the hill has a view of the whole bay.', 'Hotel di atas bukit itu memiliki pemandangan seluruh teluk.')],
  'Formal: <i>The report, published in March, criticised the policy.</i> Sehari-hari: <i>The report that came out in March slammed the policy.</i> Pada klausa non-defining, koma tetap dipakai di kedua sisi apositif.')
 + '</div>')

POLA3 = ('<h3 lang="id">Pola pendukung 2: causative have/get something done</h3>'
 '<p class="instr" lang="id">Causative dipakai bila subjek <b>tidak melakukan sendiri</b> tetapi menyuruh, mengatur, atau mengalami sesuatu yang dikerjakan orang lain. Pola utamanya <i>have/get + objek + V3</i>. Dalam konteks wisata sering muncul dengan layanan (hotel, bagasi, visa) atau kejadian buruk (dompet dicuri).</p>'
 '<div class="tw"><table><thead><tr><th>Fungsi</th><th>Pola</th><th>Contoh</th></tr></thead><tbody>'
 '<tr><td lang="id">menyuruh/mengatur layanan</td><td>have/get + objek + V3</td><td>We had our bags carried to the room.</td></tr>'
 '<tr><td lang="id">pengalaman buruk</td><td>have/get + objek + V3</td><td>She had her wallet stolen on the train.</td></tr>'
 '<tr><td lang="id">menyuruh orang (formal)</td><td>have + orang + V1</td><td>The hotel had the porter carry the bags.</td></tr>'
 '<tr><td lang="id">membujuk orang (santai)</td><td>get + orang + to V1</td><td>I got my friend to book the tickets.</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('have/get + objek + V3 (something done)',
  '<i>Have</i> lebih formal dan netral; <i>get</i> lebih santai dan sering menyiratkan usaha atau urgensi. Subjek bukan pelaku. Untuk kejadian buruk, causative bermakna “mengalami”.',
  [('We had our passports checked at the border.', 'Paspor kami diperiksa di perbatasan.'), ('I need to get my visa renewed before the trip.', 'Saya perlu memperpanjang visa sebelum perjalanan.'), ('The hotel is having its façade repainted.', 'Hotel itu sedang mengecat ulang fasadnya.')],
  'Formal: <i>The council had the beach cleaned.</i> Sehari-hari: <i>They got the beach cleaned up.</i> Salah: <i>We had cleaned our room</i> (artinya past perfect, bukan menyuruh). Bandingkan dengan pasif kontinu: <i>The harbour is being redeveloped.</i>')
 + art('have + orang + V1 dan get + orang + to V1',
  'Bila pelaku disebut: <i>have someone do</i> (tanpa to) atau <i>get someone to do</i> (dengan to). Keduanya berarti menyuruh atau membujuk seseorang mengerjakan sesuatu.',
  [('The manager had a technician look at the air conditioning.', 'Manajer meminta seorang teknisi memeriksa AC.'), ('She got the hotel to move her to a quieter room.', 'Ia berhasil membujuk hotel memindahkannya ke kamar yang lebih tenang.')],
  'Formal: <i>I should like to have the receipt sent to my office.</i> Sehari-hari: <i>Can you get them to send the receipt?</i> Jangan: <i>have someone to do</i> atau <i>get someone do</i>.')
 + '</div>')

CLOZE_TEXT = ("Few places illustrate the problems of mass tourism better than Barcelona. The pressure is felt most strongly in summer, when the narrow streets of the Gothic Quarter can barely hold the crowds. (1) ____ more than twelve million visitors a year, the city has seen its historic centre transformed. Streets once (2) ____ by local families are now lined with souvenir shops, and rents have risen so sharply that many residents have been (3) ____ out of their neighbourhoods. Not (4) ____ to ignore the anger, the authorities banned new tourist apartments in the centre last year. Residents (5) ____ near the beach, however, argue that the measures have come too late. Having (6) ____ for decades from noise and rubbish, they now want visitor numbers capped. A recent survey (7) ____ by the city council found that two out of three locals believed the situation was getting worse. Supporters of tourism point out that the sector provides thousands of jobs, but even they accept that something has to be (8) ____ .")
CLOZE_QS = [
 dict(q="Gap 1: “(1) ____ more than twelve million visitors a year, the city has seen…”", opts=["Welcoming", "Welcomed", "Having welcome", "To welcome"], ans=0,
  why=["Benar. Present participle: kota melakukan kegiatan menerima pengunjung dan melihat dampaknya. Contoh: “Welcoming guests every day, the hotel never sleeps.” = Menyambut tamu setiap hari, hotel itu tak pernah tidur.", "Welcomed bermakna pasif (kota dikenai sambutan). Contoh: “Welcomed by the mayor, the guests sat down.” = Disambut wali kota, para tamu duduk.", "Having welcome tidak berbentuk benar (harus Having welcomed). Contoh: “Having welcomed the guests, she left.” = Setelah menyambut tamu, ia pergi.", "To welcome menyatakan tujuan, bukan kondisi. Contoh: “To welcome guests, they cleaned the hall.” = Untuk menyambut tamu, mereka membersihkan aula."],
  tip="Subjek (the city) melakukan kegiatan → V-ing."),
 dict(q="Gap 2: “Streets once (2) ____ by local families are now lined with souvenir shops”", opts=["inhabited", "inhabiting", "inhabit", "being inhabit"], ans=0,
  why=["Benar. Reduced relative pasif: streets (that were) inhabited by families. Contoh: “The house owned by my uncle is for sale.” = Rumah yang dimiliki paman saya dijual.", "inhabiting bermakna aktif: jalan yang menghuni, tidak masuk akal. Contoh: “families inhabiting the area” (aktif dengan subjek keluarga).", "inhabit adalah bentuk dasar; tidak bisa langsung setelah nomina. Contoh: “Families inhabit the area.” (kalimat lengkap).", "being inhabit salah bentuk (harus being inhabited). Contoh: “Being inhabited by monks, the island is quiet.” = Karena dihuni biarawan, pulau itu tenang."],
  tip="Setelah nomina benda + oleh pelaku → V3."),
 dict(q="Gap 3: “…many residents have been (3) ____ out of their neighbourhoods.”", opts=["priced", "pricing", "price", "prices"], ans=0,
  why=["Benar. have been + V3 (pasif perfect): priced out = tersingkir karena harga. Contoh: “Young buyers are being priced out of the market.” = Pembeli muda tersingkir dari pasar karena harga.", "pricing = V-ing; setelah have been butuh V3 (atau V-ing untuk kontinu, tanpa out of). Contoh: “They have been pricing the rooms.” = Mereka sedang menetapkan harga kamar.", "price adalah bentuk dasar; setelah have been tidak bisa. Contoh: “They price the rooms high.” = Mereka memasang harga kamar tinggi.", "prices adalah bentuk –s; tidak cocok setelah have been. Contoh: “The hotel prices are high.” = Harga hotel tinggi."],
  tip="have been + V3 = pasif perfect; priced out = tersingkir."),
 dict(q="Gap 4: “Not (4) ____ to ignore the anger, the authorities banned new tourist apartments…”", opts=["wishing", "wished", "wish", "having wish"], ans=0,
  why=["Benar. Bentuk negatif Not + V-ing; subjek authorities yang tidak ingin. Contoh: “Not wishing to disturb them, she left quietly.” = Tidak ingin mengganggu mereka, ia pergi diam-diam.", "wished = V3 bermakna pasif; tidak cocok untuk subjek yang berkehendak. Contoh: “Not wished by anyone, the plan failed.” (pasif).", "wish adalah bentuk dasar. Contoh: “They wish to avoid trouble.” (kalimat lengkap).", "having wish salah bentuk (harus having wished). Contoh: “Not having wished for this, he refused.”"],
  tip="Not + V-ing; subjek yang sama dengan klausa utama."),
 dict(q="Gap 5: “Residents (5) ____ near the beach, however, argue…”", opts=["living", "lived", "live", "to live"], ans=0,
  why=["Benar. Reduced relative aktif: residents (who are) living near the beach. Contoh: “People living nearby complained.” = Orang yang tinggal di dekat sana mengeluh.", "lived dibaca sebagai V3; tidak lazim setelah residents di sini. Contoh: “the life lived by locals” (pasif).", "live adalah bentuk dasar; butuh klausa relatif lengkap (who live). Contoh: “Residents who live near the beach complain.”", "to live bermakna tujuan atau akan. Contoh: “Residents to live nearby will be moved.” (akan tinggal)."],
  tip="Pola aktif yang sedang atau biasa berlaku → V-ing."),
 dict(q="Gap 6: “Having (6) ____ for decades from noise and rubbish, they now want visitor numbers capped.”", opts=["suffered", "suffering", "suffer", "been suffered"], ans=0,
  why=["Benar. Perfect participle: Having + V3 (suffered). Contoh: “Having waited for hours, we left.” = Setelah menunggu berjam-jam, kami pergi.", "Having suffering salah; setelah having harus V3. Contoh: “Having suffered” bukan “having suffering”.", "Having suffer salah; butuh V3. Contoh: “Having suffered” (benar).", "been suffered tidak masuk akal (suffer tidak bisa dipasifkan seperti ini). Contoh: “Having been warned” (pasif yang benar)."],
  tip="Having + V3 (aktif); Having been + V3 (pasif)."),
 dict(q="Gap 7: “A recent survey (7) ____ by the city council found that…”", opts=["commissioned", "commissioning", "commission", "having commissioned"], ans=0,
  why=["Benar. Reduced relative pasif: a survey (that was) commissioned by the council. Contoh: “The report published yesterday is long.” = Laporan yang diterbitkan kemarin panjang.", "commissioning bermakna aktif: survei yang memesan; keliru karena survei tidak memesan. Contoh: “The council commissioning the survey …” (dewan yang memesan).", "commission adalah bentuk dasar; butuh klausa relatif lengkap. Contoh: “A survey that they commission …”", "having commissioned berarti pelaku adalah survei; keliru. Contoh: “Having commissioned a survey, the council waited.” (subjek dewan)."],
  tip="Nomina + by + pelaku → V3."),
 dict(q="Gap 8: “…even they accept that something has to be (8) ____ .”", opts=["addressed", "addressing", "address", "addresses"], ans=0,
  why=["Benar. has to be + V3 (pasif dengan modal semi): has to be addressed = harus ditangani. Contoh: “The problem has to be solved.” = Masalah itu harus dipecahkan.", "addressing salah setelah has to be pasif; V-ing akan kontinu. Contoh: “is being addressed” (pasif kontinu).", "address bentuk dasar; setelah be butuh V3. Contoh: “They must address it.” (aktif).", "addresses bentuk -s; tidak cocok setelah be. Contoh: “She addresses the crowd.”"],
  tip="have to be + V3 = pasif dengan kewajiban."),
]
