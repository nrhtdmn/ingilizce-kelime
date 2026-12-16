# KelimeBil · YDS İngilizce Kelime

Türkçe konuşanlar için İngilizce kelime ve gramer uygulaması. Tek bir `index.html` dosyasından oluşur ve sunucu gerektirmez. GitHub Pages gibi herhangi bir statik barındırmada çalışır.

## Öğrenme akışı
Her deste üç aşamada çalışılır:
1. **Flashcard**
2. **Çoktan seçmeli**
3. **Yazma**

Öğrenilen kelimeler aralıklı tekrar sistemine girer: 1 → 2 → 4 → 7 → 14 → 30 gün. Ek modlar:
- **Günlük Akış**
- **YDS Boşluk Doldurma** (örnek cümlede boşluğa doğru kelimeyi seçme)
- **İnatçı kelimeler** (3 ve daha çok kez yanlış yapılanlar)
- **Desteler** (bitmiş desteleri yeniden çalışma)

## Gramer (`gramer.json`)
Gramer sekmesinde A1'den C2'ye **38 ünite, 121 konu** var. Bütün açıklamalar Türkçe.

Her konuda şunlar bulunur:
- açıklama ve tablolar;
- sesli dinlenebilen örnek cümleler;
- 💡 ipucu ve ⚠️ sık yapılan hata kutuları;
- kısa bir test.

Testte %60 ve üstü doğru yapılan konu tamamlanmış sayılır. Gramer ilerlemesi her profil için ayrı kaydedilir. **Devam et** düğmesi sıradaki bitmemiş konuyu açar; arama kutusu bütün konu içeriğinde arar.

| Seviye | Konular | Sayı |
|---|---|---|
| A1 | Alfabe ve okunuş, isimler ve artikeller, to be, zamirler, present simple, can, edatlar, saat ve tarih | 25 |
| A2 | Past simple ve continuous, used to, gelecek zamanlar, karşılaştırma, miktar sözcükleri, must / should / could, present perfect'e giriş | 22 |
| B1 | Present perfect ve continuous, past perfect, koşul cümleleri (0–2), wish, edilgen çatı, ilgi cümleleri, dolaylı anlatım, tahmin kipleri, question tags, öbek fiiller | 21 |
| B2 | Future perfect, third ve mixed conditionals, must have / should have, ettirgen çatı, "it is said that", bağlaçlar, artikel ve belirleyiciler, ortaç cümleleri, kelime türetme | 20 |
| C1 | Devrik cümleler, cleft yapılar, subjunctive, would rather, be to / be bound to, isimleştirme, temkinli dil, eksiltme, edat alan sözcükler, YDS'ye yönelik zaman uyumu ve bağlaç seçimi | 16 |
| C2 | Kibarlık için geçmiş zaman, geçmişten bakılan gelecek, başlık dili, karmaşık isim öbekleri, whatever / however, "Tired as he was", üslup, eşdizimler, deyimler, söylem, yanıltıcı kelimeler, İngiliz–Amerikan farkları, ileri noktalama | 17 |

### Gramer içeriğini düzenlemek
Kaynak dosyalar `araclar/gramer/a1.md` … `c2.md` içindedir. Değişiklikten sonra şu komutu çalıştır:

```
python araclar/gramer.py gramer.json
```

Biçim (satır başı işaretleri):
- `# Ünite` ünite başlığı
- `## id | Başlık` konu
- `::` konu listesinde görünen özet
- `###` ara başlık
- `-` madde
- `| a | b |` tablo
- `> İngilizce | Türkçe` örnek cümle
- `!!` ipucu kutusu
- `!x` sık yapılan hata kutusu
- `? Soru | *doğru | yanlış => açıklama` test sorusu

Derleyici şunları denetler:
- her konunun özeti olmalı;
- en az 2 örneği olmalı;
- en az 2 sorusu olmalı;
- tablo sütun sayıları tutmalı.

