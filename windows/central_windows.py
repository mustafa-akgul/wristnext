"""central.py'nin Windows'ta, yalnızca slayt kumandasıyla ve yalnızca yerel ağda çalışan hali.

Orijinal central.py'ye dokunmaz; onun HTTP işleyicisini ve Central sınıfını yeniden kullanır:
  * modlar: yalnızca PowerPoint slayt kumandası (windows/slayt_windows.py);
    onay hook'u, sunucu yönetimi, metronom, Claude macerası vb. menüde yok ve
    hiçbir uç noktadan erişilemez
  * dinleme: 0.0.0.0 yerine yalnızca bu PC'nin yerel ağ IP'si + 127.0.0.1
  * istemci: yalnızca özel ağ (192.168.x, 10.x, 172.16-31.x) ve localhost; gerisi 403
  * token kontrolü orijinaldeki gibi (token.txt; APK'nın içine gömülü)

Çalıştırma (punho klasöründen):
    python -X utf8 windows\\central_windows.py            # LAN IP'yi kendisi bulur
    python -X utf8 windows\\central_windows.py --ip 192.168.1.20
    python -X utf8 windows\\central_windows.py --url      # APK'ya gömülecek adresi yazar ve çıkar
"""
import argparse
import ipaddress
import os
import socket
import socketserver
import sys
import threading
import time
from http.server import ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

KOK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOK))

ap = argparse.ArgumentParser(description="punho: Windows slayt kumandası")
ap.add_argument("--ip", help="dinlenecek yerel ağ IP'si (varsayılan: otomatik)")
ap.add_argument("--url", action="store_true", help="telefonun kullanacağı adresi yaz ve çık")
ap.add_argument("--her-pencere", action="store_true",
                help="tuşları PowerPoint önde olmasa da gönder (önerilmez)")
ARGS = ap.parse_args()
sys.argv = sys.argv[:1]  # central.py sys.argv[1]'i HOST sanmasın

import config  # noqa: E402


