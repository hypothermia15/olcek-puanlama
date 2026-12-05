> [!TIP]
> **Canlı Uygulama (GitHub Pages):** [**Rehberi Doğrudan Aç →**](https://hypothermia15.github.io/olcek-puanlama/) · **Tüm 27 Rehber:** [GitHub Ana Sayfa](https://github.com/hypothermia15#rehberler) *(12 Aralık 2026 itibarıyla [miracbarisusta.com](https://miracbarisusta.com/rehberler/)'da da yayında)*

# Ölçek Puanlama

Çocuk ve ergen psikiyatrisinde kullanılan **51 ölçeğin** doğrulanmış ham puanlama formülleri: etkileşimli tarayıcı hesaplayıcısı, canlı SVG profil grafikleri ve eşlenik Excel çalışma kitabı.

**Canlı uygulama:** https://hypothermia15.github.io/olcek-puanlama/

![Önizleme](og-image.png)

## Öne Çıkan Özellikler

- **Tam gizlilik & çevrimdışı PWA:** Tüm hesaplamalar yalnızca tarayıcıda yapılır; hiçbir hasta veya yanıt verisi sunucuya gönderilmez.
- **Canlı Görsel Profil (SVG Çubuk + Radar Grafik):** Maddeler girildikçe her alt ölçeğin kuramsal `min–maks` aralığındaki yüzdelik dolumu, doğrulanmış Türkçe kesme çizgileri ve çok boyutlu ölçeklerde etkileşimli radar profili anlık güncellenir.
- **Klinik Alan Filtreleme & Hızlı Erişim:** 7 klinik alan filtresi, `Ctrl+K` / `/` hızlı arama, `★ Favori` ölçek sabitleme, `Açık / Sepya / Koyu` 3 okuma teması ve `Aa / Aa+ / Aa++` yazı boyutu kontrolü.
- **Hızlı Giriş, Örnek Vaka & Raporlama:** Tıklama veya klavyeden rakam dizisiyle hızlı doldurma, eğitim amaçlı tek tık `Örnek doldur`, özet metin / SPSS satırı / JSON kopyalama-indirme ve beyaz zeminli `Yazdır / PDF` klinik puanlama çıktısı.

## Dosyalar

| Dosya | İçerik |
| --- | --- |
| `index.html` | Tek dosyalık tarayıcı hesaplayıcısı (51 ölçek, 344 çıktı, canlı SVG grafikler, 3 tema). |
| `olcek-puanlama.xlsx` | Her ölçek için puanlama sayfası + `ENVANTER` ve `DENETİM` sayfaları. |
| `assets/img/kapak-levha.jpg` | Özgün editoryal psikometri kapak levhası. |
| `tests/test_olcek_esitligi.py` | Excel çalışma kitabı ile `index.html` arasındaki 51 ölçek × 344 formül tutarlılığını sınayan otomatik test. |
| `DOGRULAMA_ISSUELARI.md` | Türkçe uyarlama literatürüyle yapılan doğrulama günlüğü ve kalan 10 açık teyit notu. |

## Denetim Durumu (Aralık 2026)

- **51 ölçek**, toplam **344 hesaplanan çıktı** (alt ölçek ve toplam puanlar).
- **29 ölçekte** formül/not iyileştirmesi ve Türkçe kaynak teyidi işlendi; son doğrulama turunda **MOKSL (Ruminasyon 2, 8, 31–37)**, **ÇDKA/CCTQ (1–5 kodlama & 6−x)**, **ESKÖ/SAS-A (18 madde + 4 dolgu)**, **ABTÖ (5−x ters kodlama)** ve **OAS (sıfır koruması)** formülleri Excel ve HTML'de eşzamanlı düzeltildi.
- **12 teyit bekleyen ölçek** birincil Türkçe makalelerle kapatıldı (`TEMPS-A` Vahip 2005, `Buss-Perry` Madran 2013, `LSAS` Soykan 2003, `PARI` Le Compte 1978, `BAPİ-Ergen` Ögel 2012, `ÇYDA` Yılmaz 2011, `Piers-Harris` Öner 1996, `PSYRATS` Mortan Sevi 2016 vb.).
- **10 ölçek** telifli geçerlik anahtarı / baskı varyasyonu / T-puanı gereksinimi nedeniyle açık uyarı notuyla korunur (ayrıntılar: [DOGRULAMA_ISSUELARI.md](DOGRULAMA_ISSUELARI.md)).

## Doğrulama Testi

```bash
python3 tests/test_olcek_esitligi.py
```

## Klinik ve Telif Uyarısı

Bu araç yalnızca **ham puan** hesaplar; norm, T puanı ya da tanı üretmez ve klinik değerlendirmenin yerini tutmaz. Ölçeklerin ve puanlama anahtarlarının telif hakları kendi yazarlarına ve yayıncılarına aittir; bu depoda hiçbir ölçeğin madde metni (soru formu) yer almaz.

## Lisans ve Atıf

© 2026 Miraç Barış Usta. Tüm hakları saklıdır; ayrıntılar için [LICENSE](LICENSE). Akademik atıf için [CITATION.cff](CITATION.cff) dosyasını kullanabilirsiniz.
