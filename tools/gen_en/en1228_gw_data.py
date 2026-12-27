# -*- coding: utf-8 -*-
"""Data Grammar+Writing 43 (Inggris B2+, Senin 28 Des 2026): kata depan terikat (dependent prepositions) dan gerund (utama); subjunctive dan pengandaian (pendukung); ellipsis dan substitusi (pendukung). Tema Digital Privacy, Data, and Cybersecurity."""
from html import escape as e

def ex(en, idn): return '<div class="exl"><div>%s</div><div class="gloss tr" lang="id">%s</div></div>' % (en, idn)
def art(head, mean, exs, note):
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head, mean, ''.join(ex(a, b) for a, b in exs), note)

POLA1 = ('<h3 lang="id">Pola utama: kata depan terikat (dependent prepositions) dan bentuk -ing sesudah kata depan</h3>'
 '<p class="instr" lang="id">Level B2 sampai C1. Tema sama dengan Listening 44 dan Vocab 43 hari ini: privasi digital, data pribadi, dan keamanan siber. Tulisan tentang teknologi penuh dengan <b>adjektiva, kata kerja, dan nomina yang selalu berpasangan dengan kata depan tertentu</b> (<i>responsible for, vulnerable to, protect against, consent to, a breach of</i>). Kata depan itu tidak bisa ditebak dari bahasa Indonesia, jadi harus dihafal bersama kata intinya. Aturan tambahan: <b>setelah kata depan, kata kerja berbentuk -ing</b> (gerund), bukan infinitif.</p>'
 '<div class="tw"><table><thead><tr><th>Kelompok</th><th>Pola</th><th>Contoh</th></tr></thead><tbody>'
 '<tr><td lang="id">Adjektiva + kata depan</td><td>responsible for / vulnerable to / aware of / suspicious of / concerned about</td><td>Users are rarely aware of how much data they share.</td></tr>'
 '<tr><td lang="id">Kata kerja + kata depan</td><td>consent to / object to / rely on / insist on / apologise for</td><td>You must consent to the terms before you continue.</td></tr>'
 '<tr><td lang="id">Kata kerja + objek + kata depan</td><td>protect … from / against, prevent … from, accuse … of, warn … about</td><td>Encryption protects messages from being read by strangers.</td></tr>'
 '<tr><td lang="id">Nomina + kata depan</td><td>a breach of / an invasion of / access to / a risk of / a solution to</td><td>Reading private messages is an invasion of privacy.</td></tr>'
 '<tr><td lang="id">Kata depan + -ing</td><td>by / without / before / after / instead of / in spite of + V-ing</td><td>She avoided the scam by phoning her bank.</td></tr>'
 '<tr><td lang="id">to sebagai kata depan</td><td>look forward to / object to / be used to / be committed to + V-ing</td><td>I’m not used to sharing my location with apps.</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('Adjektiva dan nomina + kata depan: responsible for, vulnerable to, a breach of, access to',
  'Setiap adjektiva atau nomina punya kata depan yang <b>biasa</b> (kolokasi). <i>Responsible for</i> (sesuatu) tetapi <i>responsible to</i> (seseorang yang menjadi atasan); <i>aware of</i>, <i>suspicious of</i>, <i>vulnerable to</i>, <i>concerned about</i>, <i>prone to</i>, <i>familiar with</i>, <i>capable of</i>. Nomina: <i>a breach of contract / security</i>, <i>an invasion of privacy</i>, <i>access to data</i>, <i>a risk of fraud</i>, <i>a reason for concern</i>, <i>a solution to the problem</i>. Kata depan salah adalah kesalahan paling sering pada tes tata bahasa B2 dan C1.',
  [('Many users are not aware of the risks attached to free apps.', 'Banyak pengguna tidak menyadari risiko yang melekat pada aplikasi gratis.'), ('Older devices are particularly vulnerable to attack.', 'Perangkat lama sangat rentan terhadap serangan.'), ('Employees should have no access to files that are not relevant to their work.', 'Karyawan tidak boleh punya akses ke berkas yang tidak relevan dengan pekerjaannya.')],
  'Formal: <i>The company was held responsible for the breach of customer confidentiality.</i> Sehari-hari: <i>They got the blame for leaking people’s details.</i> Jangan: <i>vulnerable for attacks</i>, <i>aware about the risk</i>; benar: <i>vulnerable to attacks</i>, <i>aware of the risk</i>.')
 + art('Kata kerja + kata depan, dan kata kerja + objek + kata depan',
  'Beberapa kata kerja butuh kata depan sebelum objek: <i>consent to, object to, rely on, depend on, insist on, apologise for, complain about, benefit from</i>. Kata kerja dengan <b>objek + kata depan</b>: <i>protect somebody from / against something</i>, <i>prevent somebody from + V-ing</i>, <i>accuse somebody of + V-ing</i>, <i>warn somebody about / against</i>, <i>thank somebody for</i>. Setelah kata depan itu, kata kerja berbentuk <b>-ing</b>: <i>prevent hackers from entering</i>, <i>accuse the firm of selling data</i>. Perhatikan kata kerja yang tidak butuh kata depan padahal terjemahan Indonesia memakainya: <i>discuss the plan</i> (bukan <i>discuss about</i>), <i>enter the system</i> (bukan <i>enter into</i>), <i>reach the server</i> (bukan <i>reach to</i>).',
  [('Customers objected to the company’s selling their details to advertisers.', 'Pelanggan keberatan atas tindakan perusahaan menjual rincian mereka kepada pengiklan.'), ('A firewall prevents unauthorised users from entering the network.', 'Firewall mencegah pengguna tanpa izin memasuki jaringan.'), ('The newspaper accused the council of spying on residents.', 'Surat kabar itu menuduh dewan memata-matai warga.')],
  'Formal: <i>The regulator warned operators against retaining data unnecessarily.</i> Sehari-hari: <i>They told firms not to hang on to data they don’t need.</i> Jangan: <i>discuss about the policy</i>, <i>prevent them to enter</i>; benar: <i>discuss the policy</i>, <i>prevent them from entering</i>.')
 + art('Kata depan + -ing, dan to sebagai kata depan',
  'Setelah kata depan, kata kerja berbentuk <b>-ing</b>: <i>by clicking, without asking, before installing, after logging in, instead of using, in spite of knowing</i>. Waspadai <b>to yang merupakan kata depan</b>, bukan penanda infinitif; setelahnya pakai -ing: <i>look forward to hearing, object to being tracked, be used to sharing, be committed to protecting, in addition to storing</i>. Cara cek: bila bisa diganti dengan kata benda (<i>look forward to the meeting</i>), maka to itu kata depan dan butuh -ing. Bandingkan <i>used to + V1</i> (kebiasaan di masa lalu: <i>I used to reuse passwords</i>) dengan <i>be used to + V-ing</i> (terbiasa: <i>I am used to checking permissions</i>).',
  [('You can reduce the risk of fraud by using a different password for each account.', 'Kamu dapat mengurangi risiko penipuan dengan memakai kata sandi berbeda untuk tiap akun.'), ('Many people are not used to reading privacy policies before accepting them.', 'Banyak orang tidak terbiasa membaca kebijakan privasi sebelum menerimanya.'), ('We look forward to working with you on the new security project.', 'Kami menantikan kerja sama dengan Anda dalam proyek keamanan yang baru.')],
  'Formal: <i>We are committed to safeguarding the personal data entrusted to us.</i> Sehari-hari: <i>We’ll look after your data properly.</i> Jangan: <i>look forward to hear from you</i>, <i>by use a password manager</i>; benar: <i>look forward to hearing</i>, <i>by using</i>.')
 + '</div>')

