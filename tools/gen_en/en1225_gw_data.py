# -*- coding: utf-8 -*-
"""Data Grammar+Writing 41 (Inggris B2+, Jumat 25 Des 2026): artikel dan penentu, the + adjektiva (utama); modal kewajiban, larangan, dan saran (pendukung); klausa nomina dan pertanyaan tidak langsung (pendukung). Tema Public Health, Mental Wellbeing, and Access to Healthcare."""
from html import escape as e

def ex(en, idn): return '<div class="exl"><div>%s</div><div class="gloss tr" lang="id">%s</div></div>' % (en, idn)
def art(head, mean, exs, note):
    return '<article class="gp"><h4 class="gph">%s</h4><p class="mean" lang="id">%s</p><div class="exs">%s</div><p class="note" lang="id">%s</p></article>' % (head, mean, ''.join(ex(a, b) for a, b in exs), note)

POLA1 = ('<h3 lang="id">Pola utama: artikel dan penentu (a / an / the / tanpa artikel) dan the + adjektiva untuk kelompok orang</h3>'
 '<p class="instr" lang="id">Level B2 sampai C1. Tema sama dengan Listening 42 dan Vocab 41 hari ini: kesehatan masyarakat, kesehatan mental, dan akses layanan kesehatan. Tulisan tentang kesehatan penuh dengan <b>nomina umum dan tak terhitung</b> (health, healthcare, medicine, research, advice, information) dan <b>kelompok orang</b> (the elderly, the sick, the poor). Artikel yang salah adalah kesalahan paling sering pada penulis dari Indonesia, karena bahasa Indonesia tidak memakai artikel.</p>'
 '<div class="tw"><table><thead><tr><th>Situasi</th><th>Artikel</th><th>Contoh</th></tr></thead><tbody>'
 '<tr><td lang="id">Menyebut sesuatu yang pertama kali muncul, terhitung tunggal</td><td>a / an</td><td>A new clinic opened in the village last year.</td></tr>'
 '<tr><td lang="id">Menyebut hal yang sudah dikenal pembaca atau satu-satunya</td><td>the</td><td>The clinic has reduced waiting times. The government funds it.</td></tr>'
 '<tr><td lang="id">Generalisasi dengan nomina jamak atau tak terhitung</td><td>tanpa artikel (zero article)</td><td>Healthcare should be free. Doctors need rest too.</td></tr>'
 '<tr><td lang="id">Nomina tak terhitung dengan jumlah tak tentu</td><td>some / any / a piece of</td><td>She gave me some advice and a piece of information.</td></tr>'
 '<tr><td lang="id">Kelompok orang dengan satu sifat</td><td>the + adjektiva (kata kerja jamak)</td><td>The elderly are especially vulnerable to flu.</td></tr>'
 '<tr><td lang="id">Superlatif, ordinal, dan satu-satunya</td><td>the</td><td>This is the most serious outbreak in a decade.</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('Nomina tak terhitung: health, healthcare, medicine, advice, information, research',
  'Nomina tak terhitung <b>tidak memakai a / an dan tidak berbentuk jamak</b>: <i>advice, information, research, equipment, progress, news</i>. Untuk satu satuan pakai <i>a piece of / a bit of / an item of</i>: <i>a piece of advice</i>. Untuk generalisasi tidak ada artikel: <i>Health is more important than wealth</i>, <i>Healthcare is a human right</i>. Pakai <i>the</i> bila ruang lingkupnya dibatasi: <i>the healthcare system of Japan</i>, <i>the advice that my doctor gave me</i>.',
  [('Access to healthcare should not depend on income.', 'Akses ke layanan kesehatan tidak boleh bergantung pada penghasilan.'), ('The researchers shared some useful information about the outbreak.', 'Para peneliti membagikan beberapa informasi yang berguna tentang wabah itu.'), ('Her doctor gave her a valuable piece of advice: sleep more and worry less.', 'Dokternya memberinya satu nasihat berharga: tidur lebih banyak dan kurangi khawatir.')],
  'Formal: <i>Further research is required into the long-term effects.</i> Sehari-hari: <i>They need to look into it more.</i> Jangan: <i>an advice</i>, <i>informations</i>, <i>researches</i> (untuk riset pada umumnya); benar: <i>some advice</i>, <i>information</i>, <i>research</i>. Jangan: <i>The health is important</i> untuk generalisasi; benar: <i>Health is important</i>.')
 + art('the + adjektiva: the elderly, the sick, the poor, the young, the mentally ill',
  '<i>The + adjektiva</i> mengacu ke <b>kelompok orang</b> dan memakai <b>kata kerja jamak</b>: <i>The poor are less likely to see a dentist</i>. Tidak boleh ditambah -s dan tidak dipakai untuk satu orang (bukan <i>an elderly</i> sebagai nomina). Untuk satu orang atau konteks yang lebih sopan pakai nomina: <i>an elderly man</i>, <i>people with mental illness</i>, <i>people living in poverty</i>. Dalam tulisan modern tentang penyakit mental dan disabilitas, bentuk <i>people with …</i> lebih dianjurkan karena tidak mengecap orang dengan kondisinya.',
  [('The elderly often feel isolated, which can harm their mental wellbeing.', 'Orang lanjut usia sering merasa terisolasi, yang dapat merugikan kesejahteraan mental mereka.'), ('Free clinics provide care for the uninsured and the homeless.', 'Klinik gratis memberi perawatan bagi mereka yang tak berasuransi dan tunawisma.'), ('Campaigns should encourage people with depression to seek help early.', 'Kampanye harus mendorong orang dengan depresi untuk mencari bantuan sejak dini.')],
  'Formal: <i>The needs of the elderly must be taken into account.</i> Sehari-hari: <i>older people</i>, <i>people on a low income</i>. Jangan: <i>The rich is happier</i>; benar: <i>The rich are happier</i>. Jangan: <i>a poor</i> sebagai nomina; benar: <i>a poor man</i> atau <i>poor people</i>.')
 + art('Tempat dan lembaga, serta kesalahan umum pada the',
  'Beberapa nomina lembaga tidak memakai <i>the</i> bila dipakai menurut <b>fungsinya</b>: <i>go to hospital / school / university / prison</i> (Inggris Britania: pasien di rumah sakit), tetapi <i>go to the hospital</i> bila ke gedungnya (mengunjungi) dan dalam Inggris Amerika. Nama penyakit umumnya tanpa artikel: <i>cancer, diabetes, flu</i>; tetapi <i>a cold, a fever, a headache</i>. Dengan <i>the</i>: <i>the flu</i> (informal), <i>the NHS</i>, <i>the World Health Organization</i>. Nama negara biasa tidak memakai the (<i>Indonesia</i>), tetapi <i>the United States, the Netherlands</i>.',
  [('She was admitted to hospital with a high fever and stayed for three days.', 'Ia dirawat di rumah sakit karena demam tinggi dan tinggal tiga hari.'), ('My aunt has diabetes, and she caught a cold last week.', 'Bibi saya menderita diabetes, dan minggu lalu ia terkena pilek.'), ('The World Health Organization has warned that the spread of antibiotic resistance is accelerating.', 'Organisasi Kesehatan Dunia memperingatkan bahwa penyebaran resistansi antibiotik makin cepat.')],
  'Formal: <i>The patient was admitted to hospital.</i> Sehari-hari: <i>He’s in hospital.</i> Jangan: <i>I have the flu since Monday</i>; benar: <i>I have had flu since Monday</i> (lihat juga present perfect). Jangan: <i>She suffers from a diabetes</i>; benar: <i>from diabetes</i>.')
 + '</div>')

