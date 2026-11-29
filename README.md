# Ölçek Puanlama

Çocuk ve ergen psikiyatrisinde kullanılan **51 ölçeğin** ham puanlama formülleri: tarayıcı hesaplayıcısı ve Excel çalışma kitabı.

**Canlı uygulama:** https://hypothermia15.github.io/olcek-puanlama/

![Önizleme](og-image.png)

- **Tam gizlilik:** Tüm hesaplamalar yalnızca tarayıcıda yapılır; hiçbir hasta veya yanıt verisi sunucuya gönderilmez, kaydedilmez.
- **Hızlı giriş ve SPSS aktarımı:** Maddeler tıklanarak ya da klavyeden rakam dizisiyle hızlıca girilebilir; sonuçlar özet metin veya tek satırlık SPSS çıktısı olarak kopyalanabilir.
- **Çevrimdışı kullanım (PWA):** Poliklinik ve servis ortamında internet bağlantısı olmadan da çalışır.

## Dosyalar

| Dosya | İçerik |
| --- | --- |
| `index.html` | Tek dosyalık tarayıcı hesaplayıcısı (51 ölçek, 344 hesaplanan çıktı). |
| `olcek-puanlama.xlsx` | Her ölçek için puanlama sayfası + `ENVANTER` ve `DENETİM` sayfaları. |
| `tests/test_olcek_esitligi.py` | Excel çalışma kitabı ile `index.html` arasındaki ölçek/hücre/formül tutarlılığını sınayan otomatik test. |
| `DOGRULAMA_ISSUELARI.md` | Türkçe uyarlama makalesiyle teyit bekleyen 22 ölçeğin ayrıntılı listesi. |

## Denetim Durumu (Kasım 2026)

- **51 ölçek**, toplam **344 hesaplanan çıktı** (alt ölçek ve toplam puanlar).
- **17 ölçekte** önceki formül hataları düzeltildi; değişen her Excel hücresinde eski formülü gösteren not bulunur.
- **22 ölçek** "Kontrol edin" olarak işaretlidir (madde dağılımı veya kesme puanları Türkçe uyarlama makalesiyle teyit edilmelidir). Bu ölçekleri kullanmadan önce arayüzdeki uyarı notuna ve `DENETİM` sayfasına bakın.
- Conners Öğretmen (Goyette 1978), ÇATÖ (Birmaher 1999) ve ÇDÖ ters maddeleri (Kovacs) özgün anahtarlara göre yazılmıştır; Türkçe formlarla karşılaştırılmalıdır.

## Katkıda Bulunun (Açık Doğrulama)

Türkçe geçerlik-güvenirlik makalesine erişiminiz olan bir ölçeğin puanlama anahtarını teyit ederek katkı verebilirsiniz:

1. [DOGRULAMA_ISSUELARI.md](DOGRULAMA_ISSUELARI.md) dosyasından veya **Issues** sekmesinden `dogrulama-bekliyor` etiketli bir ölçek seçin.
2. İlgili Türkçe makale künyesiyle birlikte doğru madde dağılımını / ters maddeleri paylaşın.
3. Yerel doğrulama testini çalıştırın:

```bash
python3 tests/test_olcek_esitligi.py
```

## Klinik ve Telif Uyarısı

Bu araç yalnızca **ham puan** hesaplar; norm, T puanı ya da tanı üretmez ve klinik değerlendirmenin yerini tutmaz. Ölçeklerin ve puanlama anahtarlarının telif hakları kendi yazarlarına ve yayıncılarına aittir; bu depoda hiçbir ölçeğin madde metni (soru formu) yer almaz.

## Lisans ve Atıf

© 2026 Miraç Barış Usta. Tüm hakları saklıdır; ayrıntılar için [LICENSE](LICENSE). Akademik atıf için sağ sütundaki **"Cite this repository"** düğmesini veya [CITATION.cff](CITATION.cff) dosyasını kullanabilirsiniz.

---

## About (English)

**Ölçek Puanlama** is a client-side raw-score calculator (`index.html`) and companion Excel workbook (`olcek-puanlama.xlsx`) covering **51 rating scales** commonly used in child and adolescent psychiatry in Türkiye. No copyrighted scale items are distributed; all calculations run locally in the browser with zero data transmission, keyboard rapid-entry support, SPSS-ready copy output, and offline PWA capability. Developed and audited by Assoc. Prof. Miraç Barış Usta (Ondokuz Mayıs University).