POLA2 = ('<h3 lang="id">Pola pendukung 1: subjunctive dan pengandaian (suggest / insist that, it’s time, would rather)</h3>'
 '<p class="instr" lang="id">Dalam laporan, kebijakan, dan percakapan formal, ada pola yang memakai <b>kata kerja bentuk dasar</b> atau <b>bentuk lampau yang bermakna sekarang</b>. Dua pola ini sering muncul di soal B2 dan C1: <i>suggest / recommend / insist / demand that + subjek + (should) + V1</i> dan <i>it’s (high) time / would rather + subjek + bentuk lampau</i>.</p>'
 '<div class="tw"><table><thead><tr><th>Makna</th><th>Pola</th><th>Contoh</th></tr></thead><tbody>'
 '<tr><td lang="id">Saran, tuntutan, atau rekomendasi</td><td>suggest / recommend / insist / demand / propose + that + subjek + (should) V1</td><td>Experts recommend that users change their passwords regularly.</td></tr>'
 '<tr><td lang="id">Sudah waktunya (belum dilakukan)</td><td>it’s (high / about) time + subjek + V2</td><td>It’s high time companies took privacy seriously.</td></tr>'
 '<tr><td lang="id">Lebih suka orang lain melakukan</td><td>would rather + subjek + V2</td><td>I’d rather you didn’t share my number.</td></tr>'
 '<tr><td lang="id">Lebih suka diri sendiri</td><td>would rather + V1 (than + V1)</td><td>I’d rather pay for an app than give away my data.</td></tr>'
 '<tr><td lang="id">Seolah-olah</td><td>as if / as though + V2 (tidak nyata) atau V1 (mungkin)</td><td>He acts as if nobody were watching.</td></tr>'
 '<tr><td lang="id">Hal penting (adjektiva)</td><td>it is essential / vital / important that + subjek + (should) V1</td><td>It is vital that every user be told what happens to their data.</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('Subjunctive: suggest / recommend / insist / demand that + subjek + V1',
  'Setelah kata kerja saran dan tuntutan (<i>suggest, recommend, advise, propose, insist, demand, request, require</i>) dan adjektiva seperti <i>essential, vital, important, necessary</i>, klausa <i>that</i> memakai <b>kata kerja bentuk dasar (V1)</b> untuk semua subjek, tanpa -s dan tanpa tenses: <i>He suggested that she change her password</i> (bukan <i>changes</i> atau <i>changed</i>). Pasif memakai <i>be + V3</i>: <i>She insisted that the files be deleted</i>. Inggris Britania sering menambahkan <i>should</i>: <i>He suggested that she should change it</i>. Jangan campur: setelah <i>suggest</i> juga bisa <i>-ing</i> (<i>suggest changing</i>), tetapi bukan <i>suggest her to change</i>.',
  [('The auditor recommended that every account be protected by two-step verification.', 'Auditor merekomendasikan agar setiap akun dilindungi verifikasi dua langkah.'), ('Customers demanded that the company delete their data immediately.', 'Pelanggan menuntut agar perusahaan segera menghapus data mereka.'), ('It is essential that passwords not be shared with anyone.', 'Sangat penting bahwa kata sandi tidak dibagikan kepada siapa pun.')],
  'Formal: <i>The committee proposed that the policy be revised.</i> Sehari-hari: <i>They said we should rewrite the policy.</i> Jangan: <i>He insisted that she pays</i>; benar: <i>he insisted that she pay</i> (atau <i>should pay</i>). Jangan: <i>suggest me to</i>; benar: <i>suggest that I</i> atau <i>suggest -ing</i>.')
 + art('It’s time dan would rather: bentuk lampau bermakna sekarang',
  'Setelah <i>it’s (high / about) time</i> dan <i>would rather + subjek lain</i>, kata kerja memakai <b>bentuk lampau (V2)</b> tetapi maknanya <b>sekarang atau masa depan</b>: <i>It’s time we left</i> = sudah waktunya kita pergi. Kata kerja be memakai <i>were</i> untuk semua subjek dalam gaya formal: <i>as if he were</i>. Bila subjeknya sama, <i>would rather + V1</i>: <i>I’d rather stay offline</i>. Pola <i>It’s time to + V1</i> juga benar dan tidak berubah. <i>High</i> atau <i>about</i> menambah penekanan bahwa sudah agak terlambat.',
  [('It is high time the government introduced stronger laws on data protection.', 'Sudah sangat waktunya pemerintah memperkenalkan undang-undang perlindungan data yang lebih kuat.'), ('I would rather you didn’t post photos of my children online.', 'Saya lebih suka kamu tidak mengunggah foto anak-anak saya di dunia maya.'), ('She spoke as if she had never heard of two-step verification.', 'Ia berbicara seolah-olah belum pernah mendengar tentang verifikasi dua langkah.')],
  'Formal: <i>It is high time the matter were resolved.</i> Sehari-hari: <i>It’s about time we sorted this out.</i> Jangan: <i>It’s time we leave</i>; benar: <i>It’s time we left</i> atau <i>It’s time to leave</i>. Jangan: <i>I’d rather you don’t</i>; benar: <i>I’d rather you didn’t</i>.')
 + '</div>')