POLA2 = ('<h3 lang="id">Pola pendukung 1: modal kewajiban, larangan, dan saran (must, have to, mustn’t, don’t have to, needn’t, ought to, be supposed to)</h3>'
 '<p class="instr" lang="id">Panduan kesehatan, kebijakan rumah sakit, dan peraturan kerja penuh dengan modal. Perbedaan yang paling sering diuji: <b>larangan</b> (<i>mustn’t</i>) tidak sama dengan <b>tidak wajib</b> (<i>don’t have to / needn’t</i>), dan <b>kewajiban dari luar</b> (<i>have to</i>) tidak sama dengan <b>kewajiban dari penutur</b> (<i>must</i>).</p>'
 '<div class="tw"><table><thead><tr><th>Makna</th><th>Pola</th><th>Contoh</th></tr></thead><tbody>'
 '<tr><td lang="id">Wajib (aturan atau keyakinan penutur)</td><td>must + V1</td><td>You must finish the whole course of antibiotics.</td></tr>'
 '<tr><td lang="id">Wajib (aturan dari luar)</td><td>have to / need to + V1</td><td>Staff have to wear masks on the ward.</td></tr>'
 '<tr><td lang="id">Dilarang</td><td>mustn’t / be not allowed to + V1</td><td>You mustn’t take this medicine with alcohol.</td></tr>'
 '<tr><td lang="id">Tidak wajib</td><td>don’t have to / needn’t / don’t need to + V1</td><td>You needn’t book; the clinic accepts walk-ins.</td></tr>'
 '<tr><td lang="id">Saran kuat</td><td>ought to / should / had better + V1</td><td>You had better see a doctor if the pain continues.</td></tr>'
 '<tr><td lang="id">Seharusnya (aturan atau harapan)</td><td>be supposed to + V1</td><td>Patients are supposed to arrive fifteen minutes early.</td></tr>'
 '<tr><td lang="id">Lampau: wajib dan diizinkan</td><td>had to / was allowed to + V1</td><td>During the lockdown we had to stay indoors.</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('Wajib, dilarang, dan tidak wajib: must, have to, mustn’t, don’t have to, needn’t',
  '<i>Must</i> dipakai bila <b>penutur sendiri</b> menetapkan kewajiban atau dalam tanda dan instruksi tertulis: <i>You must wash your hands</i>. <i>Have to</i> dipakai untuk <b>aturan atau keadaan dari luar</b>: <i>I have to take the tablets twice a day</i>. Dalam bentuk negatif keduanya <b>sangat berbeda</b>: <i>You mustn’t smoke here</i> = dilarang; <i>You don’t have to come</i> atau <i>You needn’t come</i> = tidak perlu, boleh datang boleh tidak. Must tidak punya bentuk lampau atau infinitif; pakai <i>had to / to have to</i>.',
  [('Visitors must not enter the ward without permission.', 'Pengunjung dilarang memasuki bangsal tanpa izin.'), ('You don’t have to pay anything; the vaccination is free.', 'Kamu tidak perlu membayar apa pun; vaksinasinya gratis.'), ('As the clinic was far away, she had to walk for two hours to get there.', 'Karena kliniknya jauh, ia harus berjalan dua jam untuk sampai di sana.')],
  'Formal: <i>Patients are required to present identification.</i> Sehari-hari: <i>You’ve got to bring your ID.</i> Jangan: <i>You mustn’t come if you don’t want</i> (maksudnya tidak wajib); benar: <i>You don’t have to come</i>. Jangan: <i>I must to go</i>; benar: <i>I must go</i> atau <i>I have to go</i>.')
 + art('Saran dan harapan: ought to, should, had better, be supposed to',
  '<i>Should</i> dan <i>ought to</i> memberi saran atau menyatakan hal yang benar untuk dilakukan; <i>ought to</i> sedikit lebih formal dan lebih sering untuk kewajiban moral: <i>Governments ought to invest in prevention</i>. <i>Had better + V1</i> berarti <b>sebaiknya, kalau tidak akan ada akibat</b> dan bentuknya selalu <i>had</i> (bukan <i>would</i>): <i>You had better rest, or you will get worse</i>. <i>Be supposed to</i> menyatakan <b>aturan atau rencana yang seharusnya</b>, sering dengan nuansa tidak dipatuhi: <i>You are supposed to fast before the blood test</i>.',
  [('Doctors say that adults ought to have at least seven hours of sleep.', 'Dokter mengatakan orang dewasa seharusnya tidur setidaknya tujuh jam.'), ('You had better not ignore these symptoms; they could get worse.', 'Sebaiknya kamu jangan mengabaikan gejala ini; bisa makin parah.'), ('We were supposed to receive the test results yesterday, but nobody has called.', 'Kami seharusnya menerima hasil tes kemarin, tetapi belum ada yang menelepon.')],
  'Formal: <i>It is advisable that patients should rest.</i> Sehari-hari: <i>You’d better lie down.</i> Jangan: <i>You had better to go</i>; benar: <i>You had better go</i>. Jangan: <i>You are suppose to</i>; benar: <i>supposed to</i> (dengan -d).')
 + '</div>')

