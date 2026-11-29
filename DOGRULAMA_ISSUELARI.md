# Doğrulama Bekleyen Ölçekler — GitHub Issue Listesi

Bu dosya, `olcek-puanlama.xlsx` (`DENETİM` sayfası) ve `index.html` içindeki **22 teyit bekleyen ölçek** için hazırlanmış hazır GitHub Issue taslaklarını içerir.

> [!TIP]
> Depoyu GitHub'a yükledikten sonra `python3 tools/issue_ac.py --dry-run` ile önizleyip `--apply` ile tüm Issue'ları tek seferde açabilirsiniz (`gh` CLI veya `GITHUB_TOKEN` ile çalışır).

## Özet Tablo

| # | Ölçek | Excel Sayfası | Madde | Teyit Gereken Nokta |
| --- | --- | --- | --- | --- |
| 1 | SRS-2 | `SRS` | 65 | Ters maddeler doğru. "Kesme 80?" ham puan için doğrulanmış bir değer değil; SRS-2 T puanıyla yorumlanır. Alt ölçekler (SCI/RRB) hesaplanmıyor. |
| 2 | Rosenberg Benlik Saygısı (yalnız 1. alt ölçek) | `ROSENBERG BENLİK SAYGISI` | 10 | 2–12. alt ölçeklerde aynı formülde hem (2−x), (x−1) hem ham x kullanılıyor; 0/1 da girilse 1/2 de girilse bazı maddeler yanlış ölçekte toplanır. "İşaretli maddeler" notları hangi maddeye ait olduğunu göstermiyor. Çuhadaroğlu (1986) anahtarıyla madde madde kontrol edilmeli. Benlik Saygısı alt ölçeği Likert toplamı olarak hesaplanıyor; özgün Türkçe puanlama Guttman (0–6) tipidir. |
| 3 | Maudsley OKB Soru Listesi (MOKSL) | `MAUDSLEY OKB` | 37 | Kontrol, temizlik, yavaşlık, kuşku maddeleri Hodgson-Rachman anahtarıyla birebir uyumlu. Ruminasyon (2, 8, 31, 37) teyit edilemedi. Hücrelere "anahtar yönde" yanıt (1/0) girilmeli; bazı maddeler "Yanlış" yanıtla puan alır. Toplam formülü yok. |
| 4 | Buss-Perry Saldırganlık Ölçeği | `BUSS PERRY SALDIRGANLIK ÖLÇEĞİ` | 29 | Kesme aralıklarında 58 ve 111 boşta kalıyor (<58 / 59–110 / >111). |
| 5 | TEMPS-A | `TEMPS-A` | 99 | Alt ölçek madde blokları ve kesme puanları teyit edilemedi. |
| 6 | Conners Öğretmen (CTRS-28) | `CONNERS ÖĞRETMEN` | 28 | Satır 2–4 yeniden yazıldı (Goyette anahtarı). Dereboy ve ark. Türkçe uyarlamasının madde dağılımıyla mutlaka karşılaştırın. |
| 7 | Conners Ebeveyn (CPRS-48) | `CONNERS EBEVEYN` | 48 | Notlarla tutarlı; ancak Goyette (1978) CPRS-48 anahtarından farklı (ör. davranım sorunu 21, 22, 33, 34, 39 yerine 17, 29, 35, 36, 38). Dereboy Türkçe anahtarıysa sorun yok; teyit edin. |
| 8 | Piers-Harris Öz Kavramı Ölçeği | `PIERS HARRIS OZ KAVRAMI` | 80 | Alt ölçekler ve toplam iç tutarlı (her madde toplamda ve alt ölçeklerde aynı yönde). Türkçe anahtarla teyit edilemedi. |
| 9 | Liebowitz Sosyal Kaygı Ölçeği (LSAS) | `LİEBOWİTZ SOSYAL KAYGI` | 48 | Kesme aralıklarının sınırları çakışıyor (65, 80, 95 iki aralıkta). |
| 10 | Aile Hayatı ve Çocuk Yetiştirme Tutum Ölçeği (PARI) | `PARI` | 60 | Demokratik tutum alt ölçeğinde yalnız 2, 29, 44 ters puanlanıyor; Türkçe PARI anahtarıyla teyit edin. |
| 11 | BRIEF Öğretmen | `BRIEF-Öğretmen` | 86 | Tutarsızlık/olumsuzluk formülleri ebeveyn formundan kopyalanmış; öğretmen madde çiftleriyle güncellenmeli. |
| 12 | Çocukluk Dönemi Kronotip Anketi (17–26) | `Çocukluk Dönemi Kronotipi Anket` | 10 | a=0…e=4 kodlamayla 10 maddenin aralığı 0–40 olur; ≤23 / ≥33 kesmeleri özgün CCTQ’da 1–5 kodlamalı 10–49 aralığı içindir. Türkçe form kodlaması 1–5 ise kesmeler bu sayfada ~10 puan düşük okunur. |
| 13 | Açık Agresyon Ölçeği | `AÇIK AGRESYON ÖLÇEĞİ` | 5 | Özgün OAS ağırlıkları sözel ×1, eşya ×2, kendine ×3, başkalarına ×4’tür; sayfadaki +1/+2/+2 eklemeleri bu ağırlıklarla uyuşmuyor. Kullanılan Türkçe puanlamayı teyit edin. |
| 14 | BAPI-Ergen | `BAPI-Ergen` | 25 | Ağırlıklandırma (ortalama + B12, toplamda /2, /5, /6) teyit edilemedi. |
| 15 | Çocuklarda Yeme Davranışı Anketi (ÇYDA) | `Çocuklarda Yeme Davr. Anketi` | 35 | Özgün CEBQ dağılımından farklı (ör. keyif alma 1,5,20,22; tokluk 3,17,21,26,30; seçicilik 7,10,16,24,32,33) ve özgünde 3, 4, 10, 16, 32 ters puanlanır. Türkçe uyarlamanın (Yılmaz ve ark. 2011) anahtarıyla teyit edin. |
| 16 | Ebeveyn Stres Ölçeği | `Ebeveyn Stres Ölçeği` | 101 | Uyumluluk/Talepkârlık/Yeterlik madde numaraları özgün PSI sırasından farklı (özgünde 28–38, 39–47, 48–60). Türkçe form sırası buysa sorun yok. |
| 17 | Ergenler İçin Sosyal Kaygı Ölçeği (ESKÖ) | `Ergenler İçin Sosyal Kaygı Ölçe` | 22 | 15. madde hem Genel hem Yeni Durumlar alt ölçeğinde; 2, 7, 11, 13, 16, 18. maddeler hiç kullanılmıyor (22 maddenin 4’ü dolgu olsa bile 18 puanlanan madde olmalı). Aydın ve Sütçü (2007) anahtarıyla teyit edin. |
| 18 | PSYRATS | `PSYRATS` | 17 | Özgün PSYRATS’ta ters puanlanan madde yok; 11. madde ters alınıyor — Türkçe yönergeyle teyit edin. |
| 19 | PARQ (Ebeveyn-Ergen İlişki) | `PARQ` | 70 | 41 ve 45. maddeler iki alt ölçekte (notta haksızlık 45, formülde 41); 26. madde puanlanmıyor. Kaynakla teyit edin. |
| 20 | Akran İlişkileri Ölçeği | `Akran İlişkileri Ölçeği` | 18 | 4. madde hem Bağlılık hem Sadakat’te; 5. madde hiçbir alt ölçekte yok. Muhtemelen birindeki 4 aslında 5 — kaynakla teyit edip düzeltin. |
| 21 | Anne Baba Tutum Ölçeği (ABTÖ) | `Anne Baba Tutum Ölç (ABTÖ)` | 26 | Ters puanlama (4−x) ile yapılıyor; 1–4 Likert ise 5−x olmalı. 12. madde ters puanlanmıyor; teyit edin. |
| 22 | Çocuklar İçin Depresyon Ölçeği (ÇDÖ / CDI) | `ÇDÖ (CDI)` | 27 | Ters madde listesi Kovacs’ın özgün seçenek sırasına göredir; kullandığınız Türkçe formda a/b/c sırasının aynı olduğunu kontrol edin. |

