# Ayet Hatim · Haftalık sosyal medya akışı

Bu depo, Ayet Hatim'in Instagram, Facebook ve X paylaşımlarında kullanılan görselleri ve onları üreten betikleri tutar. Görseller herkese açıktır, çünkü Buffer onları buradaki adreslerden alır (`raw.githubusercontent.com/mseyitcom/ayethatim-paylasim/main/...`).

## Takvim (Europe/Istanbul, 10 Aralık 2026'da kullanıcıyla kararlaştırıldı)
- **X'e günde tek gönderi (kullanıcı, 1 Ocak 2027):** X'e yalnızca 07:00 sabah kartı gider. Kandil ve bayram gününde onun yerine özel gün kartı gider. Diğer gönderilerde plan dosyasına `"x": false` yazılır, `saat_x` ve `metin_x` hazırlanmaz, `buffer.x` = `"yok"` olur ve X'e hiçbir şey planlanmaz. Reels ve videolar da kullanıcı istemedikçe X'e gitmez. Görev komutunda "X'te 13:00" ya da "her kanal için" geçse de bu kurala uyulur.
- **07:00 · Sabah kartı** (24 Aralık 2026'dan beri; Günün Duası kullanıcının isteğiyle durduruldu: görsel olarak yeterince estetik bulunmadı, etkileşimi düşüktü). Kısa, güçlü bir ayet cümlesi + güçlü tek görsel; akşam kartlarından ayrı renk konsepti. Instagram ve Facebook'ta 9 sn'lik, **sesli** dikey Reels, X'te görsel.
  - Ses (29 Aralık 2026, kullanıcı): sessiz Reels hazırlanmaz. Videoya hafif, sözsüz fon müziği ve doğa sesi gömülür: `uretim/ses.py` → `sesli_uret(kart_png, mp4, tohum, doga)`. Tohum gönderinin tarihidir (ör. "2027-01-04-0700"); böylece her videonun ezgisi farklı, tınısı benzer olur. Doğa sesi kartın konusuna göre seçilir ve hafta içinde çeşitlenir (kullanıcı): `kus` (sabah, ev, bahçe), `ruzgar` (dağ, zaman, yol), `su` (çağlayan dere: rahmet, huzur, cami avlusu), `gece` (cırcır böceği: gece sahneleri). **Tilavet kullanılmaz.** Görev komutunda yalnızca hareket.py yazsa da ses.py kullanılır; akşam kartı Reels olursa onda da.
- **20:30 · dönüşümlü içerik** yalnızca Instagram ve Facebook'ta (1 Ocak 2027'ye kadar X'te 13:00'teydi).
  - **`saat_instagram` (29 Aralık 2026, kullanıcı onayladı; 2 ve 9 Ocak denemesi):** plan dosyasında bu alan varsa Instagram gönderisi o saatte planlanır; Facebook `saat` ile gider. Görev komutunda yalnızca `saat` geçse de bu alana uyulur. O iki gün akşam kartı Instagram'da 13:00'te, günün "Fark ettiniz mi?" Reels'i 20:30'dadır; akşama ikisi birden konmaz.
