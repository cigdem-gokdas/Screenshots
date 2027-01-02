# ruff: noqa
"""README resimlerini çizer: READMATH=<readmath>/skills/readmath/scripts python3 tools/readme_art.py"""
import sys; from pathlib import Path
sys.path.insert(0, str(Path.home() / ".readmath"))      # the drawing style stays on the author's computer, see github.com/cigdem-gokdas/readmath
from readme_style import *
from readmath.maths import Scene, bezier, box, circle, ellipse, polygon, segment


def phone(t=1):
    """A phone with a forgotten screenshot; the corners close in and it is ticked off."""
    s = Scene((-1, -1, 1, .95), gap=.03); s.put(box(.98, 1.8, 0, -.03, .16), 5, shade=.35); s.put(box(.84, 1.64, 0, -.03, .1), 10, .1)
    s.put(box(.62, .5, 0, .38, .05), 6, .08); s.put(polygon([(-.27, .17), (-.1, .42), (.02, .27), (.12, .38), (.27, .17)], .01), 3, .05); s.put(circle(.06, .16, .52), 1, .05)
    for i, (w, c) in enumerate(((.56, 0), (.44, 2), (.5, 1))): s.put(box(w, .1, -.31 + w / 2, -.06 - i * .19, .04), c, .05)
    q = .98 - .12 * t
    for a in (-1, 1):
        for b in (-1, 1): x, y = a * q * .98, b * (q - .08) - .03; s.put(segment(x, y, x - a * .22, y, .035) | segment(x, y, x, y - b * .22, .035), 1, .05)
    if t > .6: s.put(circle(.27, .4, -.58), 3, .14); s.put(segment(.28, -.58, .37, -.69, .035) | segment(.37, -.69, .53, -.47, .035), 6, shade=1)
    return s


save(hero("Unuttuğum Screenshotlar", "Kaydedip unuttuğun ekran görüntülerini bulur, okur, listeye çevirir.", phone, "kayıtların telefonunda kalır", frames=5), "hero", (860, 300), (440, 480),
     "Unuttuğum Screenshotlar. Kaydedip unuttuğun ekran görüntülerini bulur, okur, listeye çevirir. Kayıtların telefonunda kalır. Noktalardan bir telefon; köşeleri ekran görüntüsü gibi kapanıyor ve yanında bir onay işareti beliriyor.")
for n, f, alt in (("arsiv", "library-light", "Tüm kayıtlar: arama, filtreler ve koleksiyonlara ayrılmış üç kayıt"), ("ayrinti", "details-light", "Bir kaydın ayrıntısı: koleksiyonu, tarihi ve durumu"), ("bakis", "review-dark", "Günlük bakış, koyu tema: bekleyen kayıtlar ve küçük bir öneri")): pic(f"docs/images/{f}.png", n, alt, "32%")
save(architecture({"u": ("phone", "Ekranlar", "ui/", 0, 1), "a": ("gear", "AppController", "application/", 1, 1), "s": ("photo", "Eşitleme", "Fotoğraflar", 2, 0), "o": ("chat", "Metin tanıma", "Apple Vision", 3, 0), "r": ("rules", "Kayıtlar", "EntryRepository", 2, 1), "d": ("data", "Veritabanı", "Drift, SQLite", 3, 1), "l": ("shield", "Hesap ve Pro", "isteğe bağlı", 2, 2), "f": ("cloud", "Servisler", "Firebase, RevenueCat", 3, 2)},
                  [("u", "a"), ("a", "s"), ("s", "o"), ("a", "r"), ("r", "d"), ("a", "l"), ("l", "f")]), "mimari", (860, 480), (440, 560),
     "Ekranlar AppController'a bağlıdır. Controller fotoğraflardaki ekran görüntülerini eşitler ve metnini Apple Vision ile cihazda okutur, kayıtları EntryRepository üzerinden Drift ve SQLite'ta saklar. Hesap ve Pro isteğe bağlıdır, Firebase ve RevenueCat ile çalışır.")