POLA3 = ('<h3 lang="id">Pola pendukung 2: ellipsis dan substitusi (so, not, do so, one / ones, to)</h3>'
 '<p class="instr" lang="id">Penulis yang baik menghindari pengulangan dengan <b>menghilangkan bagian yang sudah jelas (ellipsis)</b> atau <b>menggantinya dengan kata pengganti (substitusi)</b>. Pola ini membuat tulisan terdengar alami dan sering diuji pada open cloze B2: <i>I hope so / I hope not, do so, the ones, to</i> tanpa kata kerja sesudahnya.</p>'
 '<div class="tw"><table><thead><tr><th>Fungsi</th><th>Pola</th><th>Contoh</th></tr></thead><tbody>'
 '<tr><td lang="id">Menjawab ya atau tidak dengan harapan, dugaan</td><td>I hope / think / believe / suppose + so / not</td><td>“Will it happen again?” “I hope not.”</td></tr>'
 '<tr><td lang="id">Mengganti kata kerja + objek yang sama</td><td>do so / do it / do that</td><td>Users may opt out, but few of them do so.</td></tr>'
 '<tr><td lang="id">Mengganti kata benda terhitung</td><td>one / ones / some / others / the other</td><td>Some apps are safe; others are not.</td></tr>'
 '<tr><td lang="id">Menghilangkan kata kerja yang diulang setelah to</td><td>… to (tanpa kata kerja)</td><td>You may log out if you want to.</td></tr>'
 '<tr><td lang="id">Menghilangkan bagian sama pada dua klausa</td><td>kata kerja bantu saja (do / can / will / have)</td><td>She uses a password manager, and so do I.</td></tr>'
 '<tr><td lang="id">Menghilangkan subjek dan be pada klausa</td><td>while / when / if + V-ing atau V3</td><td>When installing the app, read the permissions.</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('so, not, do so, one / ones, dan others',
  'Setelah <i>hope, think, believe, suppose, expect, be afraid</i>, jawaban singkat memakai <b>so</b> (ya) atau <b>not</b> (tidak): <i>I think so</i>, <i>I hope not</i>. Untuk <i>think</i>, <i>believe</i>, dan <i>suppose</i>, bentuk negatif lazim: <i>I don’t think so</i>. <i>Do so</i> menggantikan seluruh kata kerja + objek yang disebut tadi dan terdengar formal: <i>Users can opt out, but few do so</i>. <i>One / ones</i> menggantikan <b>nomina terhitung</b> yang sudah disebut (<i>a strong password, not a weak one</i>); untuk tak terhitung pakai <i>some</i> atau ulangi nomina. <i>Some … others</i> membagi kelompok: <i>Some people care about privacy; others do not</i>.',
  [('“Is the app free?” “I’m afraid not; you need a subscription.”', '“Apakah aplikasinya gratis?” “Sayang sekali tidak; perlu berlangganan.”'), ('Everyone is allowed to opt out, but very few people actually do so.', 'Semua orang boleh memilih tidak ikut, tetapi sangat sedikit yang benar-benar melakukannya.'), ('Choose a long password rather than a short one.', 'Pilihlah kata sandi yang panjang, bukan yang pendek.')],
  'Formal: <i>Customers may withdraw consent; few choose to do so.</i> Sehari-hari: <i>You can say no, but hardly anyone does.</i> Jangan: <i>I hope so not</i>; benar: <i>I hope not</i>. Jangan: <i>a password strong</i> setelah penggantian; benar: <i>a strong one</i>.')
 + art('Ellipsis: to tanpa kata kerja, dan kata kerja bantu saja',
  'Bila kata kerja sesudah <i>to</i> sudah jelas dari kalimat sebelumnya, cukup tulis <b>to</b>: <i>You can change the settings if you want to</i>. Kata <i>to</i> tetap ada (bukan dihilangkan), tetapi V1 di belakangnya hilang. Dalam dua klausa dengan kata kerja sama, ulangi <b>kata kerja bantu saja</b>: <i>She hasn’t updated her phone, and neither have I</i>, <i>He can read the policy, and so can she</i>, <i>I wasn’t aware of the risk, but my colleague was</i>. Pada klausa waktu atau syarat, subjek dan be boleh dihilangkan bila subjeknya sama: <i>Once installed, the app asks for permissions</i> (= once it is installed).',
  [('Nobody forced me to give my number; I did so because I wanted to.', 'Tidak ada yang memaksa saya memberikan nomor; saya melakukannya karena saya mau.'), ('He doesn’t read the terms, and neither do most of his friends.', 'Ia tidak membaca ketentuannya, dan begitu pula sebagian besar temannya.'), ('Once downloaded, the file should be scanned for malware.', 'Setelah diunduh, berkas itu harus dipindai dari malware.')],
  'Formal: <i>Users who wish to opt out may do so at any time.</i> Sehari-hari: <i>If you want to leave, just do.</i> Jangan: <i>if you want to do it that</i>; benar: <i>if you want to</i>. Jangan: <i>and neither don’t I</i>; benar: <i>and neither do I</i> (tanpa negatif ganda).')
 + '</div>')