---

### 1. [Doğrulama] SRS-2 — Türkçe uyarlama anahtarı teyidi

## Ölçek Bilgisi

- **Ölçek adı:** SRS-2
- **Excel sayfa adı:** `SRS`
- **Madde sayısı:** 65
- **Yanıt aralığı:** 0–3
- **Hesaplanan çıktılar (1):** TOPLAM (ham)

## Denetim Notu (Teyit Gereken Nokta)

> Ters maddeler doğru. "Kesme 80?" ham puan için doğrulanmış bir değer değil; SRS-2 T puanıyla yorumlanır. Alt ölçekler (SCI/RRB) hesaplanmıyor.

## Kontrol Listesi

- [ ] Türkçe geçerlik-güvenirlik makalesindeki özgün madde dağılımı kontrol edildi
- [ ] Ters puanlanan maddeler ve yanıt kodlama aralığı doğrulandı
- [ ] Kesme puanı / alt ölçek formülleri teyit edildi
- [ ] Kaynak künyesi (DOI / PMID / tez / makale) yorum olarak eklendi
- [ ] Gerekli güncelleme `olcek-puanlama.xlsx` ve `index.html` üzerinde yapılıp `tests/test_olcek_esitligi.py` ile doğrulandı

---

### 2. [Doğrulama] Rosenberg Benlik Saygısı (yalnız 1. alt ölçek) — Türkçe uyarlama anahtarı teyidi

## Ölçek Bilgisi

- **Ölçek adı:** Rosenberg Benlik Saygısı (yalnız 1. alt ölçek)
- **Excel sayfa adı:** `ROSENBERG BENLİK SAYGISI`
- **Madde sayısı:** 10
- **Yanıt aralığı:** 1–4
- **Hesaplanan çıktılar (1):** Benlik Saygısı

## Denetim Notu (Teyit Gereken Nokta)

