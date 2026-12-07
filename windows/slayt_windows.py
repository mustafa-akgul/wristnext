"""Windows için slayt kumandası: saatin düğmeleri PowerPoint'e ok tuşu olarak gider.

Orijinal modos/slides.py tuş göndermez (PDF'i resme çevirip /slides sayfasında
gösterir). Bu mod onun yerine, öndeki pencereye gerçek klavye tuşu basar:

    ⏭  -> Sağ ok   (sonraki slayt / animasyon)
    ⏮  -> Sol ok   (önceki slayt)
    ⏯  -> B tuşu   (siyah ekran aç/kapat; PowerPoint slayt gösterisinde)

Güvenlik: varsayılan olarak tuş yalnızca öndeki pencere PowerPoint ise gönderilir.
Başka bir uygulama öndeyse (ör. bir editör) tuş basılmaz, saatte uyarı çıkar.
"""
import ctypes
import os
from ctypes import wintypes

from pynput.keyboard import Controller, Key

from modos.base import Modo

_klavye = Controller()
_user32 = ctypes.WinDLL("user32", use_last_error=True)
_kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
_kernel32.OpenProcess.restype = wintypes.HANDLE
_user32.GetForegroundWindow.restype = wintypes.HWND

# Slayt gösterisini çalıştırabilen programlar (küçük harf, .exe adı)
SUNUM_PROGRAMLARI = {"powerpnt.exe"}


def on_pencere_programi():
    """Öndeki pencerenin .exe adı (küçük harf); bulunamazsa None."""
    hwnd = _user32.GetForegroundWindow()
    if not hwnd:
        return None
    pid = wintypes.DWORD()
    _user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
    h = _kernel32.OpenProcess(0x1000, False, pid.value)  # PROCESS_QUERY_LIMITED_INFORMATION
    if not h:
        return None
    try:
        boyut = wintypes.DWORD(1024)
        yol = ctypes.create_unicode_buffer(boyut.value)
        if not _kernel32.QueryFullProcessImageNameW(h, 0, yol, ctypes.byref(boyut)):
            return None
        return os.path.basename(yol.value).lower()
    finally:
        _kernel32.CloseHandle(h)


def bas(tus):
    _klavye.press(tus)
    _klavye.release(tus)


class PowerPointSlayt(Modo):
    id, nome = "ppt", "Slides"
    usa_anterior = True  # ⏮ menüye dönmesin, önceki slayt olsun

    def __init__(self, her_pencere=False):
        self.her_pencere = her_pencere  # True: odak kontrolü yok (önerilmez)
        self.sayac = 0                  # yalnızca saatte geri bildirim için
        self.siyah = False

    # Saat ekranı: tek satır, en fazla 16 rakam genişliği (modos/tela.py)
    def entrar(self, c):
        c.mostrar("Ready →")

    def botao(self, c, b):
        program = on_pencere_programi()
        if not self.her_pencere and program not in SUNUM_PROGRAMLARI:
            c.mostrar("No PowerPoint")
            return
        if b == "proxima":
            bas(Key.right)
            self.sayac += 1
            self.siyah = False
            c.mostrar(f"→  {self.sayac}")
        elif b == "anterior":
            bas(Key.left)
            self.sayac = max(0, self.sayac - 1)
            self.siyah = False
            c.mostrar(f"←  {self.sayac}")
        elif b == "play":
            bas("b")
            self.siyah = not self.siyah
            c.mostrar("■  Blank" if self.siyah else f"→  {self.sayac}")

    def estado(self):
        return {"sayac": self.sayac, "siyah": self.siyah, "on_pencere": on_pencere_programi()}
