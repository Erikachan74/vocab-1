# -*- coding: utf-8 -*-
"""Data Listening 28 bagian B (5 dialog x 1 soal), bagian C (5 klip x 1 soal), grammar, vocab. Tema uang, tabungan, biaya hidup."""
from en1216_qlib import Q

DIALOGS = []
CLIPS = []

DIALOGS.append(dict(id='d1', title='Dialog 1: Haggling over the rent', topic='Penyewa menawar kenaikan sewa kepada pemilik rumah',
 intro='Dialogue one.',
 lines=[('f', "Mr Adams, I’ve seen your letter about the rent going up to one thousand and fifty pounds. I’ve never paid late, and I’d really like to stay, but that’s a big jump from nine hundred and fifty.", "Pak Adams, saya sudah membaca surat Anda tentang sewa yang naik menjadi seribu lima puluh pound. Saya tak pernah terlambat membayar, dan saya sangat ingin tetap tinggal, tetapi itu lonjakan besar dari sembilan ratus lima puluh."),
        ('m', "I understand. Tell you what: if you’re willing to sign for two years instead of one, I can keep it at a thousand.", "Saya mengerti. Begini saja: kalau Anda mau menandatangani kontrak dua tahun, bukan satu tahun, saya bisa menahannya di seribu."),
        ('f', "That’s better. Let me talk it over with my partner tonight.", "Itu lebih baik. Biar saya bicarakan dengan pasangan saya malam ini.")],
 q=Q("Under what condition will the landlord keep the rent at one thousand pounds?", 'tersurat: syarat tawaran',
  "If she signs a two-year agreement.",
  [("If she pays six months in advance.", "Pembayaran di muka tidak disebut. Contoh: “Pay six months in advance and I’ll lower it.” = Bayar enam bulan di muka dan akan saya turunkan."),
   ("If she finds a new tenant to share the flat.", "Tidak ada penyewa tambahan. Contoh: “If you find a flatmate, the rent drops.” = Kalau Anda punya teman serumah, sewanya turun."),
   ("If she has never paid late.", "Itu alasan wanita itu, bukan syarat dari pemilik rumah. Contoh: “I’ve never paid late.” = Saya tak pernah terlambat membayar.")],
  "“If you’re willing to sign for two years instead of one, I can keep it at a thousand.” = syaratnya kontrak dua tahun.",
  [("If you sign for a year, I’ll waive the deposit.", "Kalau Anda menandatangani setahun, uang jaminan saya bebaskan."), ("I can drop the price if you commit to a longer contract.", "Saya bisa menurunkan harga jika Anda berkomitmen pada kontrak lebih panjang.")],
  ["Tell you what = begini saja (menawarkan kesepakatan); a big jump = lonjakan besar.", "if + syarat: dengarkan kata sesudah if untuk menemukan syarat."])))

DIALOGS.append(dict(id='d2', title='Dialog 2: Pay in three', topic='Fasilitas beli sekarang bayar nanti di kasir online',
 intro='Dialogue two.',
 lines=[('f', "Why not choose “pay in three” at the checkout? It’s interest-free, so it costs you nothing extra.", "Kenapa tidak pilih “bayar dalam tiga kali” di kasir? Tanpa bunga, jadi tak ada biaya tambahan."),
        ('m', "That’s what I told myself with the laptop. Then with the headphones. Now I’m paying off four things at once, and I honestly can’t remember when the next one is due.", "Itu yang saya katakan pada diri sendiri saat membeli laptop. Lalu headphone. Sekarang saya mencicil empat barang sekaligus, dan jujur saya tak ingat kapan jatuh tempo berikutnya."),
        ('f', "Ah. Maybe I’ll just wait until payday, then.", "Ah. Mungkin saya tunggu gajian saja kalau begitu.")],
 q=Q("What can be inferred about the man’s experience of “pay in three”?", 'tersirat: pengalaman pembicara',
  "It seemed harmless at first, but it has become hard to keep track of.",
  [("It has saved him a great deal of money in interest.", "Ia tidak membahas penghematan; ia kesulitan mengingat jadwal. Contoh: “It’s saved me a lot of money.” = Itu menghemat banyak uang saya."),
   ("He has paid off all of his purchases early.", "Ia masih mencicil empat barang. Contoh: “I paid it all off early.” = Saya melunasinya lebih awal."),
   ("He is planning to buy something new at the checkout.", "Ia tidak berencana membeli lagi; justru menyarankan menunggu. Contoh: “I’m going to buy another gadget.” = Saya akan membeli gawai lagi.")],
  "Ia tidak berkata “it was a mistake”, tetapi “that’s what I told myself”, empat cicilan sekaligus, dan lupa jatuh tempo menyiratkan kemudahan awal berubah menjadi beban yang sulit dilacak.",
  [("It was easy to say yes, but now I’ve lost track.", "Mudah untuk bilang ya, tetapi kini saya kehilangan jejak."), ("Small instalments stacked up before I noticed.", "Cicilan kecil menumpuk sebelum saya menyadarinya.")],
  ["lose track of = kehilangan jejak; due = jatuh tempo; pay off = melunasi.", "That’s what I told myself = nada penyesalan: ia dulu meyakinkan dirinya sendiri."])))