> 2–12. alt ölçeklerde aynı formülde hem (2−x), (x−1) hem ham x kullanılıyor; 0/1 da girilse 1/2 de girilse bazı maddeler yanlış ölçekte toplanır. "İşaretli maddeler" notları hangi maddeye ait olduğunu göstermiyor. Çuhadaroğlu (1986) anahtarıyla madde madde kontrol edilmeli. Benlik Saygısı alt ölçeği Likert toplamı olarak hesaplanıyor; özgün Türkçe puanlama Guttman (0–6) tipidir.

## Kontrol Listesi

- [ ] Türkçe geçerlik-güvenirlik makalesindeki özgün madde dağılımı kontrol edildi
- [ ] Ters puanlanan maddeler ve yanıt kodlama aralığı doğrulandı
- [ ] Kesme puanı / alt ölçek formülleri teyit edildi
- [ ] Kaynak künyesi (DOI / PMID / tez / makale) yorum olarak eklendi
- [ ] Gerekli güncelleme `olcek-puanlama.xlsx` ve `index.html` üzerinde yapılıp `tests/test_olcek_esitligi.py` ile doğrulandı

---

### 3. [Doğrulama] Maudsley OKB Soru Listesi (MOKSL) — Türkçe uyarlama anahtarı teyidi

## Ölçek Bilgisi

- **Ölçek adı:** Maudsley OKB Soru Listesi (MOKSL)
- **Excel sayfa adı:** `MAUDSLEY OKB`
- **Madde sayısı:** 37
- **Yanıt aralığı:** 0–1
- **Hesaplanan çıktılar (5):** Kontrol etme, Temizlik, Yavaşlık, Kuşku, Ruminasyon

## Denetim Notu (Teyit Gereken Nokta)

> Kontrol, temizlik, yavaşlık, kuşku maddeleri Hodgson-Rachman anahtarıyla birebir uyumlu. Ruminasyon (2, 8, 31, 37) teyit edilemedi. Hücrelere "anahtar yönde" yanıt (1/0) girilmeli; bazı maddeler "Yanlış" yanıtla puan alır. Toplam formülü yok.

## Kontrol Listesi

- [ ] Türkçe geçerlik-güvenirlik makalesindeki özgün madde dağılımı kontrol edildi
- [ ] Ters puanlanan maddeler ve yanıt kodlama aralığı doğrulandı
- [ ] Kesme puanı / alt ölçek formülleri teyit edildi
- [ ] Kaynak künyesi (DOI / PMID / tez / makale) yorum olarak eklendi
- [ ] Gerekli güncelleme `olcek-puanlama.xlsx` ve `index.html` üzerinde yapılıp `tests/test_olcek_esitligi.py` ile doğrulandı

---

### 4. [Doğrulama] Buss-Perry Saldırganlık Ölçeği — Türkçe uyarlama anahtarı teyidi

## Ölçek Bilgisi

- **Ölçek adı:** Buss-Perry Saldırganlık Ölçeği
- **Excel sayfa adı:** `BUSS PERRY SALDIRGANLIK ÖLÇEĞİ`
- **Madde sayısı:** 29
- **Yanıt aralığı:** 1–5
- **Hesaplanan çıktılar (5):** Fiziksel saldırganlık, Sözel saldırganlık, Öfke, Düşmanlık, Toplam

## Denetim Notu (Teyit Gereken Nokta)

> Kesme aralıklarında 58 ve 111 boşta kalıyor (<58 / 59–110 / >111).

## Kontrol Listesi

- [ ] Türkçe geçerlik-güvenirlik makalesindeki özgün madde dağılımı kontrol edildi
- [ ] Ters puanlanan maddeler ve yanıt kodlama aralığı doğrulandı
- [ ] Kesme puanı / alt ölçek formülleri teyit edildi
- [ ] Kaynak künyesi (DOI / PMID / tez / makale) yorum olarak eklendi
- [ ] Gerekli güncelleme `olcek-puanlama.xlsx` ve `index.html` üzerinde yapılıp `tests/test_olcek_esitligi.py` ile doğrulandı

---

### 5. [Doğrulama] TEMPS-A — Türkçe uyarlama anahtarı teyidi

## Ölçek Bilgisi

- **Ölçek adı:** TEMPS-A
- **Excel sayfa adı:** `TEMPS-A`
- **Madde sayısı:** 99
- **Yanıt aralığı:** 0–1
- **Hesaplanan çıktılar (5):** Depresif, Siklotimik, Hipertimik, İrritabl, Anksiyöz

## Denetim Notu (Teyit Gereken Nokta)

> Alt ölçek madde blokları ve kesme puanları teyit edilemedi.

## Kontrol Listesi

- [ ] Türkçe geçerlik-güvenirlik makalesindeki özgün madde dağılımı kontrol edildi
- [ ] Ters puanlanan maddeler ve yanıt kodlama aralığı doğrulandı
- [ ] Kesme puanı / alt ölçek formülleri teyit edildi
- [ ] Kaynak künyesi (DOI / PMID / tez / makale) yorum olarak eklendi
- [ ] Gerekli güncelleme `olcek-puanlama.xlsx` ve `index.html` üzerinde yapılıp `tests/test_olcek_esitligi.py` ile doğrulandı

---

### 6. [Doğrulama] Conners Öğretmen (CTRS-28) — Türkçe uyarlama anahtarı teyidi