CLOZE_TEXT = ("Last spring, a small online shop that sells handmade candles suffered a data breach. Its owner, Priya, felt personally responsible (1) ____ the customers whose details had been exposed, even though the attack had come from a criminal group abroad. The website was closed for two days while engineers searched for the weakness, and Priya wrote to every customer to explain what had happened. “I had always believed that small businesses were too small to be (2) ____ risk,” she told a local newspaper. “I was wrong.” An expert she consulted suggested that she (3) ____ all passwords at once and that two-step verification (4) ____ switched on for every account. Priya agreed. She also admitted that it was high time the shop (5) ____ its privacy policy, because several customers had objected (6) ____ the way their data was described. Others were less critical. “Will it happen again?” one of them asked. “I hope (7) ____,” Priya replied. “I would rather (8) ____ more on security now than lose anyone’s trust again.”")
CLOZE_QS = [
 dict(q="Gap 1: “…felt personally responsible (1) ____ the customers whose details had been exposed…”", opts=["for", "to", "of", "about"], ans=0,
  why=["Benar. responsible for + hal atau orang yang menjadi tanggungan. Contoh: “responsible for the security of the data”.",
       "responsible to + atasan atau pihak yang berwenang (bertanggung jawab kepada). Contoh: “She is responsible to the board.”",
       "responsible of tidak lazim; kata depan yang benar adalah for. Contoh: “in charge of” memang memakai of.",
       "responsible about tidak lazim. Contoh: “concerned about the risk” memakai about."],
  tip="responsible for (sesuatu) vs responsible to (seseorang)."),
 dict(q="Gap 2: “…small businesses were too small to be (2) ____ risk…”", opts=["at", "in", "on", "under"], ans=0,
  why=["Benar. be at risk = berisiko; ungkapan tetap. Contoh: “Children are at risk online.”",
       "in risk tidak dipakai; yang tetap adalah at risk atau in danger. Contoh: “in danger”.",
       "on risk tidak dipakai. Contoh: “on the verge of” (ungkapan lain).",
       "under risk tidak dipakai; under threat atau under pressure benar. Contoh: “under threat”."],
  tip="at risk / at stake / at fault: kata depan at untuk keadaan."),
 dict(q="Gap 3: “An expert suggested that she (3) ____ all passwords at once…”", opts=["change", "changes", "changed", "to change"], ans=0,
  why=["Benar. suggest that + subjek + V1 (subjunctive), tanpa -s. Contoh: “I suggest that he leave.”",
       "changes salah karena subjunctive tidak memakai -s untuk orang ketiga tunggal. Contoh: “She changes it every month” (bukan subjunctive).",
       "changed memberi kesan peristiwa lampau yang sudah terjadi, bukan saran. Contoh: “She changed her password yesterday.”",
       "to change tidak dipakai sesudah suggest that. Contoh: “suggest that she change” atau “suggest changing”."],
  tip="suggest / recommend / insist that + subjek + V1 (atau should + V1)."),
 dict(q="Gap 4: “…and that two-step verification (4) ____ switched on for every account.”", opts=["be", "is", "was", "been"], ans=0,
  why=["Benar. subjunctive pasif: that + subjek + be + V3. Contoh: “She insisted that the files be deleted.”",
       "is bukan subjunctive dan membuat kalimat terdengar sebagai fakta. Contoh: “It is switched on.”",
       "was memakai bentuk lampau, padahal ini saran. Contoh: “It was switched on yesterday.”",
       "been butuh have atau be di depannya. Contoh: “It has been switched on.”"],
  tip="Pasif subjunctive: that + subjek + be + V3."),
 dict(q="Gap 5: “…it was high time the shop (5) ____ its privacy policy…”", opts=["updated", "update", "would update", "to update"], ans=0,
  why=["Benar. it’s (high) time + subjek + V2 (bentuk lampau bermakna sekarang). Contoh: “It’s time we left.”",
       "update (V1) tidak dipakai sesudah it’s high time + subjek. Contoh: “It’s time to update” memakai to.",
       "would update tidak dipakai pada pola ini. Contoh: “It’s high time you went to bed.”",
       "to update tidak dapat mengikuti subjek the shop pada pola ini. Contoh: “It’s high time to update.”"],
  tip="It’s (high) time + subjek + V2; atau It’s time to + V1."),
 dict(q="Gap 6: “…several customers had objected (6) ____ the way their data was described.”", opts=["to", "with", "against", "at"], ans=0,
  why=["Benar. object to + nomina atau -ing. Contoh: “objected to the plan”.",
       "object with tidak lazim. Contoh: “agree with someone”.",
       "object against tidak dipakai; yang benar object to. Contoh: “protest against the decision”.",
       "object at tidak dipakai. Contoh: “aim at” memakai at."],
  tip="object to + nomina atau V-ing; to di sini adalah kata depan."),
 dict(q="Gap 7: “‘Will it happen again?’ one of them asked. ‘I hope (7) ____,’ Priya replied.”", opts=["not", "no", "never", "neither"], ans=0,
  why=["Benar. I hope not = semoga tidak (jawaban singkat). Contoh: “Will it rain?” “I hope not.”",
       "no tidak dipakai sesudah hope sebagai pengganti klausa. Contoh: “I hope so.”",
       "never menyatakan ‘tidak pernah’ dan tidak cocok dengan hope di sini. Contoh: “It will never happen.”",
       "neither dipakai pada persetujuan negatif (neither do I), bukan harapan. Contoh: “I don’t read it, and neither does he.”"],
  tip="hope + so / not; think / believe + so, atau don’t think so."),
 dict(q="Gap 8: “‘I would rather (8) ____ more on security now than lose anyone’s trust again.’”", opts=["spend", "spending", "to spend", "spent"], ans=0,
  why=["Benar. would rather + V1 (+ than + V1) bila subjeknya sama. Contoh: “I’d rather walk than drive.”",
       "spending tidak dipakai sesudah would rather. Contoh: “I prefer spending” memakai prefer.",
       "to spend tidak dipakai sesudah would rather. Contoh: “I would prefer to spend.”",
       "spent dipakai bila subjek berbeda: I’d rather you spent. Contoh: “I’d rather you spent less.”"],
  tip="would rather + V1 (subjek sama); would rather + subjek + V2 (subjek berbeda)."),
]