DIALOGS.append(dict(id='d3', title='Dialog 3: Fixed or variable?', topic='Memilih bunga tetap atau mengambang pada KPR',
 intro='Dialogue three.',
 lines=[('f', "A two-year fixed rate of four per cent means that your payments will stay exactly the same, whatever happens. The variable rate starts lower, at three and a half, but it could rise at any time.", "Bunga tetap dua tahun sebesar empat persen berarti cicilan Anda tetap sama persis apa pun yang terjadi. Bunga mengambang mulai lebih rendah, tiga setengah persen, tetapi bisa naik kapan saja."),
        ('m', "I’d rather know what I’m paying each month, since we’re expecting a baby in the spring.", "Saya lebih suka tahu berapa yang saya bayar tiap bulan, karena kami akan punya bayi pada musim semi."),
        ('f', "Then the fixed rate is probably the sensible choice. Shall I start the paperwork?", "Kalau begitu bunga tetap mungkin pilihan yang masuk akal. Perlu saya mulai berkasnya?")],
 q=Q("Why does the man prefer the fixed rate?", 'tersurat: alasan memilih',
  "He wants to be certain of his monthly payments because a baby is coming.",
  [("The fixed rate is lower than the variable rate.", "Bunga tetap justru lebih tinggi (empat vs tiga setengah). Contoh: “The variable rate is lower.” = Bunga mengambang lebih rendah."),
   ("The adviser told him that rates would fall.", "Tidak ada prediksi penurunan; bunga mengambang bisa naik. Contoh: “Rates will fall next year.” = Bunga akan turun tahun depan."),
   ("He plans to pay off the loan within a year.", "Tidak ada rencana pelunasan cepat. Contoh: “I’ll repay it within a year.” = Saya akan melunasinya dalam setahun.")],
  "“I’d rather know what I’m paying each month, since we’re expecting a baby.” = ia ingin kepastian cicilan karena bayi akan lahir.",
  [("I’d rather have certainty while the children are small.", "Saya lebih suka kepastian selagi anak-anak masih kecil."), ("A fixed payment makes budgeting easier.", "Cicilan tetap memudahkan penyusunan anggaran.")],
  ["would rather + V1 = lebih suka; since = karena (alasan).", "Dua angka bunga: four dan three and a half; fixed = tetap, variable = mengambang."])))

