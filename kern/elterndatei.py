import base64, hashlib, hmac, os, textwrap, unicodedata

KOPF = "-----TUTORBAUKASTEN ELTERN-DATEI v1-----"
FUSS = "-----ENDE ELTERN-DATEI-----"
HINWEIS = ("Nur für Eltern. Öffnen und ändern nur im Eltern-Chat mit eurem Passwort.\n"
           "Passwort verloren? Dann muss diese Datei neu angelegt werden.\n"
           "Kinderprofil und Lernstände bleiben erhalten.")
RUNDEN = 600_000

def _schluessel(passwort, salz):
    p = unicodedata.normalize("NFC", passwort.strip()).encode("utf-8")
    k = hashlib.pbkdf2_hmac("sha256", p, salz, RUNDEN, 64)
    return k[:32], k[32:]

def _strom(daten, schluessel):
    aus = bytearray()
    for i in range(0, len(daten), 32):
        block = hmac.new(schluessel, (i // 32).to_bytes(8, "big"), hashlib.sha256).digest()
        aus += bytes(a ^ b for a, b in zip(daten[i:i + 32], block))
    return bytes(aus)

def verschluesseln(text, passwort):
    if len(passwort.strip()) < 8:
        raise ValueError("Das Passwort braucht mindestens 8 Zeichen.")
    salz = os.urandom(16)
    k_text, k_pruef = _schluessel(passwort, salz)
    geheim = _strom(text.encode("utf-8"), k_text)
    pruef = hmac.new(k_pruef, salz + geheim, hashlib.sha256).digest()
    inhalt = base64.b64encode(salz + pruef + geheim).decode("ascii")
    return "\n".join([KOPF, HINWEIS, "", *textwrap.wrap(inhalt, 64), FUSS, ""])

def entschluesseln(datei, passwort):
    try:
        mitte = datei.split(KOPF, 1)[1].split(FUSS, 1)[0].replace("\r", "")
        roh = base64.b64decode("".join(mitte.strip().split("\n\n", 1)[1].split()), validate=True)
    except (IndexError, ValueError):
        raise ValueError("Das ist keine vollständige Eltern-Datei.") from None
    salz, pruef, geheim = roh[:16], roh[16:48], roh[48:]
    k_text, k_pruef = _schluessel(passwort, salz)
    if not hmac.compare_digest(pruef, hmac.new(k_pruef, salz + geheim, hashlib.sha256).digest()):
        raise ValueError("Passwort falsch oder Datei beschädigt.")
    return _strom(geheim, k_text).decode("utf-8")
