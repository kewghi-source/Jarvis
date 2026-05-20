import time
from memory import remember, recall
from ai import ask_ai


def brain(cmd):
    cmd = cmd.lower().strip()

    if not cmd:
        return ""

    # 🧠 ÖĞREN
    if cmd.startswith("öğren"):
        try:
            data = cmd.replace("öğren", "", 1).strip()
            k, v = data.split("=", 1)
            remember(k.strip(), v.strip())
            return f"Öğrendim: {k} = {v}"
        except:
            return "Format: öğren isim=Ahmet"

    # 📚 HAFIZA
    if "adım ne" in cmd:
        name = recall("isim")
        return f"Adın {name}" if name else "Bilmiyorum"

    # ⏰ SİSTEM
    if "saat" in cmd:
        return time.strftime("%H:%M:%S")

    if "merhaba" in cmd:
        return "Merhaba"

    # 🤖 AI
    return ask_ai(cmd)