def lan_ip():
    """Varsayılan rotanın arayüz IP'si. Paket göndermez (UDP connect yalnızca rota seçer)."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("10.255.255.255", 1))
        return s.getsockname()[0]
    except OSError:
        return None
    finally:
        s.close()


IP = ARGS.ip or lan_ip()
if not IP or not ipaddress.ip_address(IP).is_private or ipaddress.ip_address(IP).is_loopback:
    sys.exit(f"Yerel ağ IP'si bulunamadı ({IP!r}). Wi-Fi'a bağlı mısın? --ip ile verebilirsin.")
PORTA = config.PORTA

if ARGS.url:
    print(f"http://{IP}:{PORTA}")
    sys.exit(0)

import central  # noqa: E402  (orijinal; burada yalnızca sınıfları kullanılıyor)
from windows.slayt_windows import PowerPointSlayt, on_pencere_programi  # noqa: E402


class CentralWindows(central.Central):
    """Orijinal Central; tek fark mod listesi (yalnızca slayt kumandası)."""

    def __init__(self, modo):
        self.trava = threading.RLock()
        self.cond = threading.Condition(self.trava)
        self.modos = [modo]
        self.por_id = {modo.id: modo}
        self.menu_i = 0
        self.ocultos = set()
        self.ativo = None
        self.pilha = []
        self.linha = ""
        self.versao = int((time.time() - 1.7e9) * 10)
        self.notifs = []
        self._notif_id = int((time.time() - 1.7e9) * 10)
        self._geracao = 0
        self.mostrar_menu()


# Slayt kumandasında işi olmayan uç noktalar: Claude onay hook'u, bildirim,
# menü düzenleme, PDF slayt sayfası, eski app uyumluluğu.
KAPALI = {"/api/pedido", "/api/aviso", "/api/visivel", "/slides", "/slides/img", "/janelas", "/acao"}


TELEFON = {"son": 0.0}  # telefonun son bağlandığı an


def _yerel_mi(adres):
    a = ipaddress.ip_address(adres.split("%")[0])
    return a.is_loopback or bool(getattr(a, "ipv4_mapped", None) and a.ipv4_mapped.is_loopback)


APK = KOK / "wristnext.apk"  # windows/build_apk.ps1 üretir


def apk_linki():
    return f"http://{IP}:{PORTA}/app.apk?t={central.TOKEN}"


def son_basislar(n=6):
    """acoes.log: 'YYYY-MM-DD HH:MM:SS<TAB>mod<TAB>tuş' -> ['HH:MM:SS tuş', ...] (yeniden eskiye)."""
    if not central.LOG.exists():
        return []
    cikti = []
    for s in central.LOG.read_text(encoding="utf-8", errors="replace").splitlines()[-n:][::-1]:
        p = s.split("\t")
        if len(p) == 3:
            cikti.append({"saat": p[0][-8:], "tus": p[2]})
    return cikti


def yonetim_durum():
    m = central.C.por_id["ppt"]
    pencere = on_pencere_programi()
    return {
        "url": f"http://{IP}:{PORTA}",
        "linha": central.C.linha,
        "telefon": time.time() - TELEFON["son"] < 35,
        "pencere": pencere,
        "ppt": pencere == "powerpnt.exe",
        "sayac": m.sayac, "siyah": m.siyah,
        "apk": APK.exists(),
        "log": son_basislar(),
    }


def qr_svg():
    import qrcode
    import qrcode.image.svg
    return qrcode.make(apk_linki(), image_factory=qrcode.image.svg.SvgPathImage, box_size=8, border=1).to_string()


class HandlerWindows(central.Handler):
    def _yonetim(self, metod):
        """Yönetim paneli: yalnızca bu PC'den (127.0.0.1), token'sız."""
        yol = urlparse(self.path).path
        if not yol.startswith("/yonetim"):
            return False
        if not _yerel_mi(self.client_address[0]):
            self._enviar(404, {"erro": "caminho"})
            return True
        if metod == "GET" and yol == "/yonetim":
            self._enviar(200, (KOK / "windows" / "panel.html").read_bytes(), "text/html; charset=utf-8")
        elif metod == "GET" and yol == "/yonetim/durum":
            self._enviar(200, yonetim_durum())
        elif metod == "GET" and yol == "/yonetim/qr.svg":
            self._enviar(200, qr_svg(), "image/svg+xml")
        elif metod == "POST" and yol == "/yonetim/sifirla":
            m = central.C.por_id["ppt"]
            m.sayac, m.siyah = 0, False
            central.C.entrar("ppt")
            self._enviar(200, {"ok": True})
        elif metod == "POST" and yol == "/yonetim/kapat":
            self._enviar(200, {"ok": True})
            threading.Timer(0.3, os._exit, args=(0,)).start()
        else:
            self._enviar(404, {"erro": "caminho"})
        return True

    def _telefon_gordu(self):
        if (not _yerel_mi(self.client_address[0]) and self.headers.get("X-Token") == central.TOKEN
                and urlparse(self.path).path in ("/espera", "/botao")):
            TELEFON["son"] = time.time()

    def _autorizado(self, q):
        adres = ipaddress.ip_address(self.client_address[0].split("%")[0])
        if getattr(adres, "ipv4_mapped", None):
            adres = adres.ipv4_mapped
        if not (adres.is_loopback or adres.is_private):
            self._enviar(403, {"erro": "yalnizca yerel ag"})
            return False
        return super()._autorizado(q)

    def _kapali(self):
        yol = urlparse(self.path).path
        if yol in KAPALI or yol.startswith("/api/modo/"):
            self._enviar(404, {"erro": "kapali"})
            return True
        return False

    def do_GET(self):
        if self._yonetim("GET") or self._kapali():
            return
        if urlparse(self.path).path == "/app.apk":
            if not self._autorizado(parse_qs(urlparse(self.path).query)):
                return
            if not APK.exists():
                return self._enviar(404, {"erro": "run windows\\build_apk.ps1"})
            return self._enviar(200, APK.read_bytes(), "application/vnd.android.package-archive",
                                {"Content-Disposition": 'attachment; filename="wristnext.apk"'})
        self._telefon_gordu()
        super().do_GET()

    def do_POST(self):
        if self._yonetim("POST") or self._kapali():
            return
        self._telefon_gordu()
        super().do_POST()


class HizliSunucu(ThreadingHTTPServer):
    """HTTPServer açılışta IP için ters DNS (getfqdn) yapıp saniyelerce bekliyor; gerek yok."""

    def server_bind(self):
        socketserver.TCPServer.server_bind(self)
        self.server_name, self.server_port = self.server_address[:2]


def main():
    central.C = CentralWindows(PowerPointSlayt(her_pencere=ARGS.her_pencere))
    central.C.entrar("ppt")  # saat açılır açılmaz kumanda olsun

    yerel = HizliSunucu(("127.0.0.1", PORTA), HandlerWindows)
    threading.Thread(target=yerel.serve_forever, daemon=True).start()
    lan = HizliSunucu((IP, PORTA), HandlerWindows)

    print(f"WristNext  phone: http://{IP}:{PORTA}  panel: http://127.0.0.1:{PORTA}/yonetim")
    print("Ctrl+C or the panel's power button stops it.")
    try:
        lan.serve_forever()
    except KeyboardInterrupt:
        print("\nkapandı")


if __name__ == "__main__":
    main()
