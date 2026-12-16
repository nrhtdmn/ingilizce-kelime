"""Gramer bölümünü derler: araclar/gramer/*.md  ->  gramer.json

Kullanım:  python araclar/gramer.py gramer.json

Dosya adı seviyeyi belirler (a1.md, a2.md ... c2.md). Biçim:

  # Ünite başlığı
  ## konu-id | Konu başlığı
  :: Konu listesinde görünen tek satırlık özet
  Düz satırlar paragraftır (boş satır paragrafı bitirir).
  ### Ara başlık
  - madde
  | tablo | satırı |        (ilk satır başlık; |---| satırı atlanır)
  > İngilizce | Türkçe                 (örnek cümle; istenirse ortaya okunuş: İng. | okunuş | Tr.)
  !! ipucu kutusu
  !x sık yapılan hata kutusu
  ? Soru | *doğru şık | yanlış | yanlış => isteğe bağlı açıklama

Satır içinde **kalın** ve `vurgulu İngilizce` kullanılabilir.
"""
import json, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT / "gramer"
LEVELS = ["A1", "A2", "B1", "B2", "C1", "C2"]
LEVEL_NAMES = {"A1": "Başlangıç", "A2": "Temel", "B1": "Orta", "B2": "Orta-üstü", "C1": "İleri", "C2": "Uzman"}


def parse(path, level, problems):
    units, unit, topic, para, lst, table = [], None, None, [], [], []

    def flush():
        nonlocal para, lst, table
        if topic is None:
            para, lst, table = [], [], []
            return
        b = topic["blocks"]
        if para:
            b.append({"t": "p", "x": " ".join(para)})
        if lst:
            b.append({"t": "ul", "x": lst})
        if table:
            b.append({"t": "table", "head": table[0], "rows": table[1:]})
        para, lst, table = [], [], []

    for n, raw in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        line = raw.rstrip()
        where = f"{path.name}:{n}"
        s = line.strip()
        if not s:
            flush(); continue
        if s.startswith("### "):
            flush(); topic["blocks"].append({"t": "h", "x": s[4:].strip()}); continue
        if s.startswith("## "):
            flush()
            if unit is None:
                problems.append(f"[{where}] Ünite başlığı olmadan konu"); continue
            parts = [p.strip() for p in s[3:].split("|", 1)]
            if len(parts) != 2:
                problems.append(f"[{where}] Konu satırı 'id | başlık' olmalı"); continue
            topic = {"id": parts[0], "title": parts[1], "summary": "", "blocks": [], "quiz": [], "_where": where}
            unit["topics"].append(topic); continue
        if s.startswith("# "):
            flush(); topic = None
            unit = {"title": s[2:].strip(), "topics": []}; units.append(unit); continue
        if topic is None:
            problems.append(f"[{where}] Konu dışında satır: {s[:40]}"); continue
        if s.startswith("::"):
            topic["summary"] = s[2:].strip(); continue
        if s.startswith("|"):
            if para or lst: flush()
            cells = [c.strip() for c in s.strip("|").split("|")]
            if all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                continue
            if table and len(cells) != len(table[0]):
                problems.append(f"[{where}] Tablo sütun sayısı tutmuyor")
            table.append(cells); continue
        if table: flush()
        if s.startswith("- "):
            if para: flush()
            lst.append(s[2:].strip()); continue
        if lst: flush()
        if s.startswith("> "):
            flush()
            parts = [p.strip() for p in s[2:].split("|")]
            if len(parts) == 2:
                parts = [parts[0], "", parts[1]]
            if len(parts) != 3 or not parts[0] or not parts[2]:
                problems.append(f"[{where}] Örnek 'İngilizce | Türkçe' olmalı"); continue
            b = topic["blocks"]
            if b and b[-1]["t"] == "ex":
                b[-1]["x"].append(parts)
            else:
                b.append({"t": "ex", "x": [parts]})
            continue
        if s.startswith("!!") or s.startswith("!x"):
            flush()
            topic["blocks"].append({"t": "tip" if s[1] == "!" else "warn", "x": s[2:].strip()}); continue
        if s.startswith("? "):
            flush()
            body, _, why = s[2:].partition("=>")
            parts = [p.strip() for p in body.split("|")]
            q, opts = parts[0], parts[1:]
            right = [i for i, o in enumerate(opts) if o.startswith("*")]
            if len(opts) < 2 or len(right) != 1:
                problems.append(f"[{where}] Soruda tam bir doğru (*) şık olmalı"); continue
            opts = [o.lstrip("*").strip() for o in opts]
            if len(set(opts)) != len(opts):
                problems.append(f"[{where}] Aynı şık iki kez")
            topic["quiz"].append({"q": q, "o": opts, "a": right[0], "w": why.strip()})
            continue
        para.append(s)
    flush()
    return units


def main():
    out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ROOT.parent / "gramer.json")
    problems, levels, ids = [], [], set()
    total = 0
    for lv in LEVELS:
        f = SRC / f"{lv.lower()}.md"
        if not f.exists():
            continue
        units = parse(f, lv, problems)
        for u in units:
            if not u["topics"]:
                problems.append(f"[{f.name}] Boş ünite: {u['title']}")
            for t in u["topics"]:
                w = t.pop("_where")
                if t["id"] in ids:
                    problems.append(f"[{w}] Tekrar eden konu id: {t['id']}")
                ids.add(t["id"])
                if not t["summary"]:
                    problems.append(f"[{w}] Özet (::) yok: {t['title']}")
                nex = sum(len(b["x"]) for b in t["blocks"] if b["t"] == "ex")
                if nex < 2:
                    problems.append(f"[{w}] En az 2 örnek olmalı: {t['title']}")
                if len(t["quiz"]) < 2:
                    problems.append(f"[{w}] En az 2 soru olmalı: {t['title']}")
                total += 1
        levels.append({"level": lv, "name": LEVEL_NAMES[lv], "units": units})
    data = {"levels": levels}
    out.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    counts = "  ".join(f"{l['level']}:{sum(len(u['topics']) for u in l['units'])}" for l in levels)
    print(f"{total} konu, {sum(len(l['units']) for l in levels)} ünite  |  {counts}")
    print("\n".join(problems) if problems else "Sorun yok")


if __name__ == "__main__":
    main()
