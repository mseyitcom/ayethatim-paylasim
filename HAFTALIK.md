# Ayet Hatim · Haftalık sosyal medya akışı

Bu depo, Ayet Hatim'in Instagram, Facebook ve X paylaşımlarında kullanılan görselleri ve onları üreten betikleri tutar. Görseller herkese açıktır, çünkü Buffer onları buradaki adreslerden alır (`raw.githubusercontent.com/mseyitcom/ayethatim-paylasim/main/...`).

## Takvim (Europe/Istanbul, 10 Aralık 2026'da kullanıcıyla kararlaştırıldı)
- **07:00 · Günün Duası** (sabit seri), üç platform.
- **20:30 · dönüşümlü içerik** Instagram ve Facebook'ta; aynı içerik **X'te 13:00**.
- **Perşembe 20:30:** haftalık site tanıtımı (ör. "Cuma gecesi bir ayet de siz okuyun"; haftada yalnızca bir kez). X'te 13:00.
- **Cuma:** dönüşümlü içerik **10:30**'da ve cumaya dair (Cuma suresi, Kur'ân'la cuma); X dahil.
- **Kandil günleri:** kandil görseli **09:30** (insanlar gündüzden paylaşmaya başlıyor); o gün dönüşümlü içerik yerine geçer.
- Ramazan için ayrı plan önerilir (kullanıcıya sorulur).
- Kullanıcı, saatlerin istatistiklere göre ayarlanmasına izin verdi: en az 3–4 haftalık veriyle (`get_aggregated_post_metrics`, `list_posts` + `includeMetrics`) değiştirilir ve değişiklik kullanıcıya bildirilir.
- **Pazar 23:00 · hazırlık:** Pazartesi–pazar için 14 içerik hazırlanır ve kullanıcıya onaya sunulur. Kullanıcı aynı oturumda "onay" yazınca pazartesi–cuma gönderileri Buffer'da planlanır.
- **Çarşamba 23:00 · tamamlama:** Onaylanmış planın cumartesi ve pazar gönderileri Buffer'da planlanır. Buffer'ın ücretsiz planı en fazla 10 planlı gönderiye izin verdiği için (`scheduledPosts: 10`; 14 Aralık'ta görüldü: sınır **kanal başına** 10 planlı gönderi — pazartesi–cuma 10 gönderi kanalı doldurur) iş ikiye bölünür. Sınır aşılırsa Buffer hata verir: o zaman yalnızca sığanlar planlanır, kalanlar plan dosyasında boş kalır ve kullanıcıya bildirilir.

## Buffer
- Kuruluş: "My organization" `6b1a6e88afc9fcb8e15c53f2`, saat dilimi Europe/Istanbul.
- Kanallar:
  - Instagram ayethatim (business) `6b1a97a75ead0a865d808942`: `metadata.instagram = {type: "post", shouldShareToFeed: true}`
  - Facebook Ayet Hatim (page) `6b1a97ed5ead0a865d808d18`: `metadata.facebook = {type: "post"}`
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
      "seri": "Günün Duası",
      "kaynak": "Bakara 2/286",
      "gorsel": "2026-12/2026-12-14-0700.png",
      "metin_uzun": "Instagram ve Facebook için",
      "metin_x": "X için, en fazla 280 karakter",
      "alt": "Görsel açıklaması",
      "buffer": {"instagram": null, "facebook": null, "x": null}
    }
  ]
}
```

Onaydan sonra `onay: true` yapılır. Her planlanan gönderinin Buffer kimliği `buffer` alanına yazılır. Çarşamba görevi kimliği boş olan ve onaylanmış gönderileri planlar.

## Üretim
- Betikler `uretim/` klasöründedir: `ortak.py` (logo, gren, PNG'ye çevirme), `gunun_duasi.py` (kemer pencereli Günün Duası; her duaya yeni `SAHNE`), `ayet_gorsel.py` (metafor kartı örneği), `ozel_gun_kandil.py` (kandil görseli). Günlük dosya kalıbı: `gun_2026_12_10.py`.
- Yazı tipleri ve kaynak metinler özel `mseyitcom/AyetHatim` deposundan alınır (oturuma `add_repo` ile okuma erişimiyle eklenir) ve bu depoya konmaz:
  - `data/kaynak/font/AmasyaMushaf-Regular.ttf` ve `public/assets/fonts/figtree-800-latin.woff2` → `uretim/fonts/`
  - Arapça: `data/kaynak/abay-quran-diyanet-ist_v2026.4.txt` (genel ayet no, `diyanet-kuran.json` sayılarıyla bulunur)
  - Meal: `data/kaynak/tr.vakfi.txt` (`sure|ayet|metin`), birebir
- DM Sans ve Lora sistemde (`/usr/share/fonts/truetype/google-fonts`). PNG'ler Playwright ile `/usr/bin/google-chrome` üzerinden alınır.
- İçerik kuralları, tasarım kararları ve daha önce kullanılan ayetler claude.ai'deki "Ayet Hatim" projesinin `claude/calisma-kurallari.md` dokümanındadır. Her hafta önce o okunur, sonra "Yapılanlar" satırı güncellenir.

## Metin kuralları (hesap yeni; 10 Aralık)
- Kanca soru → sitedeki mealin tamamı → kısa, doğrulanmış ek bilgi → "💬 … Yorumlara yazın." ve "🔖 … kaydedin." → en fazla 3 etiket (#ayethatim + 2).
- "Sıradaki konu" sorusu ve sure bağlantısı şimdilik yok. X sürümü 280 karakteri aşmaz.
- Dini gün adları Türkçe yazımla: Regaip, Miraç, Berat, Kadir.
- Dua kartlarında ve açıklamalarda kıssadaki kişiler duanın özüne uygun biçimde anılır; dikkat dağıtan ya da yadırganacak nitelemeler başlıkta ve açıklamada kullanılmaz (23 Aralık, kullanıcı: A'râf 126 için "Firavun'un sihirbazlarının duası" alakasız bulundu; başlık "Tehdit karşısında sabır duası" yapıldı, açıklamada "Hz. Mûsâ'nın mucizesini görüp iman edenler" denildi). Bilgi doğru olsa da önce kişinin ne yaptığı (iman etti, sabretti) anlatılır.
- Görsellerde örnek hesapların düzeni kopyalanmaz. Günün Duası her duaya özel, anlamlı sahne ister (süs deseni yok).
