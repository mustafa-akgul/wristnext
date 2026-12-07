# build.sh'nin Windows karşılığı: javac -> d8 -> aapt2 -> zipalign -> apksigner (Gradle yok).
# Gerekenler: JDK 17+ ve Android SDK (build-tools 36.0.0 + platforms/android-34).
# Çalıştırma (punho klasöründen):  powershell -ExecutionPolicy Bypass -File windows\build_apk.ps1
# İsteğe bağlı: -Url http://192.168.1.20:8787  (yoksa bu PC'nin yerel ağ IP'si kullanılır)
param([string]$Url)
# 'Continue': PowerShell 5.1 araçların stderr'ini hata sanmasın; her adım $LASTEXITCODE ile kontrol ediliyor
$ErrorActionPreference = 'Continue'
$Kok = Split-Path -Parent $PSScriptRoot
Set-Location $Kok

$SDK = if ($env:ANDROID_HOME) { $env:ANDROID_HOME } else { Join-Path $env:LOCALAPPDATA 'Android\Sdk' }
$BT  = Join-Path $SDK 'build-tools\36.0.0'
$JAR = Join-Path $SDK 'platforms\android-34\android.jar'
if (-not (Test-Path "$BT\d8.bat") -or -not (Test-Path $JAR)) {
    throw "Android SDK eksik: $BT ve $JAR gerekli. Android Studio > SDK Manager'dan 'Android 14 (API 34)' ve 'Build-Tools 36.0.0' kur."
}

# JDK 17+ bul (JAVA_HOME eski bir JDK'yı gösteriyor olabilir; d8/apksigner 17+ ister)
$javac = (Get-Command javac -ErrorAction Stop).Source
$JDK = Split-Path -Parent (Split-Path -Parent $javac)
$ozellikler = & "$JDK\bin\java.exe" -XshowSettings:properties -version 2>&1 | ForEach-Object { "$_" }
$surum = [int](($ozellikler -match 'java.specification.version' | Select-Object -First 1) -replace '.*=\s*','')
if ($surum -lt 17) { throw "JDK 17+ gerekli, bulunan: $surum ($JDK)" }
$env:JAVA_HOME = $JDK
$env:Path = "$JDK\bin;$env:Path"

if (Test-Path build) { Remove-Item -Recurse -Force build }
New-Item -ItemType Directory -Force build\classes, build\dex | Out-Null

# Uygulama central'ın adresini ve token'ı içinde taşır (uygulamada sonradan değiştirilebilir)
$TOKEN = (python -X utf8 config.py token).Trim()
if (-not $Url) { $Url = (python -X utf8 windows\central_windows.py --url).Trim() }
$kaynak = @"
package com.canpse.punho;
final class BuildToken {
    static final String TOKEN = "$TOKEN";
    static final String URL = "$Url";
}
"@
[IO.File]::WriteAllText("$Kok\build\BuildToken.java", $kaynak, (New-Object Text.UTF8Encoding $false))

$javalar = @(Get-ChildItem app\src\com\canpse\punho\*.java | ForEach-Object FullName) + "$Kok\build\BuildToken.java"
& javac -nowarn -source 11 -target 11 -encoding UTF-8 -cp $JAR -d build\classes @javalar 2>&1 |
    Where-Object { "$_" -notmatch 'warning|^Note' }
if ($LASTEXITCODE) { throw "javac başarısız" }

$siniflar = Get-ChildItem -Recurse build\classes -Filter *.class | ForEach-Object FullName
& "$BT\d8.bat" --release --min-api 26 --lib $JAR --output build\dex @siniflar
if ($LASTEXITCODE) { throw "d8 başarısız" }

# Kendi uygulama kimliği: punho ile yan yana kurulabilir. Java paketi (com.canpse.punho) aynı kalır.
& "$BT\aapt2.exe" link --manifest app\AndroidManifest.xml -I $JAR -o build\base.apk `
    --rename-manifest-package io.github.mustafaakgul.wristnext
if ($LASTEXITCODE) { throw "aapt2 başarısız" }

# Linux'taki 'zip' yerine Python'un zipfile'ı
python -X utf8 -c "import zipfile,sys; zipfile.ZipFile(sys.argv[1],'a',zipfile.ZIP_DEFLATED).write(sys.argv[2],'classes.dex')" build\base.apk build\dex\classes.dex
if ($LASTEXITCODE) { throw "classes.dex eklenemedi" }

& "$BT\zipalign.exe" -f 4 build\base.apk build\alinhado.apk
if ($LASTEXITCODE) { throw "zipalign başarısız" }

# Orijinal build.sh ile aynı anahtar deposu ve parola (aynı makinede sonraki sürümler güncelleme olarak kurulsun)
if (-not (Test-Path chave.jks)) {
    & keytool -genkeypair -keystore chave.jks -storepass punho123 -keypass punho123 `
        -alias punho -keyalg RSA -keysize 2048 -validity 10000 -dname "CN=Punho" 2>&1 | Out-Null
    if ($LASTEXITCODE) { throw "keytool başarısız" }
}
& "$BT\apksigner.bat" sign --ks chave.jks --ks-pass pass:punho123 --out wristnext.apk build\alinhado.apk
if ($LASTEXITCODE) { throw "apksigner başarısız" }
& "$BT\apksigner.bat" verify wristnext.apk
if ($LASTEXITCODE) { throw "imza doğrulanamadı" }
Remove-Item -ErrorAction SilentlyContinue wristnext.apk.idsig

Write-Host "Built: $Kok\wristnext.apk  (server: $Url)"
