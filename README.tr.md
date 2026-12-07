<p align="center">
  <img src="docs/cover.png" alt="WristNext" width="100%">
</p>

<h1 align="center">WristNext</h1>

<p align="center">
  <b>Sonraki slayt. Bileğinden.</b><br>
  Xiaomi veya Redmi saatini PowerPoint kumandasına çevir.
</p>

<p align="center">
  <a href="https://github.com/mustafa-akgul/wristnext/releases/latest"><img src="https://img.shields.io/github/v/release/mustafa-akgul/wristnext?style=flat-square&label=indir&color=2f6fed" alt="İndir"></a>
  <img src="https://img.shields.io/badge/Windows-10%20%7C%2011-2f6fed?style=flat-square" alt="Windows 10 | 11">
  <img src="https://img.shields.io/badge/Android-8%2B-2f6fed?style=flat-square" alt="Android 8+">
  <img src="https://img.shields.io/badge/fiyat-ücretsiz-22c55e?style=flat-square" alt="Ücretsiz">
  <img src="https://img.shields.io/badge/lisans-MIT-8a919c?style=flat-square" alt="MIT">
</p>

<p align="center">
  <a href="#başla">Başla</a> · <a href="#sık-sorulanlar">Sık sorulanlar</a> · <a href="TECH_STACK.md">Nasıl çalışır</a> · <a href="README.md">English</a>
</p>

---

<table>
  <tr>
    <td width="33%" valign="top">
      <h3>Bas, geçsin</h3>
      Saatte ⏭'e bas, sonraki slayt gelsin. ⏮ geri alır, ⏯ ekranı karartır.
    </td>
    <td width="33%" valign="top">
      <h3>Saate uygulama yok</h3>
      Saatin kendi Müzik kontrolleriyle çalışır. Saate hiçbir şey kurulmaz.
    </td>
    <td width="33%" valign="top">
      <h3>Wi-Fi'ında kalır</h3>
      Hesap yok, bulut yok. Telefon bilgisayarla yalnızca yerel ağ üzerinden konuşur.
    </td>
  </tr>
</table>

## Başla

**1. Bilgisayarda başlat**
Bu repoyu indir, `WristNext.bat` dosyasına çift tıkla. Küçük bir kontrol paneli açılır.

**2. Telefonu eşle**
Panelde **Pair phone** bölümünü aç, QR kodu telefon kamerasıyla okut. **Install the app**'e, ardından **Connect**'e dokun.

**3. Sun**
Saatte **Müzik**'i aç. PowerPoint'te sunumu başlat ve slayta bir kez tıkla.

Bu kadar. Sonraki sunumlarda 1. ve 3. adım yeterli.

## Tuşlar

| Saatte | PowerPoint'te |
|:---:|:---|
| ⏭ | Sonraki slayt |
| ⏮ | Önceki slayt |
| ⏯ | Siyah ekran aç / kapat |

## Kontrol paneli

<img src="docs/panel.png" alt="WristNext kontrol paneli" width="280" align="right">

Hazır olup olmadığını tek bakışta görürsün:

- **Phone** telefon bağlanınca yeşil olur.
- **PowerPoint** slaytlar öndeyken yeşil olur.
- Saat önizlemesi, saatinde ne yazıyorsa onu gösterir.
- Son basışlar, sayaç sıfırlama ve kapatma düğmesi.

Slaytlar yalnızca PowerPoint öndeyken ilerler; yanlışlıkla basılan bir tuş başka uygulamaya yazılmaz.

<br clear="right">

## Neden WristNext

| | WristNext | Yaygın sunum uygulamaları |
|---|:---:|:---:|
| Xiaomi / Redmi saatler | ✓ | Çoğu Apple Watch veya Wear OS |
| Saate uygulama | Gerekmez | Gerekir |
| Hesap veya abonelik | Yok | Çoğunlukla var |
| İnternetsiz (yerel Wi-Fi) | ✓ | Değişir |
| Açık kaynak | ✓ | Nadiren |

## Gerekenler

- [Python](https://www.python.org/downloads/) kurulu Windows 10 veya 11 bilgisayar
- **Mi Fitness** kurulu ve saatle eşli Android telefon
- Telefon ve bilgisayar aynı Wi-Fi'da

**Redmi Watch 5 Active** ile denendi. Müzik kontrolü olan diğer Xiaomi ve Redmi saatlerin de aynı şekilde çalışması beklenir.

## Sık sorulanlar

**Google Slides veya Keynote ile çalışır mı?**
Şu an Windows'ta PowerPoint için.

**Saatte `PC offline` yazıyor.**
Telefon ve bilgisayar aynı Wi-Fi'da mı, `WristNext.bat` açık mı bak. Windows güvenlik duvarı sorarsa özel ağlarda izin ver.

**Saatte başka uygulamanın şarkısı görünüyor.**
Diğer müzik uygulamalarını durdur, WristNext'te Disconnect ve Connect'e dokun.

**Saatte `No PowerPoint` yazıyor.**
PowerPoint öne gelsin diye slayt gösterisine bir kez tıkla.

**Salonun Wi-Fi'ı cihazları birbirine göstermiyor.**
Bilgisayarı telefonun hotspot'una bağla, telefondaki adresi güncelle.

**Bilgisayarım ağa açık mı oluyor?**
Hayır. WristNext yalnızca yerel ağda dinler, her istek özel bir anahtar ister ve kontrol paneli yalnızca senin bilgisayarında açılır. Ayrıntılar [TECH_STACK.md](TECH_STACK.md)'de.

---

<sub>Lucas Campestrini'nin <a href="https://github.com/canpse/punho">punho</a> projesi üzerine kurulu. <a href="LICENSE">MIT Lisansı</a> ile yayınlanır.</sub>
