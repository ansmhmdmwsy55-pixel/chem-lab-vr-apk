with open("index.html", "r", encoding="utf-8") as f:
    h = f.read()

old_hud = """<button id="mix">امزج</button>
<button class="mat" data-m="H2O">H2O</button>
<button class="mat" data-m="Na">Na</button>
<button class="mat" data-m="NaOH">NaOH</button>
<button class="mat" data-m="CuSO4">CuSO4</button>
<button id="clear">تفريغ</button>"""

new_hud = """<button id="mix">امزج</button>
<button class="mat" data-m="H2O">H2O</button>
<button class="mat" data-m="Na">Na</button>
<button class="mat" data-m="NaOH">NaOH</button>
<button class="mat" data-m="CuSO4">CuSO4</button>
<button class="mat" data-m="HCl">HCl</button>
<button class="mat" data-m="FeCl3">FeCl3</button>
<button class="mat" data-m="KI">KI</button>
<button class="mat" data-m="Pb(NO3)2">Pb(NO3)2</button>
<button id="heat">تسخين</button>
<button id="clear">تفريغ</button>"""

assert old_hud in h, "old_hud not found"
h = h.replace(old_hud, new_hud)
with open("index.html", "w", encoding="utf-8") as f:
    f.write(h)
print("تم إضافة المواد وأداة التسخين للواجهة")