## Ölçek Bilgisi

- **Ölçek adı:** Conners Öğretmen (CTRS-28)
- **Excel sayfa adı:** `CONNERS ÖĞRETMEN`
- **Madde sayısı:** 28
- **Yanıt aralığı:** 0–3
- **Hesaplanan çıktılar (4):** Dikkat Eksikliği ve Edilgenlik, Hiperaktivite, Davranım sorunu, Hiperaktivite İndeksi

## Denetim Notu (Teyit Gereken Nokta)

> Satır 2–4 yeniden yazıldı (Goyette anahtarı). Dereboy ve ark. Türkçe uyarlamasının madde dağılımıyla mutlaka karşılaştırın.

## Kontrol Listesi

- [ ] Türkçe geçerlik-güvenirlik makalesindeki özgün madde dağılımı kontrol edildi
- [ ] Ters puanlanan maddeler ve yanıt kodlama aralığı doğrulandı
- [ ] Kesme puanı / alt ölçek formülleri teyit edildi
- [ ] Kaynak künyesi (DOI / PMID / tez / makale) yorum olarak eklendi
- [ ] Gerekli güncelleme `olcek-puanlama.xlsx` ve `index.html` üzerinde yapılıp `tests/test_olcek_esitligi.py` ile doğrulandı

---

### 7. [Doğrulama] Conners Ebeveyn (CPRS-48) — Türkçe uyarlama anahtarı teyidi

## Ölçek Bilgisi

- **Ölçek adı:** Conners Ebeveyn (CPRS-48)
- **Excel sayfa adı:** `CONNERS EBEVEYN`
- **Madde sayısı:** 48
- **Yanıt aralığı:** 0–3
- **Hesaplanan çıktılar (6):** DAVRANIM SORUNU, ATAKLIK/HİPERAKTİVİTE, ÖĞRENME SORUNU, KAYGI, PSİKOSOMATİK, TOPLAM

## Denetim Notu (Teyit Gereken Nokta)

> Notlarla tutarlı; ancak Goyette (1978) CPRS-48 anahtarından farklı (ör. davranım sorunu 21, 22, 33, 34, 39 yerine 17, 29, 35, 36, 38). Dereboy Türkçe anahtarıysa sorun yok; teyit edin.

## Kontrol Listesi

- [ ] Türkçe geçerlik-güvenirlik makalesindeki özgün madde dağılımı kontrol edildi
- [ ] Ters puanlanan maddeler ve yanıt kodlama aralığı doğrulandı
- [ ] Kesme puanı / alt ölçek formülleri teyit edildi
- [ ] Kaynak künyesi (DOI / PMID / tez / makale) yorum olarak eklendi
- [ ] Gerekli güncelleme `olcek-puanlama.xlsx` ve `index.html` üzerinde yapılıp `tests/test_olcek_esitligi.py` ile doğrulandı

---

### 8. [Doğrulama] Piers-Harris Öz Kavramı Ölçeği — Türkçe uyarlama anahtarı teyidi

## Ölçek Bilgisi

- **Ölçek adı:** Piers-Harris Öz Kavramı Ölçeği
- **Excel sayfa adı:** `PIERS HARRIS OZ KAVRAMI`
- **Madde sayısı:** 80
- **Yanıt aralığı:** 0–1
- **Hesaplanan çıktılar (7):** MUTLULUK-DOYUM:, KAYGI:, POPÜLARİTE, SOSYAL BEĞENİRLİK, GÖZDE OLMA :, DAVRANIŞ VE UYUM/KONFORMİTE :, FİZİKSEL GÖRÜNÜM :, ZİHİNSEL VE OKUL DURUMU :, TOPLAM PUAN

## Denetim Notu (Teyit Gereken Nokta)

> Alt ölçekler ve toplam iç tutarlı (her madde toplamda ve alt ölçeklerde aynı yönde). Türkçe anahtarla teyit edilemedi.

## Kontrol Listesi

- [ ] Türkçe geçerlik-güvenirlik makalesindeki özgün madde dağılımı kontrol edildi
- [ ] Ters puanlanan maddeler ve yanıt kodlama aralığı doğrulandı
- [ ] Kesme puanı / alt ölçek formülleri teyit edildi
- [ ] Kaynak künyesi (DOI / PMID / tez / makale) yorum olarak eklendi
- [ ] Gerekli güncelleme `olcek-puanlama.xlsx` ve `index.html` üzerinde yapılıp `tests/test_olcek_esitligi.py` ile doğrulandı

---

### 9. [Doğrulama] Liebowitz Sosyal Kaygı Ölçeği (LSAS) — Türkçe uyarlama anahtarı teyidi

## Ölçek Bilgisi

- **Ölçek adı:** Liebowitz Sosyal Kaygı Ölçeği (LSAS)
- **Excel sayfa adı:** `LİEBOWİTZ SOSYAL KAYGI`
- **Madde sayısı:** 48
- **Yanıt aralığı:** 0–3
- **Hesaplanan çıktılar (3):** KAYGI, KAÇINMA, TOPLAM

## Denetim Notu (Teyit Gereken Nokta)