DIALOGS.append(dict(id='d4', title='Dialog 4: Splitting the heating bill', topic='Teman serumah membagi tagihan pemanas yang melonjak',
 intro='Dialogue four.',
 lines=[('m', "The heating bill is up forty per cent. Shall we just split it down the middle, as usual?", "Tagihan pemanas naik empat puluh persen. Bagi dua saja seperti biasa?"),
        ('f', "That seems fair on paper, but I’m at the office all day, and you’re home working with the radiator on. How about sixty-forty?", "Itu tampak adil di atas kertas, tetapi saya di kantor seharian, sedangkan kamu bekerja di rumah dengan radiator menyala. Bagaimana kalau enam puluh banding empat puluh?"),
        ('m', "Hmm, when you put it like that, I can hardly argue. Sixty for me, forty for you.", "Hmm, kalau kamu bilang begitu, saya hampir tak bisa membantah. Enam puluh untuk saya, empat puluh untuk kamu.")],
 q=Q("What is the woman suggesting?", 'tersirat: usulan pembicara',
  "That the man should pay more because he uses more heating.",
  [("That they should switch the heating off completely.", "Ia tidak menyarankan mematikan pemanas. Contoh: “Let’s turn the heating off.” = Ayo matikan pemanasnya."),
   ("That she should pay more because the bill went up.", "Justru ia yang membayar bagian lebih kecil. Contoh: “I’ll pay the larger share.” = Saya yang membayar bagian lebih besar."),
   ("That they should find a cheaper flat.", "Tidak ada pembahasan pindah rumah. Contoh: “We should move somewhere cheaper.” = Kita harus pindah ke tempat lebih murah.")],
  "Ia tidak berkata “you should pay more”, tetapi menyebut dirinya di kantor seharian dan pria itu di rumah dengan radiator menyala, lalu mengusulkan enam puluh banding empat puluh: pria itu membayar lebih karena memakai lebih banyak.",
  [("You’re home all day, so you use more.", "Kamu di rumah seharian, jadi pemakaianmu lebih banyak."), ("It’s only fair that the bigger user pays more.", "Wajar bila pemakai terbesar membayar lebih.")],
  ["split down the middle = dibagi dua sama rata; hardly = hampir tidak.", "Soal tersirat: hubungkan alasan yang disebut dengan usulan angka."])))

DIALOGS.append(dict(id='d5', title='Dialog 5: Can you match that price?', topic='Meminta toko menyamai harga dan membandingkan garansi',
 intro='Dialogue five.',
 lines=[('f', "I saw this blender online for sixty pounds. Can you match that price?", "Saya melihat blender ini online seharga enam puluh pound. Bisakah Anda menyamai harga itu?"),
        ('m', "We can price-match if the item is in stock at a UK retailer, so I’d need to see the page. Mind you, ours comes with a five-year guarantee, and theirs only offers one year.", "Kami bisa menyamai harga jika barangnya tersedia di pengecer Inggris, jadi saya perlu melihat halamannya. Perlu diingat, produk kami bergaransi lima tahun, sedangkan di sana hanya satu tahun."),
        ('f', "Five years is quite a difference. I’ll show you the page.", "Lima tahun beda cukup jauh. Saya tunjukkan halamannya.")],
 q=Q("What advantage does the shop’s blender have over the online one?", 'tersurat: keunggulan produk',
  "It has a longer guarantee.",
  [("It is cheaper than the online price.", "Toko hanya menawarkan menyamai harga, bukan lebih murah. Contoh: “We’re cheaper than anyone.” = Kami lebih murah daripada siapa pun."),
   ("It is delivered free on the same day.", "Pengiriman tidak disebut. Contoh: “Free same-day delivery.” = Pengiriman gratis di hari yang sama."),
   ("It comes in more colours.", "Warna tidak disebut. Contoh: “It comes in five colours.” = Tersedia dalam lima warna.")],
  "“Ours comes with a five-year guarantee, and theirs only offers one year.” = garansi toko lebih lama.",
  [("The extended warranty is a big selling point.", "Garansi tambahan merupakan nilai jual utama."), ("A longer guarantee can justify a higher price.", "Garansi lebih panjang bisa membenarkan harga lebih tinggi.")],
  ["price-match = menyamai harga pesaing; mind you = perlu diingat; guarantee = garansi.", "Bandingkan dua angka: five-year (toko) vs one year (online)."])))

CLIPS.append(dict(id='c1', topic='Pesan suara dari tim anti-penipuan bank',
 lines=[('f', "Hello, this is the fraud team at Northbridge Bank. We have blocked a payment of nine hundred pounds to an overseas website on your card. If it was not you, please call us back today.",
         "Halo, ini tim anti-penipuan Northbridge Bank. Kami telah memblokir pembayaran sembilan ratus pound ke situs luar negeri dengan kartu Anda. Jika itu bukan Anda, mohon hubungi kami kembali hari ini.")],
 q=Q("Why is the bank calling?", 'tersurat: tujuan pesan',
  "To check a payment that it has blocked.",
  [("To offer a cheaper credit card.", "Tidak ada tawaran kartu. Contoh: “We’d like to offer you a new card.” = Kami ingin menawarkan kartu baru."),
   ("To say that a loan has been approved.", "Pinjaman tidak disebut. Contoh: “Your loan has been approved.” = Pinjaman Anda disetujui."),
   ("To ask for the card to be returned.", "Kartu tidak diminta dikembalikan. Contoh: “Please return your card.” = Mohon kembalikan kartu Anda.")],
  "“We have blocked a payment of nine hundred pounds … If it was not you, please call us back.” = bank memblokir pembayaran dan meminta konfirmasi.",
  [("We have flagged a suspicious transaction.", "Kami menandai transaksi yang mencurigakan."), ("Please confirm whether the payment was yours.", "Mohon konfirmasi apakah pembayaran itu milik Anda.")],
  ["block a payment = memblokir pembayaran; call back = menelepon kembali.", "If it was not you = jika bukan Anda; fokus pada permintaan di akhir pesan."])))