POLA3 = ('<h3 lang="id">Pola pendukung 2: klausa nomina dan pertanyaan tidak langsung (whether, if, wh- + urutan kata biasa)</h3>'
 '<p class="instr" lang="id">Dalam esai dan laporan tentang kebijakan kesehatan kita sering menyatakan <b>pertanyaan di dalam kalimat</b>: <i>It is unclear whether the system can cope</i>, <i>The question is how we pay for it</i>. Aturan utamanya: kata tanya atau <i>whether / if</i> membuka klausa, lalu <b>urutan kata biasa (subjek + kata kerja)</b>, tanpa kata bantu <i>do / does / did</i> dan tanpa tanda tanya bila kalimat induknya pernyataan.</p>'
 '<div class="tw"><table><thead><tr><th>Jenis</th><th>Pola</th><th>Contoh</th></tr></thead><tbody>'
 '<tr><td lang="id">Pertanyaan langsung → tidak langsung</td><td>Where is the clinic? → Could you tell me where the clinic is?</td><td>Do you know how long the wait is?</td></tr>'
 '<tr><td lang="id">Ya/tidak: whether atau if</td><td>I wonder whether / if + subjek + kata kerja</td><td>I wonder whether the vaccine is safe for children.</td></tr>'
 '<tr><td lang="id">Setelah preposisi, sebelum to, atau it is + adjektiva (gaya formal)</td><td>whether (if kurang tepat setelah preposisi)</td><td>It is not clear whether the funding will continue.</td></tr>'
 '<tr><td lang="id">Subjek kalimat</td><td>What / Whether + klausa + kata kerja tunggal</td><td>What worries doctors is that waiting lists keep growing.</td></tr>'
 '<tr><td lang="id">Sesudah kata benda abstrak</td><td>the question / fact / idea / reason + that atau wh-</td><td>The question is who should pay for it.</td></tr>'
 '<tr><td lang="id">Whether … or not</td><td>whether or not / whether … or not</td><td>Whether or not you feel ill, you should get tested.</td></tr>'
 '</tbody></table></div><div class="exs" style="gap:12px;margin-top:12px">'
 + art('Pertanyaan tidak langsung: urutan kata biasa tanpa do / does / did',
  'Ubah <b>pertanyaan langsung</b> menjadi klausa nomina dengan urutan <b>kata tanya + subjek + kata kerja</b>: <i>Where do the patients go?</i> → <i>I would like to know where the patients go</i>. Kata bantu <i>do / does / did</i> hilang dan kata kerja kembali ke bentuk bertanda kala (<i>did go</i> → <i>went</i>). Untuk pertanyaan ya/tidak pakai <i>whether</i> atau <i>if</i>: <i>Is it safe?</i> → <i>Nobody knows whether it is safe</i>. Tanda tanya hanya dipakai bila kalimat induknya sendiri pertanyaan: <i>Do you know where the clinic is?</i>',
  [('Could you tell me how much a specialist appointment costs?', 'Bisakah Anda memberi tahu berapa biaya janji temu dengan spesialis?'), ('Researchers are still trying to understand why the disease spreads so quickly.', 'Para peneliti masih berusaha memahami mengapa penyakit itu menyebar begitu cepat.'), ('I was wondering whether I could change my appointment to Friday.', 'Saya ingin tahu apakah saya bisa mengubah janji temu saya ke hari Jumat.')],
  'Formal: <i>I should be grateful if you could advise me on when the results will be available.</i> Sehari-hari: <i>Do you know when the results come out?</i> Jangan: <i>Could you tell me where is the clinic?</i>; benar: <i>where the clinic is</i>. Jangan: <i>I wonder what does he think</i>; benar: <i>what he thinks</i>.')
 + art('whether, if, dan klausa sebagai subjek atau pelengkap',
  '<i>Whether</i> lebih formal dan wajib dipakai <b>sesudah preposisi</b> (<i>the question of whether</i>), sebelum <i>to</i> (<i>whether to see a doctor</i>), dan dengan <i>or not</i> langsung sesudahnya. <i>If</i> hanya untuk klausa objek ya/tidak yang bukan subjek: <i>I don’t know if it is true</i>. Klausa dengan <i>what</i> atau <i>that</i> dapat menjadi subjek: <i>What matters is that people can see a doctor quickly</i>; kata kerjanya tunggal. Klausa <i>that</i> boleh menghilangkan <i>that</i> dalam bahasa lisan: <i>I think (that) it is too late</i>, tetapi bukan sesudah subjek klausa: <i>That the service is free is important</i>.',
  [('The central question is whether the government can afford universal coverage.', 'Pertanyaan utamanya adalah apakah pemerintah mampu membiayai cakupan semesta.'), ('Nobody can predict when the next outbreak will occur or how severe it will be.', 'Tidak seorang pun dapat memprediksi kapan wabah berikutnya terjadi atau seberapa parah.'), ('What patients value most is being listened to.', 'Hal yang paling dihargai pasien adalah didengarkan.')],
  'Formal: <i>The issue of whether to prioritise prevention remains contentious.</i> Sehari-hari: <i>The big question is if we can pay for it.</i> Jangan: <i>It depends of if</i>; benar: <i>It depends on whether</i>. Jangan: <i>What worry me are …</i>; benar: <i>What worries me is …</i>.')
 + '</div>')