> Kesme aralıklarının sınırları çakışıyor (65, 80, 95 iki aralıkta).

## Kontrol Listesi

- [ ] Türkçe geçerlik-güvenirlik makalesindeki özgün madde dağılımı kontrol edildi
- [ ] Ters puanlanan maddeler ve yanıt kodlama aralığı doğrulandı
- [ ] Kesme puanı / alt ölçek formülleri teyit edildi
- [ ] Kaynak künyesi (DOI / PMID / tez / makale) yorum olarak eklendi
- [ ] Gerekli güncelleme `olcek-puanlama.xlsx` ve `index.html` üzerinde yapılıp `tests/test_olcek_esitligi.py` ile doğrulandı

---

### 10. [Doğrulama] Aile Hayatı ve Çocuk Yetiştirme Tutum Ölçeği (PARI) — Türkçe uyarlama anahtarı teyidi

## Ölçek Bilgisi

- **Ölçek adı:** Aile Hayatı ve Çocuk Yetiştirme Tutum Ölçeği (PARI)
- **Excel sayfa adı:** `PARI`
- **Madde sayısı:** 60
- **Yanıt aralığı:** 1–4
- **Hesaplanan çıktılar (5):** Aşırı Koruyuculuk, Demokratik Tutum ve Eşitlik Tanıma, Ev Kadınlığı Rolünü Reddetme, Geçimsizlik, Sıkı Disiplin

## Denetim Notu (Teyit Gereken Nokta)

> Demokratik tutum alt ölçeğinde yalnız 2, 29, 44 ters puanlanıyor; Türkçe PARI anahtarıyla teyit edin.

## Kontrol Listesi

- [ ] Türkçe geçerlik-güvenirlik makalesindeki özgün madde dağılımı kontrol edildi
- [ ] Ters puanlanan maddeler ve yanıt kodlama aralığı doğrulandı
- [ ] Kesme puanı / alt ölçek formülleri teyit edildi
- [ ] Kaynak künyesi (DOI / PMID / tez / makale) yorum olarak eklendi
- [ ] Gerekli güncelleme `olcek-puanlama.xlsx` ve `index.html` üzerinde yapılıp `tests/test_olcek_esitligi.py` ile doğrulandı

---

### 11. [Doğrulama] BRIEF Öğretmen — Türkçe uyarlama anahtarı teyidi

## Ölçek Bilgisi

- **Ölçek adı:** BRIEF Öğretmen
- **Excel sayfa adı:** `BRIEF-Öğretmen`
- **Madde sayısı:** 86
- **Yanıt aralığı:** 1–3
- **Hesaplanan çıktılar (14):** Bastırma (Inhibit), Set Değiştirme (Shift), Duygusal Kontrol (Emotional Control), Başlatma (Initiate), Çalışma Belleği (Working Memory), Planlama/Organize Etme (Plan/Organize), Düzenli Olma (Organization of Materials), İzleme (Monitor), Davranışsal Düzenleme İndeksi, Üstbiliş İndeksi, Global Yönetici Puanı:, Toplam Puan:, Tutarsızlık Ölçeği (Inconsistency), Olumsuzluk Ölçeği (Negativity)

## Denetim Notu (Teyit Gereken Nokta)

> Tutarsızlık/olumsuzluk formülleri ebeveyn formundan kopyalanmış; öğretmen madde çiftleriyle güncellenmeli.

## Kontrol Listesi

- [ ] Türkçe geçerlik-güvenirlik makalesindeki özgün madde dağılımı kontrol edildi
- [ ] Ters puanlanan maddeler ve yanıt kodlama aralığı doğrulandı
- [ ] Kesme puanı / alt ölçek formülleri teyit edildi
- [ ] Kaynak künyesi (DOI / PMID / tez / makale) yorum olarak eklendi
- [ ] Gerekli güncelleme `olcek-puanlama.xlsx` ve `index.html` üzerinde yapılıp `tests/test_olcek_esitligi.py` ile doğrulandı

---

### 12. [Doğrulama] Çocukluk Dönemi Kronotip Anketi (17–26) — Türkçe uyarlama anahtarı teyidi

## Ölçek Bilgisi

- **Ölçek adı:** Çocukluk Dönemi Kronotip Anketi (17–26)
- **Excel sayfa adı:** `Çocukluk Dönemi Kronotipi Anket`
- **Madde sayısı:** 10
- **Yanıt aralığı:** 0–4
- **Hesaplanan çıktılar (1):** TOPLAM PUAN

## Denetim Notu (Teyit Gereken Nokta)

> a=0…e=4 kodlamayla 10 maddenin aralığı 0–40 olur; ≤23 / ≥33 kesmeleri özgün CCTQ’da 1–5 kodlamalı 10–49 aralığı içindir. Türkçe form kodlaması 1–5 ise kesmeler bu sayfada ~10 puan düşük okunur.

## Kontrol Listesi

- [ ] Türkçe geçerlik-güvenirlik makalesindeki özgün madde dağılımı kontrol edildi
- [ ] Ters puanlanan maddeler ve yanıt kodlama aralığı doğrulandı
- [ ] Kesme puanı / alt ölçek formülleri teyit edildi
- [ ] Kaynak künyesi (DOI / PMID / tez / makale) yorum olarak eklendi
- [ ] Gerekli güncelleme `olcek-puanlama.xlsx` ve `index.html` üzerinde yapılıp `tests/test_olcek_esitligi.py` ile doğrulandı