CLIPS.append(dict(id='c2', topic='Iklan radio rekening tabungan dengan bunga lebih tinggi',
 lines=[('m', "Is your savings account paying you less than prices are rising? Switch to Greenfield Saver: four point two per cent interest, no fees, and a ten-pound bonus when you deposit your first hundred.",
         "Apakah rekening tabunganmu membayar bunga lebih rendah daripada kenaikan harga? Pindah ke Greenfield Saver: bunga empat koma dua persen, tanpa biaya, dan bonus sepuluh pound saat menyetor seratus pertama.")],
 q=Q("What problem does the advertisement point to?", 'tersirat: masalah yang disiratkan',
  "Savings can lose value if interest is lower than inflation.",
  [("Banks charge too many fees on loans.", "Iklan bicara soal bunga tabungan, bukan biaya pinjaman. Contoh: “Banks charge high fees on loans.” = Bank mengenakan biaya tinggi pada pinjaman."),
   ("Prices have fallen in recent months.", "Justru harga naik. Contoh: “Prices fell last month.” = Harga turun bulan lalu."),
   ("It is difficult to open a savings account.", "Tidak disebut sulit. Contoh: “It’s hard to open an account.” = Sulit membuka rekening.")],
  "Iklan tidak berkata “inflation”, tetapi “paying you less than prices are rising” menyiratkan bunga yang lebih rendah daripada kenaikan harga membuat nilai tabungan menyusut.",
  [("My interest doesn’t keep up with rising prices.", "Bunga saya tak mengimbangi kenaikan harga."), ("Real returns can be negative.", "Imbal hasil riil bisa negatif.")],
  ["switch to = beralih ke; deposit = menyetor.", "Tanyakan: apa yang dibandingkan iklan? (bunga vs kenaikan harga)."])))

CLIPS.append(dict(id='c3', topic='Pengumuman supermarket tentang harga khusus aplikasi',
 lines=[('f', "Attention, shoppers. Items with a yellow label are now cheaper for loyalty members. To get these prices, please scan your app or card at the till, or download the app from our website.",
         "Perhatian, para pembeli. Barang berlabel kuning kini lebih murah untuk anggota loyalitas. Untuk mendapatkan harga ini, mohon pindai aplikasi atau kartu Anda di kasir, atau unduh aplikasinya dari situs kami.")],
 q=Q("How can customers get the yellow-label prices?", 'tersurat: detail pengumuman',
  "By scanning the app or loyalty card at the till.",
  [("By showing a receipt from last week.", "Struk tidak disebut. Contoh: “Show your receipt at the till.” = Tunjukkan struk di kasir."),
   ("By buying at least ten items.", "Tidak ada syarat jumlah. Contoh: “Buy ten, get one free.” = Beli sepuluh, gratis satu."),
   ("By asking a member of staff for a discount code.", "Kode diskon tidak disebut. Contoh: “Ask staff for a code.” = Minta kode kepada staf.")],
  "“Please scan your app or card at the till.” = pindai aplikasi atau kartu di kasir untuk mendapat harga kuning.",
  [("Scan your card to receive the member price.", "Pindai kartu Anda untuk mendapatkan harga anggota."), ("You can download the app from the website.", "Anda dapat mengunduh aplikasi dari situs web.")],
  ["till = mesin kasir (BrE); loyalty = kesetiaan pelanggan.", "Dengarkan kata kerja perintah: scan, download."])))

