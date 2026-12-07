<p align="center">
  <img src="docs/cover.png" alt="WristNext" width="100%">
</p>

# WristNext

Xiaomi veya Redmi saatini Windows'ta PowerPoint kumandası olarak kullanın.

Saatin zaten müzik kontrolü var. Telefondaki küçük bir Android uygulaması kendini müzik çalar olarak tanıtır;
saatin ⏮ ⏯ ⏭ tuşları ona gelir. Uygulama her basışı Wi-Fi üzerinden bilgisayara iletir, bilgisayar da bunu
PowerPoint için ok tuşuna çevirir. Ek donanım yok, saate bir şey kurulmuyor.

[English](README.md)

| Saat | PowerPoint |
|:---:|---|
| ⏭ | Sonraki slayt (Sağ ok) |
| ⏮ | Önceki slayt (Sol ok) |
| ⏯ | Siyah ekran aç / kapat (B) |

## Gerekenler

- Windows 10 veya 11, Python 3.10+
- Mi Fitness kurulu, saatle eşli Android 8+ telefon. **Redmi Watch 5 Active** ile denendi.
- Telefon ve bilgisayar aynı Wi-Fi'da
- Telefon uygulamasını derlemek için JDK 17+ ve Android SDK (platform 34, build-tools 36.0.0).
  Android Studio ikisini de kurar.

## Kurulum

1. Repoyu klonlayın, **`WristNext.bat`** dosyasına çift tıklayın.
   İlk açılışta iki Python paketi (`pynput`, `qrcode`) kurulur ve `wristnext.apk` derlenir.
2. Açılan panelde **Install on phone** bölümünü açın, QR kodu telefonla okutun ve uygulamayı kurun.
3. Telefonda WristNext'i açın, bildirim iznini verin, **Connect**'e dokunun.
4. Saatte **Müzik** uygulamasını açın. Ekranda `Ready →` yazmalı.
5. PowerPoint'te sunumu başlatın (F5) ve slayta bir kez tıklayın.

Sonraki sunumlarda yalnızca 1. ve 5. adım yeterli.

## Panel

<img src="docs/panel.png" alt="WristNext paneli" width="300" align="right">

- **Phone**: telefon bağlıyken yeşil.
- **PowerPoint**: PowerPoint öndeki pencereyse yeşil. Tuşlar yalnızca o zaman gönderilir; yanlışlıkla
  basılan bir tuş başka bir uygulamaya yazılmaz. Saat bunun yerine `No PowerPoint` gösterir.
- Çipler son basılan tuşları gösterir.
- **Reset** slayt sayacını sıfırlar, **Stop** sunucuyu kapatır.

Panel yalnızca bu bilgisayardan açılır.

<br clear="right">

## Ağ ve güvenlik

- Sunucu yalnızca Wi-Fi adresinizde ve `127.0.0.1`'de dinler. Özel ağ dışından gelen istekler reddedilir.
- Telefondan gelen her istek bir anahtar taşır. Anahtar ilk açılışta `token.txt`'ye üretilir, sizin
  uygulamanıza gömülür ve git'e girmez.
- Ağınızın dışına hiçbir şey gönderilmez.
- Windows Güvenlik Duvarı sorarsa Python'a **Özel** ağlarda izin verin.

## Sorun giderme

| Belirti | Çözüm |
|---|---|
| Saatte başka uygulamanın şarkısı var | Diğer çalarları durdurun, uygulamada Disconnect / Connect |
| Saatte `PC offline` | Aynı Wi-Fi mı? `WristNext.bat` açık mı? Güvenlik duvarı |
| Ağ değişti, IP değişti | Telefondaki adresi düzeltin ya da `wristnext.apk`'yı silip `WristNext.bat`'ı yeniden açın |
| Saatte `No PowerPoint` | Slayt gösterisine bir kez tıklayın |
| Salonun Wi-Fi'ı cihazları birbirinden ayırıyor | Bilgisayarı telefonun hotspot'una bağlayın, uygulamadaki adresi güncelleyin |

## Teşekkür

Lucas Campestrini'nin [punho](https://github.com/canpse/punho) projesi (MIT) üzerine kurulu. punho Linux'ta
çalışır ve daha fazla modu vardır. Bu repo onun telefon uygulamasını ve sunucu çekirdeğini kullanır; Windows tuş
gönderimi, yalnızca yerel ağda dinleme, kontrol paneli ve Windows derleme betiği ekler.

## Lisans

[MIT](LICENSE)