- **Perşembe 20:30:** haftalık site tanıtımı (ör. "Cuma gecesi bir ayet de siz okuyun"; haftada yalnızca bir kez). X'e gitmez.
- **Cuma:** dönüşümlü içerik **10:30**'da ve cumaya dair (Cuma suresi, Kur'ân'la cuma). X'e gitmez.
- **Kandil günleri:** kandil görseli **09:30** (insanlar gündüzden paylaşmaya başlıyor); o gün dönüşümlü içerik yerine geçer.
- Ramazan için ayrı plan önerilir (kullanıcıya sorulur).
- Kullanıcı (24 Aralık) içerik yapısının da etkileşime göre zamanla düzenlenmesini istedi: pazar hazırlığı her hafta son 2–4 haftanın metriklerine bakar, içerik karışımını ayarlar ve kısa bir notla bildirir.
- Kullanıcı, saatlerin istatistiklere göre ayarlanmasına izin verdi: en az 3–4 haftalık veriyle (`get_aggregated_post_metrics`, `list_posts` + `includeMetrics`) değiştirilir ve değişiklik kullanıcıya bildirilir.
- **Pazar 23:00 · hazırlık:** Pazartesi–pazar için 14 içerik hazırlanır ve kullanıcıya onaya sunulur. Kullanıcı aynı oturumda "onay" yazınca pazartesi–cuma gönderileri Buffer'da planlanır.
- **Çarşamba 23:00 · tamamlama:** Onaylanmış planın cumartesi ve pazar gönderileri Buffer'da planlanır. Buffer'ın ücretsiz planı en fazla 10 planlı gönderiye izin verdiği için (`scheduledPosts: 10`; 14 Aralık'ta görüldü: sınır **kanal başına** 10 planlı gönderi — pazartesi–cuma 10 gönderi kanalı doldurur) iş ikiye bölünür. Sınır aşılırsa Buffer hata verir: o zaman yalnızca sığanlar planlanır, kalanlar plan dosyasında boş kalır ve kullanıcıya bildirilir.

## Buffer
- Kuruluş: "My organization" `6b1a6e88afc9fcb8e15c53f2`, saat dilimi Europe/Istanbul.
- Kanallar:
  - Instagram ayethatim (business) `6b1a97a75ead0a865d808942`: görsel `metadata.instagram = {type: "post", shouldShareToFeed: true}`; video (sabah kartı Reels'i) `{type: "reel", shouldShareToFeed: true}`
  - Facebook Ayet Hatim (page) `6b1a97ed5ead0a865d808d18`: görsel `metadata.facebook = {type: "post"}`; dikey video `{type: "reel"}`
  - X AyetHatim `6b1a98285ead0a865d80902f`: metin en fazla 280 karakter
- Görsel: önce bu depoya gönderilir, sonra `upload_asset` (url = raw adres) ile Buffer'a alınır. Gönderi `create_post` ile, `mode: customScheduled`, `dueAt: YYYY-MM-DDT07:00:00+03:00` / `16:00`, `schedulingType: automatic` ve `altText` ile oluşturulur.
- Ücretli tanıtım yapılmaz. `shareNow` kullanılmaz.

## Plan dosyası
`planlar/YYYY-Www.json` (ISO haftası):

```json
{
  "hafta": "2026-W51",
  "onay": false,
  "gonderiler": [
    {
      "tarih": "2026-12-14",
      "saat": "07:00",
      "saat_x": "07:00",
      "seri": "Sabah kartı (fotoğraflı)",
      "kaynak": "Necm 53/39–40",
      "gorsel": "2026-12/2026-12-28-0700.png",
      "video": "videolar/2026-12/2026-12-28-0700-sabah-necm.mp4",
      "instagram_tur": "reel", "facebook_tur": "reel",
      "metin_uzun": "Instagram ve Facebook için",
      "metin_x": "X için, en fazla 280 karakter",
      "alt": "Görsel açıklaması",
      "buffer": {"instagram": null, "facebook": null, "x": null}
    }
  ]
}
```

`video` varsa Instagram ve Facebook'a video (reel) gider, X'e `gorsel`. İsteğe bağlı `saat_instagram` yalnızca Instagram'ın saatini değiştirir. `"x": false` olan gönderi X'e gitmez. Onaydan sonra `onay: true` yapılır. Her planlanan gönderinin Buffer kimliği `buffer` alanına yazılır. Çarşamba görevi kimliği boş olan ve onaylanmış gönderileri planlar.

## Üretim
- Betikler `uretim/` klasöründedir: `ortak.py` (logo, gren, PNG'ye çevirme), `sabah_28_03.py` (sabah kartı örneği: fotoğraflı ve kâğıt zeminli grafik kartlar), `hareket.py` (kart PNG'sinden 1080×1920 yakınlaşma videosu, tek başına sessizdir), `ses.py` (karttan sesli Reels; hareket.py'yi kendisi çağırır), `kartlar_28_03.py` (akşam kartları örneği), `plan_w53.py` (plan dosyası üretimi ve tırnaklı meal denetimi), `gunun_duasi.py` (eski Günün Duası, artık kullanılmıyor), `ayet_gorsel.py` (metafor kartı örneği), `ozel_gun_kandil.py` (kandil görseli). Günlük dosya kalıbı: `gun_2026_12_10.py`.
- Yazı tipleri ve kaynak metinler özel `mseyitcom/AyetHatim` deposundan alınır (oturuma `add_repo` ile okuma erişimiyle eklenir) ve bu depoya konmaz:
  - `data/kaynak/font/AmasyaMushaf-Regular.ttf` ve `public/assets/fonts/figtree-800-latin.woff2` → `uretim/fonts/`
  - Arapça: `data/kaynak/abay-quran-diyanet-ist_v2026.4.txt` (genel ayet no, `diyanet-kuran.json` sayılarıyla bulunur)
  - Meal: `data/kaynak/tr.vakfi.txt` (`sure|ayet|metin`), birebir
- Sabah kartı başlık yazı tipi Playfair Display: `npm i @fontsource/playfair-display`, `files/playfair-display-latin(-ext)-{400,700,800,900}-{normal,italic}.woff2` dosyaları `uretim/fonts/` altına; `uretim/sabah.css` bunları unicode aralıklarıyla tanımlar.
- Sabah kartı fotoğrafları Figma'da (`DBAH9TDtPsx5gxCMRlfqGZ`, generate_image) üretilir, haftaya ait tarih başlıklı ayrı Section'a konur; www.figma.com bu ortamdan indirilemiyorsa kullanıcı dışa aktarıp gönderir. Fotoğraflar `uretim/fotolar/` altına JPEG (1080×1350) olarak konur.
- Sabah kartı renkleri: fotoğraflıda koyu sinematik fotoğraf + üstte karartma, krem yazı, mercan vurgu `#f29b7a`; grafikte kâğıt `#f3ece2`, mürekkep `#1e1a16`, kiremit `#b23b26`. Akşam kartları krem/yeşil/altın düzende kalır.
- DM Sans ve Lora sistemde (`/usr/share/fonts/truetype/google-fonts`). PNG'ler Playwright ile `/usr/bin/google-chrome` üzerinden alınır.
- İçerik kuralları, tasarım kararları ve daha önce kullanılan ayetler claude.ai'deki "Ayet Hatim" projesinin `claude/calisma-kurallari.md` dokümanındadır. Her hafta önce o okunur, sonra "Yapılanlar" satırı güncellenir.

## Metin kuralları (hesap yeni; 10 Aralık)
- Kanca soru → sitedeki mealin tamamı → kısa, doğrulanmış ek bilgi → "💬 … Yorumlara yazın." ve "🔖 … kaydedin." → en fazla 3 etiket (#ayethatim + 2).
- "Sıradaki konu" sorusu ve sure bağlantısı şimdilik yok. X sürümü 280 karakteri aşmaz.
- Dini gün adları Türkçe yazımla: Regaip, Miraç, Berat, Kadir.
- Dua kartlarında ve açıklamalarda kıssadaki kişiler duanın özüne uygun biçimde anılır; dikkat dağıtan ya da yadırganacak nitelemeler başlıkta ve açıklamada kullanılmaz (23 Aralık, kullanıcı: A'râf 126 için "Firavun'un sihirbazlarının duası" alakasız bulundu; başlık "Tehdit karşısında sabır duası" yapıldı, açıklamada "Hz. Mûsâ'nın mucizesini görüp iman edenler" denildi). Bilgi doğru olsa da önce kişinin ne yaptığı (iman etti, sabretti) anlatılır.
- Görsellerde örnek hesapların düzeni kopyalanmaz; örneklerden tür ve fikir alınır. Sabah kartında büyük yazı ayetin birebir meal parçasıdır (kendi yorum cümlemiz değil); kaynak kartta "SURE · ayet" biçiminde.