OPEN_TEXT = ("Many parents worry about their children’s privacy online, and with good reason. A child who shares a photo today may regret (1) ____ so in ten years’ time, because pictures can be copied and stored for ever. Some schools now insist that pupils (2) ____ taught how personal data is collected, and I think it is a sensible idea. Parents should also be (3) ____ of the privacy settings on the apps their children use; some are strict, and (4) ____ are not. Experts recommend that families (5) ____ clear rules, such as asking permission before posting a picture of another person. Not everyone agrees, of course. Some teenagers say they are used to (6) ____ watched, but this does not make surveillance harmless. Parents who talk calmly about these questions usually find that their children are more willing to listen than they expected. In the end, protecting a child’s privacy is a shared responsibility between the family, the school, and the companies that design the apps.")
OPEN_QS = [
 dict(q="Gap 1: “A child who shares a photo today may regret (1) ____ so in ten years’ time…”", ans=["doing"], show="<b>doing</b>",
  e="regret + V-ing = menyesali sesuatu yang sudah dilakukan; do so = substitusi untuk ‘membagikan foto’. Contoh: “She regrets telling him.”", hint="satu kata", tip="regret doing so."),
 dict(q="Gap 2: “Some schools now insist that pupils (2) ____ taught how personal data is collected…”", ans=["be"], show="<b>be</b>",
  e="insist that + subjek + be + V3 (subjunctive pasif). Contoh: “They insist that it be done.”", hint="satu kata", tip="insist that … be V3."),
 dict(q="Gap 3: “Parents should also be (3) ____ of the privacy settings on the apps their children use…”", ans=["aware", "conscious", "mindful"], show="<b>aware</b> (juga: conscious, mindful)",
  e="aware of / conscious of / mindful of + nomina. Contoh: “aware of the risks”.", hint="satu kata", tip="aware of."),
 dict(q="Gap 4: “…some are strict, and (4) ____ are not.”", ans=["others", "some"], show="<b>others</b>",
  e="some … others = sebagian … sebagian lain (substitusi nomina jamak). Contoh: “Some apps are free; others are not.”", hint="satu kata", tip="some … others."),
 dict(q="Gap 5: “Experts recommend that families (5) ____ clear rules…”", ans=["set", "establish", "make", "adopt", "create", "have"], show="<b>set</b> (juga: establish, make, adopt, create)",
  e="recommend that + subjek + (should) V1. Contoh: “recommend that they set a limit”.", hint="satu kata", tip="subjunctive: set (V1), bukan sets."),
 dict(q="Gap 6: “Some teenagers say they are used to (6) ____ watched…”", ans=["being"], show="<b>being</b>",
  e="be used to + V-ing; pasif = being + V3. Contoh: “I’m used to being asked.”", hint="satu kata", tip="used to being watched."),
]