CLOZE_TEXT = ("Last winter, a flu outbreak swept through the small town of Marlow, and (1) ____ town’s only hospital was soon overwhelmed. Ambulances queued outside for hours, and the staff worked double shifts without a proper break. Because the area is underserved, many patients (2) ____ travel forty kilometres to see a specialist, and some of them (3) ____ on a waiting list for months. Dr Hana Lee, who has worked in public health for twenty years, argues that (4) ____ elderly and the chronically ill are most at risk when services are cut. “Governments ought (5) ____ more in preventive care,” she says. “Mild cases (6) ____ go to hospital; they can usually recover at home with rest.” She adds that it is not yet clear (7) ____ the current system could cope with a second outbreak. Residents who come down with flu are advised to stay at home, and they (8) ____ go to work until they have fully recovered, so that the virus does not spread to colleagues and customers.")
CLOZE_QS = [
 dict(q="Gap 1: “…and (1) ____ town’s only hospital was soon overwhelmed.”", opts=["the", "a", "an", "one"], ans=0,
  why=["Benar. the dipakai karena town sudah disebut (Marlow) dan hospital itu satu-satunya (only). Contoh: “the only doctor in the village”.",
       "a dipakai untuk hal yang baru atau tidak spesifik; town’s only hospital sudah spesifik. Contoh: “a hospital in the city centre”.",
       "an hanya untuk nomina berawal bunyi vokal, dan di sini tidak ada nomina yang mengikutinya langsung. Contoh: “an old hospital”.",
       "one town’s only hospital tidak gramatikal (dua penentu). Contoh: “one of the town’s hospitals”."],
  tip="the + only / first / best / superlatif: the only clinic, the first case."),
 dict(q="Gap 2: “…many patients (2) ____ travel forty kilometres to see a specialist…”", opts=["have to", "ought", "may to", "should to"], ans=0,
  why=["Benar. have to + V1 = kewajiban karena keadaan atau aturan dari luar. Contoh: “I have to take two tablets a day.”",
       "ought harus diikuti to (ought to travel) dan bermakna saran, bukan keadaan yang memaksa. Contoh: “You ought to rest.”",
       "may tidak diikuti to; may travel berarti mungkin pergi, bukan keharusan. Contoh: “She may travel tomorrow.”",
       "should tidak diikuti to dan hanya memberi saran. Contoh: “You should travel light.”"],
  tip="have to = terpaksa oleh keadaan; must = penutur menetapkan."),
 dict(q="Gap 3: “…and some of them (3) ____ on a waiting list for months.”", opts=["have been", "had been", "are being", "were"], ans=0,
  why=["Benar. present perfect (have been) + for months = keadaan dari lampau sampai sekarang. Contoh: “They have been on the list since March.”",
       "had been menempatkan keadaan itu sebelum titik lampau lain, padahal kalimat berbicara tentang sekarang. Contoh: “They had been waiting before the clinic opened.”",
       "are being + on a waiting list tidak wajar; be on a list adalah keadaan, bukan proses. Contoh: “They are on the list.”",
       "were menunjukkan masa lampau yang sudah selesai dan tidak cocok dengan konteks kini. Contoh: “They were on the list last year.”"],
  tip="for / since + keadaan yang berlanjut sampai sekarang → present perfect."),
 dict(q="Gap 4: “…argues that (4) ____ elderly and the chronically ill are most at risk…”", opts=["the", "an", "that", "such"], ans=0,
  why=["Benar. the + adjektiva (the elderly) = kelompok orang, diikuti kata kerja jamak (are). Contoh: “the poor”, “the sick”.",
       "an elderly tidak dipakai sebagai kelompok dan akan butuh nomina tunggal (an elderly man). Contoh: “an elderly woman”.",
       "that elderly tidak gramatikal tanpa nomina dan tidak cocok dengan are. Contoh: “that elderly woman”.",
       "such elderly tidak gramatikal tanpa nomina. Contoh: “such patients”."],
  tip="the + adjektiva untuk kelompok: the elderly, the unemployed, the wealthy."),
 dict(q="Gap 5: “‘Governments ought (5) ____ more in preventive care,’ she says.”", opts=["to invest", "invest", "investing", "that invest"], ans=0,
  why=["Benar. ought to + V1 = seharusnya (saran kuat atau kewajiban moral). Contoh: “You ought to see a doctor.”",
       "ought selalu diikuti to; bentuk polos invest salah. Contoh: “You should invest” (should tanpa to).",
       "investing tidak dapat mengikuti ought. Contoh: “She suggested investing more.”",
       "that invest tidak dipakai sesudah ought. Contoh: “She suggested that they invest.”"],
  tip="ought to + V1 (bedanya dengan should: ada to)."),
 dict(q="Gap 6: “‘Mild cases (6) ____ go to hospital; they can usually recover at home with rest.’”", opts=["needn’t", "mustn’t", "can’t", "hasn’t to"], ans=0,
  why=["Benar. needn’t + V1 = tidak perlu, tidak wajib. Contoh: “You needn’t come early.”",
       "mustn’t = dilarang; kalimat ini tidak melarang, hanya menyatakan tidak perlu. Contoh: “You mustn’t drive after taking it.”",
       "can’t = tidak mampu atau tidak boleh; maknanya meleset dan kalimat sesudahnya (they can recover) tidak mendukung. Contoh: “They can’t afford it.”",
       "hasn’t to bukan bentuk yang benar (mild cases jamak dan modalnya tak dikenal). Contoh: “They don’t have to go.”"],
  tip="needn’t / don’t have to = tidak perlu; mustn’t = dilarang."),
 dict(q="Gap 7: “She adds that it is not yet clear (7) ____ the current system could cope with a second outbreak.”", opts=["whether", "what", "how much", "where"], ans=0,
  why=["Benar. whether membuka klausa ya/tidak sesudah it is + adjektiva. Contoh: “It is unclear whether she will recover.”",
       "what butuh objek atau subjek yang hilang di klausanya; di sini klausa lengkap. Contoh: “It is unclear what caused the problem.”",
       "how much menanyakan jumlah, tidak cocok dengan makna ‘bisa menangani atau tidak’. Contoh: “It is unclear how much it costs.”",
       "where menanyakan tempat dan tidak sesuai. Contoh: “It is unclear where the patients go.”"],
  tip="it is (not) clear / unknown / uncertain + whether + klausa."),
 dict(q="Gap 8: “…and they (8) ____ go to work until they have fully recovered…”", opts=["are not supposed to", "do not suppose to", "are not suppose to", "not supposed to"], ans=0,
  why=["Benar. be supposed to + V1; negatif: are not supposed to. Contoh: “You are not supposed to drive.”",
       "do not suppose to tidak gramatikal; suppose adalah kata kerja ‘mengira’. Contoh: “I suppose you are right.”",
       "suppose tanpa -d keliru; bentuk yang dipakai adalah supposed. Contoh: “She is supposed to rest.”",
       "tanpa kata kerja bantu are bentuknya tidak lengkap. Contoh: “They are not supposed to work.”"],
  tip="be supposed to: ejaan dengan -d, kata kerja be bergantung pada subjek."),
]