---

### 13. [Doğrulama] Açık Agresyon Ölçeği — Türkçe uyarlama anahtarı teyidi

## Ölçek Bilgisi

- **Ölçek adı:** Açık Agresyon Ölçeği
- **Excel sayfa adı:** `AÇIK AGRESYON ÖLÇEĞİ`
- **Madde sayısı:** 5
- **Yanıt aralığı:** belirtilmemiş
- **Hesaplanan çıktılar (6):** sözel agresyon, Agresyon Skoru, eşyalara karşı fiziksel agresyon, kendisine karşı fiziksel agresyon, başkalarına karşı fiziksel agresyon, müdahale

## Denetim Notu (Teyit Gereken Nokta)

> Özgün OAS ağırlıkları sözel ×1, eşya ×2, kendine ×3, başkalarına ×4’tür; sayfadaki +1/+2/+2 eklemeleri bu ağırlıklarla uyuşmuyor. Kullanılan Türkçe puanlamayı teyit edin.

## Kontrol Listesi

- [ ] Türkçe geçerlik-güvenirlik makalesindeki özgün madde dağılımı kontrol edildi
- [ ] Ters puanlanan maddeler ve yanıt kodlama aralığı doğrulandı
- [ ] Kesme puanı / alt ölçek formülleri teyit edildi
- [ ] Kaynak künyesi (DOI / PMID / tez / makale) yorum olarak eklendi
- [ ] Gerekli güncelleme `olcek-puanlama.xlsx` ve `index.html` üzerinde yapılıp `tests/test_olcek_esitligi.py` ile doğrulandı

---

### 14. [Doğrulama] BAPI-Ergen — Türkçe uyarlama anahtarı teyidi

## Ölçek Bilgisi

- **Ölçek adı:** BAPI-Ergen
- **Excel sayfa adı:** `BAPI-Ergen`
- **Madde sayısı:** 25
- **Yanıt aralığı:** belirtilmemiş
- **Hesaplanan çıktılar (6):** Madde Kullanım Özellikleri, Tanı, Yaşam Üzerine Etkisi, Şiddetli İstek, Motivasyon, TOPLAM

## Denetim Notu (Teyit Gereken Nokta)

> Ağırlıklandırma (ortalama + B12, toplamda /2, /5, /6) teyit edilemedi.

## Kontrol Listesi

- [ ] Türkçe geçerlik-güvenirlik makalesindeki özgün madde dağılımı kontrol edildi
- [ ] Ters puanlanan maddeler ve yanıt kodlama aralığı doğrulandı
- [ ] Kesme puanı / alt ölçek formülleri teyit edildi
- [ ] Kaynak künyesi (DOI / PMID / tez / makale) yorum olarak eklendi
- [ ] Gerekli güncelleme `olcek-puanlama.xlsx` ve `index.html` üzerinde yapılıp `tests/test_olcek_esitligi.py` ile doğrulandı

---

### 15. [Doğrulama] Çocuklarda Yeme Davranışı Anketi (ÇYDA) — Türkçe uyarlama anahtarı teyidi

## Ölçek Bilgisi

- **Ölçek adı:** Çocuklarda Yeme Davranışı Anketi (ÇYDA)
- **Excel sayfa adı:** `Çocuklarda Yeme Davr. Anketi`
- **Madde sayısı:** 35
- **Yanıt aralığı:** 1–5
- **Hesaplanan çıktılar (8):** Gıda heveslisi, Duyusal aşırı yeme, Gıdadan keyif alma, İçme tutkusu, Tokluk heveslisi, Yavaş yeme, Duyusal az yeme, Yemek seçiciliği

## Denetim Notu (Teyit Gereken Nokta)

> Özgün CEBQ dağılımından farklı (ör. keyif alma 1,5,20,22; tokluk 3,17,21,26,30; seçicilik 7,10,16,24,32,33) ve özgünde 3, 4, 10, 16, 32 ters puanlanır. Türkçe uyarlamanın (Yılmaz ve ark. 2011) anahtarıyla teyit edin.

## Kontrol Listesi

- [ ] Türkçe geçerlik-güvenirlik makalesindeki özgün madde dağılımı kontrol edildi
- [ ] Ters puanlanan maddeler ve yanıt kodlama aralığı doğrulandı
- [ ] Kesme puanı / alt ölçek formülleri teyit edildi
- [ ] Kaynak künyesi (DOI / PMID / tez / makale) yorum olarak eklendi
- [ ] Gerekli güncelleme `olcek-puanlama.xlsx` ve `index.html` üzerinde yapılıp `tests/test_olcek_esitligi.py` ile doğrulandı

---

### 16. [Doğrulama] Ebeveyn Stres Ölçeği — Türkçe uyarlama anahtarı teyidi

## Ölçek Bilgisi