CLIPS.append(dict(id='c4', topic='Dua rekan kerja membicarakan paket makan siang hemat',
 lines=[('f', "Another meal deal? That’s the third one this week.", "Paket makan siang lagi? Itu yang ketiga minggu ini."),
        ('m', "Four pounds fifty for a sandwich, a drink and crisps, instead of eleven at the café. It adds up over a month.", "Empat pound lima puluh untuk sandwich, minuman, dan keripik, bukan sebelas di kafe. Kalau sebulan jumlahnya lumayan.")],
 q=Q("What can we conclude about the man?", 'tersirat: kebiasaan tokoh',
  "He is trying to cut down on his spending.",
  [("He dislikes the food at the café.", "Alasannya harga, bukan rasa. Contoh: “I hate the café’s food.” = Saya tak suka makanan kafe."),
   ("He has been given a meal allowance.", "Tidak ada tunjangan makan. Contoh: “My boss pays for lunch.” = Atasan saya membayar makan siang."),
   ("He eats lunch with clients every day.", "Tidak ada klien. Contoh: “I eat with clients daily.” = Saya makan dengan klien setiap hari.")],
  "Ia tidak berkata “I’m saving money”, tetapi membandingkan harga dan menyebut “it adds up over a month”, yang menyiratkan ia sengaja berhemat.",
  [("I’m watching what I spend on lunch.", "Saya memperhatikan pengeluaran makan siang."), ("Little savings add up over time.", "Penghematan kecil menumpuk seiring waktu.")],
  ["cut down on = mengurangi; add up = menumpuk.", "instead of = alih-alih; bandingkan dua harga (4,50 dan 11)."])))

CLIPS.append(dict(id='c5', topic='Pengumuman stasiun tentang diskon kartu langganan kereta',
 lines=[('m', "Passengers are reminded that railcard discounts do not apply on weekday trains before nine thirty. Tickets bought on the train are charged at the full price, so please buy at the station.",
         "Para penumpang diingatkan bahwa diskon kartu kereta tidak berlaku pada kereta hari kerja sebelum pukul sembilan tiga puluh. Tiket yang dibeli di kereta dikenai harga penuh, jadi mohon beli di stasiun.")],
 q=Q("When can passengers not use a railcard discount?", 'tersurat: detail pengumuman',
  "On weekday trains before nine thirty.",
  [("On weekend trains after nine thirty.", "Aturan menyebut hari kerja dan sebelum jam itu. Contoh: “Discounts apply at weekends.” = Diskon berlaku di akhir pekan."),
   ("On all trains bought at the station.", "Tiket di stasiun justru dianjurkan. Contoh: “Buy at the station for a discount.” = Beli di stasiun untuk mendapat diskon."),
   ("Only on the last train of the evening.", "Kereta malam tidak disebut. Contoh: “The last train leaves at midnight.” = Kereta terakhir berangkat tengah malam.")],
  "“Railcard discounts do not apply on weekday trains before nine thirty.” = tak berlaku di hari kerja sebelum 09.30.",
  [("Discounts do not apply before ten o’clock.", "Diskon tidak berlaku sebelum pukul sepuluh."), ("Off-peak tickets are cheaper after nine thirty.", "Tiket di luar jam sibuk lebih murah setelah pukul sembilan tiga puluh.")],
  ["apply = berlaku; be charged at = dikenai harga.", "Dengarkan negasi do not apply dan keterangan waktu."])))

for c in CLIPS:
    c['q']['why'] = [w if w is not None else 'Benar.' for w in c['q']['why']]