## Profiller, kayıt ve tema
- **Sunucu yok.** Bütün veriler yalnız bu cihazda, tarayıcının IndexedDB deposunda (`kelimebil_en`) durur. Tarayıcı verisini silersen ilerleme de gider; ara sıra Ayarlar → Veri → **Dışa aktar** ile JSON yedeği al.
- **Profiller.**
  - Sağ üstteki profil düğmesinden yeni profil eklenir, adı ve simgesi değiştirilir ya da profil silinir.
  - Her profilin kelimeleri, desteleri, gramer ilerlemesi ve istatistikleri ayrıdır.
  - Birden fazla profil varsa uygulama açılışta "Kim çalışıyor?" diye sorar.
  - İlk profil eski kayıt anahtarını (`yds_nd_v5`) kullanır. Bu yüzden önceki sürümdeki ilerleme ilk açılışta kendiliğinden bu profile taşınır.
- **Tema.** Üstteki 🌙/☀️ düğmesi koyu ve açık tema arasında geçiş yapar. Ayarlar → Görünüm ve Profil bölümünden "Cihaza göre" de seçilebilir.
- **Uygulamayı yükle.** Ayarlar'ın en üstündeki **Yükle** düğmesi iki şekilde çalışır:
  - Chrome, Edge ve Android'de tarayıcının yükleme penceresini açar.
  - iPhone/iPad ve Mac Safari'de adım adım ne yapılacağını gösterir.

  `service-worker.js` sayesinde uygulama internetsiz de açılır. Yükleme yalnız web adresinden (https veya localhost) açıldığında çalışır.

## Excel / CSV'den kelime yükleme
Kelimeler sekmesindeki **⬆ Yükle** düğmesini kullan (aynı işlem Ayarlar → Kelime Dosyaları → Yükle ile de yapılır).
1. **Excel örneği** veya **CSV örneği** dosyasını indir.
   - Sütunlar: `kelime`, `okunuş`, `anlam`, `tür`, `örnek`, `örnek_tr`, `eş`, `zıt`, `not`, `deste`, `seviye`.
   - Yalnız `kelime` ve `anlam` zorunludur.
   - Eş ve zıt anlamlar `;` ile ayrılır.
2. Dosyayı seç (.xlsx, .csv, .tsv veya .txt). Eski .xls biçimi okunmaz; Excel'de .xlsx olarak kaydet.
3. Önizlemede kaç kelimenin yeni, kaçının zaten listede olduğunu gör, sonra yükleme şeklini seç:
   - **Listeye ekle** (varsayılan): Yalnız yeni kelimeler eklenir; var olan kelimeler ve ilerlemeleri olduğu gibi kalır.
   - **⚠️ Mevcut listeyi sil, yalnız bu dosyayı kullan**: Kırmızı seçenektir ve ayrıca onay ister. Bu profildeki kelimeler ve kelime ilerlemesi silinir; gramer ilerlemesi ve ayarlar kalır.

`deste` sütunu kelimeleri adlandırılmış destelere toplar. Bu sütun boşsa kelimeler "Yüklenen kelimeler" destesine girer.

Şu işlemlerden önce durum otomatik olarak yedeklenir:
- dosyadan kelime yükleme;
- kelime listesini güncelleme;
- JSON içe aktarma;
- tüm verileri sıfırlama.

Ayarlar'daki **Son toplu değişikliği geri al** düğmesi bu yedeğe geri döner. **Kelimelerimi Excel olarak indir** bütün listeyi aynı biçimde dışa aktarır.

## Kelime listesi (`kelimeler.json`)
`kelimeler.json` dosyasına yeni kelime eklendiğinde uygulamanın altında bir uyarı çıkar. **Güncelle** dersen yeni kelimeler eklenir; öğrenilmiş kelimelerin ilerlemesi ve notları korunur. Kelimeler önce kimlikleriyle (`id`), sonra yazılışlarıyla eşleştirilir.

## Notlar
- **Eş / zıt anlamlar ve okunuş** ücretsiz `dictionaryapi.dev` sözlüğünden çekilir. Bunun için internet gerekir. Sonuçlar cihazda saklanır; bir kez bakılan kelime için bir daha istek gönderilmez.
- Sayfanın altında geliştirici bilgisi yer alır: Nurhat DUMAN ([Instagram](https://www.instagram.com/nurhatduman/)).