- **Ölçek adı:** Ebeveyn Stres Ölçeği
- **Excel sayfa adı:** `Ebeveyn Stres Ölçeği`
- **Madde sayısı:** 101
- **Yanıt aralığı:** 1–5
- **Hesaplanan çıktılar (16):** Dikkat Eksikliği/Hiperaktivite (DEH), Desteklenen Ebeveyn (DE), Duygu Durum (DU), Kabul Edilebilirlik (KE), Uyumluluk (UY), Talepkarlık (TA), Yeterlik (YE), Bağlanma (BA), Rolün Kısıtlanması (RO), Depresyon (DEP), Eş İlişkisi (EŞ), İzolasyon (İZ), Sağlık (SA), Çocuk Alanı Toplam, Ebeveyn Alanı Toplam, TOPLAM STRES

## Denetim Notu (Teyit Gereken Nokta)

> Uyumluluk/Talepkârlık/Yeterlik madde numaraları özgün PSI sırasından farklı (özgünde 28–38, 39–47, 48–60). Türkçe form sırası buysa sorun yok.

## Kontrol Listesi

- [ ] Türkçe geçerlik-güvenirlik makalesindeki özgün madde dağılımı kontrol edildi
- [ ] Ters puanlanan maddeler ve yanıt kodlama aralığı doğrulandı
- [ ] Kesme puanı / alt ölçek formülleri teyit edildi
- [ ] Kaynak künyesi (DOI / PMID / tez / makale) yorum olarak eklendi
- [ ] Gerekli güncelleme `olcek-puanlama.xlsx` ve `index.html` üzerinde yapılıp `tests/test_olcek_esitligi.py` ile doğrulandı

---

### 17. [Doğrulama] Ergenler İçin Sosyal Kaygı Ölçeği (ESKÖ) — Türkçe uyarlama anahtarı teyidi

## Ölçek Bilgisi

- **Ölçek adı:** Ergenler İçin Sosyal Kaygı Ölçeği (ESKÖ)
- **Excel sayfa adı:** `Ergenler İçin Sosyal Kaygı Ölçe`
- **Madde sayısı:** 22
- **Yanıt aralığı:** 1–5
- **Hesaplanan çıktılar (4):** Olumsuz Değerlendirilme Korkusu, Genel Durumlarda Sosyal Kaçınma ve Huzursuzluk, Yeni Durumlarda Sosyal Kaçınma ve Huzursuzluk, TOPLAM

## Denetim Notu (Teyit Gereken Nokta)

> 15. madde hem Genel hem Yeni Durumlar alt ölçeğinde; 2, 7, 11, 13, 16, 18. maddeler hiç kullanılmıyor (22 maddenin 4’ü dolgu olsa bile 18 puanlanan madde olmalı). Aydın ve Sütçü (2007) anahtarıyla teyit edin.

## Kontrol Listesi

- [ ] Türkçe geçerlik-güvenirlik makalesindeki özgün madde dağılımı kontrol edildi
- [ ] Ters puanlanan maddeler ve yanıt kodlama aralığı doğrulandı
- [ ] Kesme puanı / alt ölçek formülleri teyit edildi
- [ ] Kaynak künyesi (DOI / PMID / tez / makale) yorum olarak eklendi
- [ ] Gerekli güncelleme `olcek-puanlama.xlsx` ve `index.html` üzerinde yapılıp `tests/test_olcek_esitligi.py` ile doğrulandı

---

### 18. [Doğrulama] PSYRATS — Türkçe uyarlama anahtarı teyidi

## Ölçek Bilgisi

- **Ölçek adı:** PSYRATS
- **Excel sayfa adı:** `PSYRATS`
- **Madde sayısı:** 17
- **Yanıt aralığı:** 0–4
- **Hesaplanan çıktılar (3):** İŞİTSEL VARSANILAR, SANRILAR, TOPLAM

## Denetim Notu (Teyit Gereken Nokta)

> Özgün PSYRATS’ta ters puanlanan madde yok; 11. madde ters alınıyor — Türkçe yönergeyle teyit edin.

## Kontrol Listesi

- [ ] Türkçe geçerlik-güvenirlik makalesindeki özgün madde dağılımı kontrol edildi
- [ ] Ters puanlanan maddeler ve yanıt kodlama aralığı doğrulandı
- [ ] Kesme puanı / alt ölçek formülleri teyit edildi
- [ ] Kaynak künyesi (DOI / PMID / tez / makale) yorum olarak eklendi
- [ ] Gerekli güncelleme `olcek-puanlama.xlsx` ve `index.html` üzerinde yapılıp `tests/test_olcek_esitligi.py` ile doğrulandı

---

### 19. [Doğrulama] PARQ (Ebeveyn-Ergen İlişki) — Türkçe uyarlama anahtarı teyidi

## Ölçek Bilgisi

- **Ölçek adı:** PARQ (Ebeveyn-Ergen İlişki)
- **Excel sayfa adı:** `PARQ`
- **Madde sayısı:** 70
- **Yanıt aralığı:** 0–1
- **Hesaplanan çıktılar (9):** ÜÇGENLEŞME, ERGEN-BABA KOALİSYONU, ERGEN-ANNE KOALİSYONU, ANNE-BABA KOALİSYONU, BÜTÜNLEŞME, BÜTÜNLEŞME TERS  KOD, ONAYLANMA İHTİYACI, HAKSIZLIK, TOPLAM