GRAMMAR = [
 dict(h="He had stopped opening the envelope. / He dreaded finding the answer. / They agreed to freeze the interest.",
  mean="<b>Gerund vs infinitive</b>: kata kerja tertentu diikuti <i>V-ing</i> (gerund): <i>stop, avoid, dread, risk, admit, suggest, keep</i>; yang lain diikuti <i>to + V1</i>: <i>agree, expect, refuse, manage, afford, decide</i>. Beberapa berubah makna: <i>stop to do</i> (berhenti untuk melakukan) vs <i>stop doing</i> (berhenti melakukan).",
  ex=[("She admitted spending more than she earned.", "Ia mengaku membelanjakan lebih banyak daripada penghasilannya."), ("They couldn’t afford to pay the full amount.", "Mereka tak mampu membayar jumlah penuh."), ("He stopped to check his balance before paying.", "Ia berhenti sejenak untuk memeriksa saldonya sebelum membayar.")],
  note="Formal: <i>The client denied having authorised the payment.</i> Sehari-hari: <i>I keep forgetting to cancel it.</i> Setelah preposisi selalu V-ing: <i>instead of paying, by saving</i>."),
 dict(h="The interest was growing faster than he was paying the balance down. / The same notes bought less bread.",
  mean="<b>Perbandingan</b>: <i>comparative + than + klausa</i>; <i>less/more/fewer + noun</i> (fewer untuk yang dapat dihitung, less untuk yang tak terhitung); <i>as … as</i> untuk kesamaan; <i>twice as much as</i>, <i>not nearly as</i> untuk selisih besar.",
  ex=[("Prices rose faster than wages did.", "Harga naik lebih cepat daripada upah."), ("She now spends far less on takeaways.", "Kini ia membelanjakan jauh lebih sedikit untuk makanan bawa pulang."), ("The fixed rate is not nearly as risky as the variable one.", "Bunga tetap tidak sebegitu berisiko seperti bunga mengambang.")],
  note="Formal: <i>Expenditure has risen considerably more quickly than income.</i> Sehari-hari: <i>Everything’s way pricier than it used to be.</i> Pakai <i>fewer</i> untuk benda hitung (fewer coins), <i>less</i> untuk tak hitung (less money)."),
 dict(h="Keep one month of costs in a separate account so that a quiet January never sends him back to the card.",
  mean="<b>Klausa tujuan</b>: <i>to + V1</i>, <i>in order to</i>, <i>so as to</i> (subjek sama); <i>so that + klausa</i> (subjek bisa berbeda; sering dengan can/will/would); negatif: <i>so as not to</i>, <i>in order not to</i>. Bandingkan <i>rather than + V1/V-ing</i> = alih-alih.",
  ex=[("She saves a little each week so that she can buy a laptop.", "Ia menabung sedikit tiap pekan supaya bisa membeli laptop."), ("He kept receipts in order to claim the cost back.", "Ia menyimpan struk agar bisa menagih kembali biayanya."), ("They cooked at home rather than eating out.", "Mereka memasak di rumah alih-alih makan di luar.")],
  note="Formal: <i>The fund was established so as to protect members’ savings.</i> Sehari-hari: <i>I set it up so I won’t forget.</i> Jangan: <i>so that to save</i>; pilih satu: <i>so that I can save</i> atau <i>to save</i>."),
]

VOCAB = [
 ("cost of living", "/ˌkɑːst əv ˈlɪv.ɪŋ/", "biaya hidup (harga barang dan jasa sehari-hari)"),
 ("budget", "/ˈbʌdʒ.ɪt/", "anggaran; menyusun anggaran"),
 ("overdraft", "/ˈoʊ.vɚ.dræft/", "saldo minus di rekening (BrE)"),
 ("interest", "/ˈɪn.trəst/", "bunga"),
 ("minimum payment", "/ˈmɪn.ɪ.məm ˈpeɪ.mənt/", "pembayaran minimum kartu kredit"),
 ("freelance", "/ˈfriː.læns/", "pekerja lepas"),
 ("self-employed", "/ˌself ɪmˈplɔɪd/", "bekerja untuk diri sendiri; wiraswasta"),
 ("rely on", "/rɪˈlaɪ ɑːn/", "bergantung pada"),
 ("credit union", "/ˈkred.ɪt ˌjuː.njən/", "koperasi kredit (simpan pinjam anggota)"),
 ("savings", "/ˈseɪ.vɪŋz/", "tabungan"),
 ("fixed rate", "/fɪkst reɪt/", "bunga tetap"),
 ("variable rate", "/ˈver.i.ə.bəl reɪt/", "bunga mengambang"),
 ("instalment", "/ɪnˈstɔːl.mənt/", "cicilan (satu kali bayar)"),
 ("price-match", "/ˈpraɪs mætʃ/", "menyamai harga pesaing"),
 ("guarantee", "/ˌger.ənˈtiː/", "garansi"),
 ("add up", "/æd ʌp/", "menumpuk; berjumlah banyak"),
 ("cut down on", "/kʌt daʊn ɑːn/", "mengurangi"),
 ("pay off", "/peɪ ɔːf/", "melunasi"),
]
