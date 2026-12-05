# Doğrulama Durumu — Türkçe Uyarlama Denetim Günlüğü

Bu dosya, `olcek-puanlama.xlsx` ve `index.html` içindeki **51 ölçekten** önce "Kontrol edin" olarak işaretlenmiş **22 ölçeğin** Türkçe geçerlik-güvenirlik literatürüyle yapılan sistematik denetim sonuçlarını özetler.

- **12 ölçek doğrulandı ve kapatıldı** (4 ölçekte gerçek formül hatası + OAS sıfır koruması düzeltildi; 8 ölçeğin formülleri/kesme notları birincil Türkçe kaynaklarla birebir teyit edildi).
- **10 ölçek açık teyit/kullanım notuyla korundu** (telifli alt ölçek anahtarları, baskı/form varyasyonları veya ham puan yerine norm/T-puanı gerektiren araçlar — klinik güvenlik gereği tahmine dayalı değişiklik yapılmadı).

---

## 1. Düzeltilen ve Doğrulanan Ölçekler (12 Kapatılan + 1 Kısmi Düzeltme)

| # | Ölçek | Excel Sayfası | Yapılan İşlem ve Birincil Kaynak |
| --- | --- | --- | --- |
| 1 | **Maudsley OKB (MOKSL)** | `MAUDSLEY OKB` | **Formül düzeltildi:** `Ruminasyon (D6)` yalnızca `2, 8, 31, 37` alıyordu; **Erol & Savaşır (1988)** Türkçe 37 maddelik anahtarına göre `2, 8, 31–37` (9 madde) eksiksiz eklendi. *(Anahtar yönde 1/0 girişi hatırlatması korundu.)* |
| 2 | **Çocukluk Dönemi Kronotip Anketi (ÇDKA / CCTQ)** | `Çocukluk Dönemi Kronotipi Anket` | **Formül + aralık düzeltildi:** `0–4` (`4−x`) yerine **Werner ve ark. (2009)** ve **Dursun ve ark. (2015)** Türkçe anahtarına uygun `1–5` (`6−x`, ters maddeler `17, 18, 24, 25`) yapıldı; kesmeler (`≤23 Sabahçıl`, `24–32 Ara`, `≥33 Akşamcıl`) artık ~10 puan kayma olmadan çalışır. |
| 3 | **Ergenler İçin Sosyal Kaygı Ölçeği (ESKÖ / SAS-A)** | `Ergenler İçin Sosyal Kaygı Ölçe` | **Formül düzeltildi:** 15. maddenin çift sayımı ve 13/18. maddelerin düşmesi giderildi; **La Greca & Lopez (1998)** ve **Aydın & Tekinsav Sütçü (2007)** anahtarına göre 4 dolgu maddesi (`2, 7, 11, 16`) hariç 18 madde (`ODK: 3,6,8,9,12,14,17,18`; `G-SKHD: 15,19,21,22`; `Y-SKHD: 1,4,5,10,13,20`) eşitlendi. |
| 4 | **Anne Baba Tutum Ölçeği (ABTÖ)** | `Anne Baba Tutum Ölç (ABTÖ)` | **Formül düzeltildi:** **Lamborn (1991)** & **Yılmaz (2000)** 1–4 Likert yapısına göre Psikolojik Özerklik ters kodlaması `(4−x)` yerine `(5−x)` yapıldı (8 puanlık sistematik kayma giderildi); 12. maddenin düz puanlandığı teyit edildi. |
| 5 | **Açık Agresyon Ölçeği (OAS)** | `AÇIK AGRESYON ÖLÇEĞİ` | **Doğrulandı + sıfır koruması:** **Silver & Yudofsky (1991)** özgün OAS ağırlıkları (`Sözel 1–4`, `Eşya 2–5`, `Kendine 3–6`, `Başkalarına 3–6`) teyit edildi; davranış yokken (`0`) yanlış `+1/+2` eklenmesini önleyen `IF(A=0,0,...)` koruması eklendi. |
| 6 | **Buss-Perry Saldırganlık Ölçeği** | `BUSS PERRY SALDIRGANLIK ÖLÇEĞİ` | **Doğrulandı:** **Demirtaş Madran (2013, Türk Psikiyatri Dergisi)** 29 maddelik yapı ve ters maddeler (`9, 16`) teyit edildi; kesme puanı olmadığı belirtilerek boşluklu eski aralık notu (`58 / 111`) kaldırıldı. |
| 7 | **TEMPS-A (99 madde)** | `TEMPS-A` | **Doğrulandı:** **Vahip ve ark. (2005, J Affect Disord 85:113–118)** 5 mizaç bloğu (`1–18`, `19–37`, `38–57`, `58–75`, `76–99`) ve baskın mizaç kesmeleri (`≥13 / ≥18 / ≥20 / ≥13 / ≥18`) doğrulandı. |
| 8 | **Piers-Harris Öz Kavramı (80 madde)** | `PIERS HARRIS OZ KAVRAMI` | **Doğrulandı:** **Öner (1996, TPD)** 6 alt ölçek madde dağılımları ve iç kutup tutarlılığı birebir teyit edildi. |
| 9 | **Liebowitz Sosyal Kaygı Ölçeği (LSAS)** | `LİEBOWİTZ SOSYAL KAYGI` | **Doğrulandı:** **Soykan, Özgüven & Gençöz (2003)** Türkçe kesmeleri (`Toplam ≥50`, alt ölçekler `≥25`) eklendi ve çakışan uluslararası bant notları (`55–64 / 65–79 / 80–94 / ≥95`) düzeltildi. |
| 10 | **PARI (60 madde)** | `PARI` | **Doğrulandı:** **Le Compte, Le Compte & Özer (1978)** Demokratik Tutum alt ölçeğinde yalnızca `2, 29, 44` ters puanlaması (`5−x`) teyit edildi. |
| 11 | **BAPİ-Ergen (25 madde)** | `BAPI-Ergen` | **Doğrulandı:** **Ögel ve ark. (2012, bapi.info.tr Uygulama Rehberi)** alt ölçek ve toplam ağırlıklandırma formülü (`(D1/2)+(D2/5)+(D3/6)+D4+D5`) birebir doğrulandı. |
| 12 | **Çocuklarda Yeme Davranışı Anketi (ÇYDA)** | `Çocuklarda Yeme Davr. Anketi` | **Doğrulandı:** **Yılmaz ve ark. (2011)** Türkçe 35 maddelik 8 alt ölçek dağılımı ve ters madde bulunmadığı birebir teyit edildi. |
| 13 | **PSYRATS (17 madde)** | `PSYRATS` | **Doğrulandı:** **Haddock ve ark. (1999)** & **Mortan Sevi, Tekinsav Sütcü & Güneş (2016, Türk Psikiyatri Dergisi)** 11. madde (`4−x`) ters puanlama yönü teyit edildi. |