## Denetim Notu (Teyit Gereken Nokta)

> 41 ve 45. maddeler iki alt ölçekte (notta haksızlık 45, formülde 41); 26. madde puanlanmıyor. Kaynakla teyit edin.

## Kontrol Listesi

- [ ] Türkçe geçerlik-güvenirlik makalesindeki özgün madde dağılımı kontrol edildi
- [ ] Ters puanlanan maddeler ve yanıt kodlama aralığı doğrulandı
- [ ] Kesme puanı / alt ölçek formülleri teyit edildi
- [ ] Kaynak künyesi (DOI / PMID / tez / makale) yorum olarak eklendi
- [ ] Gerekli güncelleme `olcek-puanlama.xlsx` ve `index.html` üzerinde yapılıp `tests/test_olcek_esitligi.py` ile doğrulandı

---

### 20. [Doğrulama] Akran İlişkileri Ölçeği — Türkçe uyarlama anahtarı teyidi

## Ölçek Bilgisi

- **Ölçek adı:** Akran İlişkileri Ölçeği
- **Excel sayfa adı:** `Akran İlişkileri Ölçeği`
- **Madde sayısı:** 18
- **Yanıt aralığı:** belirtilmemiş
- **Hesaplanan çıktılar (4):** Bağlılık, Güven ve Özdeşim, Kendini Açma, Sadakat

## Denetim Notu (Teyit Gereken Nokta)

> 4. madde hem Bağlılık hem Sadakat’te; 5. madde hiçbir alt ölçekte yok. Muhtemelen birindeki 4 aslında 5 — kaynakla teyit edip düzeltin.

## Kontrol Listesi

- [ ] Türkçe geçerlik-güvenirlik makalesindeki özgün madde dağılımı kontrol edildi
- [ ] Ters puanlanan maddeler ve yanıt kodlama aralığı doğrulandı
- [ ] Kesme puanı / alt ölçek formülleri teyit edildi
- [ ] Kaynak künyesi (DOI / PMID / tez / makale) yorum olarak eklendi
- [ ] Gerekli güncelleme `olcek-puanlama.xlsx` ve `index.html` üzerinde yapılıp `tests/test_olcek_esitligi.py` ile doğrulandı

---

### 21. [Doğrulama] Anne Baba Tutum Ölçeği (ABTÖ) — Türkçe uyarlama anahtarı teyidi

## Ölçek Bilgisi

- **Ölçek adı:** Anne Baba Tutum Ölçeği (ABTÖ)
- **Excel sayfa adı:** `Anne Baba Tutum Ölç (ABTÖ)`
- **Madde sayısı:** 26
- **Yanıt aralığı:** belirtilmemiş
- **Hesaplanan çıktılar (3):** Kabul İlgi, Kontrol Denetleme, Psikolojik Özerklik

## Denetim Notu (Teyit Gereken Nokta)

> Ters puanlama (4−x) ile yapılıyor; 1–4 Likert ise 5−x olmalı. 12. madde ters puanlanmıyor; teyit edin.

## Kontrol Listesi

- [ ] Türkçe geçerlik-güvenirlik makalesindeki özgün madde dağılımı kontrol edildi
- [ ] Ters puanlanan maddeler ve yanıt kodlama aralığı doğrulandı
- [ ] Kesme puanı / alt ölçek formülleri teyit edildi
- [ ] Kaynak künyesi (DOI / PMID / tez / makale) yorum olarak eklendi
- [ ] Gerekli güncelleme `olcek-puanlama.xlsx` ve `index.html` üzerinde yapılıp `tests/test_olcek_esitligi.py` ile doğrulandı

---

### 22. [Doğrulama] Çocuklar İçin Depresyon Ölçeği (ÇDÖ / CDI) — Türkçe uyarlama anahtarı teyidi

## Ölçek Bilgisi

- **Ölçek adı:** Çocuklar İçin Depresyon Ölçeği (ÇDÖ / CDI)
- **Excel sayfa adı:** `ÇDÖ (CDI)`
- **Madde sayısı:** 27
- **Yanıt aralığı:** 1–3
- **Hesaplanan çıktılar (2):** TOPLAM PUAN, Kesme (≥19)

## Denetim Notu (Teyit Gereken Nokta)

> Ters madde listesi Kovacs’ın özgün seçenek sırasına göredir; kullandığınız Türkçe formda a/b/c sırasının aynı olduğunu kontrol edin.

## Kontrol Listesi

- [ ] Türkçe geçerlik-güvenirlik makalesindeki özgün madde dağılımı kontrol edildi
- [ ] Ters puanlanan maddeler ve yanıt kodlama aralığı doğrulandı
- [ ] Kesme puanı / alt ölçek formülleri teyit edildi
- [ ] Kaynak künyesi (DOI / PMID / tez / makale) yorum olarak eklendi
- [ ] Gerekli güncelleme `olcek-puanlama.xlsx` ve `index.html` üzerinde yapılıp `tests/test_olcek_esitligi.py` ile doğrulandı

---
