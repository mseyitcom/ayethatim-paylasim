# Ayet Hatim · Haftalık sosyal medya akışı

Bu depo, Ayet Hatim'in Instagram, Facebook ve X paylaşımlarında kullanılan görselleri ve onları üreten betikleri tutar. Görseller herkese açıktır, çünkü Buffer onları buradaki adreslerden alır (`raw.githubusercontent.com/mseyitcom/ayethatim-paylasim/main/...`).

## Takvim
- Her gün **07:00 Günün Duası** (sabit seri) ve **16:00 dönüşümlü içerik** paylaşılır (Europe/Istanbul).
- **Pazar 23:00 · hazırlık:** Pazartesi–pazar için 14 içerik hazırlanır ve kullanıcıya onaya sunulur. Kullanıcı aynı oturumda "onay" yazınca pazartesi–cuma gönderileri Buffer'da planlanır.
- **Çarşamba 23:00 · tamamlama:** Onaylanmış planın cumartesi ve pazar gönderileri Buffer'da planlanır. Buffer'ın ücretsiz planı kanal başına en fazla 10 planlı gönderiye izin verdiği için iş ikiye bölünür.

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
- Yazı tipleri ve kaynak metinler özel `mseyitcom/AyetHatim` deposundan alınır ve bu depoya konmaz:
  - `data/kaynak/font/AmasyaMushaf-Regular.ttf` ve `public/assets/fonts/figtree-800-latin.woff2` → `uretim/fonts/`
  - Arapça: `data/kaynak/abay-quran-diyanet-ist_v2026.4.txt` (genel ayet no, `diyanet-kuran.json` sayılarıyla bulunur)
  - Meal: `data/kaynak/tr.vakfi.txt` (`sure|ayet|metin`), birebir
- DM Sans ve Lora sistemde (`/usr/share/fonts/truetype/google-fonts`). PNG'ler Playwright ile `/usr/bin/google-chrome` üzerinden alınır.
- İçerik kuralları, tasarım kararları ve daha önce kullanılan ayetler claude.ai'deki "Ayet Hatim" projesinin `claude/calisma-kurallari.md` dokümanındadır. Her hafta önce o okunur, sonra "Yapılanlar" satırı güncellenir.