OPEN_TEXT = ("Mental health problems affect (1) ____ lot more people than most of us realise. According to the World Health Organization, one in eight people lives with a mental disorder, yet fewer than half (2) ____ received any treatment. Many people wonder (3) ____ talking about their feelings is a sign of weakness. In fact, the opposite is true: friends who listen without judging can make all (4) ____ difference. Employers, too, have a responsibility; they ought (5) ____ provide counselling, and staff are not (6) ____ to answer emails late at night. Small changes, such as realistic deadlines and regular breaks, also protect people’s resilience over time. Silence rarely helps, whereas honest conversations usually do. When stigma fades, people feel more able to ask for help, and recovery becomes more likely. Everyone can play a part, whether by checking in on a colleague who seems withdrawn or by supporting a campaign that promotes wellbeing in schools and workplaces.")
OPEN_QS = [
 dict(q="Gap 1: “Mental health problems affect (1) ____ lot more people than most of us realise.”", ans=["a"], show="<b>a</b>",
  e="a lot more + nomina jamak = jauh lebih banyak. Contoh: “a lot more patients”.", hint="satu kata", tip="a lot / a great deal."),
 dict(q="Gap 2: “…yet fewer than half (2) ____ received any treatment.”", ans=["have"], show="<b>have</b>",
  e="present perfect (have + V3) setelah kelompok jamak (fewer than half of them). Contoh: “Few have received any help.”", hint="satu kata", tip="have + V3."),
 dict(q="Gap 3: “Many people wonder (3) ____ talking about their feelings is a sign of weakness.”", ans=["whether", "if"], show="<b>whether</b> (juga: if)",
  e="wonder whether / if + klausa ya/tidak. Contoh: “I wonder whether he will come.”", hint="satu kata", tip="wonder whether."),
 dict(q="Gap 4: “…friends who listen without judging can make all (4) ____ difference.”", ans=["the"], show="<b>the</b>",
  e="make all the difference = membuat perbedaan besar (ungkapan tetap). Contoh: “A kind word can make all the difference.”", hint="satu kata", tip="all the difference."),
 dict(q="Gap 5: “…they ought (5) ____ provide counselling…”", ans=["to"], show="<b>to</b>",
  e="ought to + V1. Contoh: “You ought to rest.”", hint="satu kata", tip="ought to."),
 dict(q="Gap 6: “…and staff are not (6) ____ to answer emails late at night.”", ans=["supposed", "expected", "required", "obliged", "meant"], show="<b>supposed</b> (juga: expected, required, obliged)",
  e="be not supposed to / expected to / required to + V1. Contoh: “Staff are not supposed to work overtime.”", hint="satu kata", tip="not supposed to."),
]