---

## 2. Açık Teyit / Form Varyasyonu Uyarısı Taşıyan Ölçekler (10)

Bu 10 ölçekte telifli alt ölçek/geçerlik anahtarları kamuya açık olmadığından veya farklı Türkçe baskılarda seçenek sırası değişebildiğinden, klinik güvenlik amacıyla arayüzdeki uyarı notu korunmuştur:

| # | Ölçek | Excel Sayfası | Açık Not / Teyit Gereken Nokta |
| --- | --- | --- | --- |
| 1 | **SRS-2** | `SRS` | Ters maddeler doğru; ancak ham puan için sabit kesme yoktur (T-puanı norm tabloları gerekir) ve telifli SCI/RRB alt ölçekleri hesaplanmaz. |
| 2 | **Rosenberg Benlik Saygısı** | `ROSENBERG BENLİK SAYGISI` | Yalnızca 1. alt ölçek (10 madde, 1–4 Likert) hesaplanır; Çuhadaroğlu (1986) özgün Guttman (0–6) ve 2–12. alt ölçek anahtarları teyit bekler. |
| 3 | **Maudsley OKB (MOKSL)** | `MAUDSLEY OKB` | Ruminasyon (`2, 8, 31–37`) düzeltildi; ancak hücrelere "anahtar yönde" 1/0 girilmesi gerektiği (bazı maddeler "Yanlış" yanıtıyla 1 puan alır) hatırlatması korunur. |
| 4 | **Conners Öğretmen (CTRS-28)** | `CONNERS ÖĞRETMEN` | Goyette (1978) anahtarı kullanılıyor; Dereboy ve ark. (2007) Türkçe klinik uyarlamasıyla karşılaştırın. |
| 5 | **Conners Ebeveyn (CPRS-48)** | `CONNERS EBEVEYN` | Notlarla tutarlı; Goyette (1978) anahtarından farklı maddeler için Dereboy ve ark. (2007) formunu teyit edin. |
| 6 | **BRIEF Öğretmen** | `BRIEF-Öğretmen` | Klinik alt ölçekler (`1–73`, BRI/MI/GEC) doğru; telifli PAR Inc. öğretmen `Tutarsızlık / Olumsuzluk` geçerlik çiftleri teyit bekler. |
| 7 | **Ebeveyn Stres Ölçeği (PSI-101)** | `Ebeveyn Stres Ölçeği` | Uyumluluk/Talepkârlık/Yeterlik madde sırası özgün Abidin sırasından farklıdır (`28–30` Yeterlik içinde); elinizdeki Türkçe uzun form sırasını kontrol edin. |
| 8 | **PARQ (70 madde)** | `PARQ` | `41` ve `45.` maddelerin iki alt ölçekte yer alması ve `26.` maddenin durumu basılı Türkçe kitapçıkla teyit edilmelidir. |
| 9 | **Akran İlişkileri Ölçeği (Kaner, 2000)** | `Akran İlişkileri Ölçeği` | `4.` madde hem Bağlılık hem Sadakat'te, `5.` madde boşta görünüyor; Kaner (2000) özgün test anahtarıyla teyit edilmelidir. |
| 10 | **Çocuklar İçin Depresyon Ölçeği (ÇDÖ / CDI)** | `ÇDÖ (CDI)` | Öy (1991) kesme puanı (`≥19`) doğrulandı; elinizdeki Türkçe baskıda `a/b/c` seçenek sırasının Kovacs özgün sırasıyla aynı olduğunu kontrol edin. |
