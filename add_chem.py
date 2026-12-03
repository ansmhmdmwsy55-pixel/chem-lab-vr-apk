with open("index.html", "r", encoding="utf-8") as f:
    h = f.read()

# إضافة موقد/شعلة تسخين تحت الدورق على الطاولة
burner_code = """const burner = new THREE.Mesh(
  new THREE.CylinderGeometry(0.2, 0.24, 0.1, 20),
  new THREE.MeshStandardMaterial({ color: 0x334155 })
);
burner.position.set(0, 0.77, -1.7);
const flame = new THREE.Mesh(
  new THREE.ConeGeometry(0.11, 0.22, 16),
  new THREE.MeshBasicMaterial({ color: 0xf97316, transparent: true, opacity: 0 })
);
flame.position.set(0, 0.9, -1.7);
scene.add(burner, flame);
let heating = false;
"""

h = h.replace("const precMat = new THREE.MeshStandardMaterial", burner_code + "\nconst precMat = new THREE.MeshStandardMaterial")

# توسيع التفاعلات الكيميائية (ألوان، رواسب، فقاعات)
old_mix = """      if (a === 'CuSO4' && b === 'NaOH') {
        eq = 'CuSO4 + 2NaOH -> Cu(OH)2 + Na2SO4';
        dsc = 'راسب أزرق كثيف من هيدروكسيد النحاس في قاع الدورق.';
        liqMat.color.setHex(0x60a5fa);
        precMat.color.setHex(0x0284c7);
        precMat.opacity = 0.9;
        spawnBubbles(12, 0xbae6fd);
      } else if (a === 'Na' && b === 'H2O') {
        eq = '2Na + 2H2O -> 2NaOH + H2↑';
        dsc = 'تفاعل عنيف مع تصاعد فقاعات غاز الهيدروجين.';
        liqMat.color.setHex(0x93c5fd);
        precMat.opacity = 0;
        spawnBubbles(35, 0xffffff);
      } else {"""

new_mix = """      if (a === 'CuSO4' && b === 'NaOH') {
        eq = 'CuSO4 + 2NaOH -> Cu(OH)2 + Na2SO4';
        dsc = 'راسب أزرق كثيف من هيدروكسيد النحاس في قاع الدورق.';
        liqMat.color.setHex(0x60a5fa);
        precMat.color.setHex(0x0284c7);
        precMat.opacity = 0.9;
        spawnBubbles(12, 0xbae6fd);
      } else if (a === 'Na' && b === 'H2O') {
        eq = '2Na + 2H2O -> 2NaOH + H2↑';
        dsc = 'تفاعل نشط مع تصاعد فقاعات غاز الهيدروجين.';
        liqMat.color.setHex(0x93c5fd);
        precMat.opacity = 0;
        spawnBubbles(35, 0xffffff);
      } else if (a === 'FeCl3' && b === 'NaOH') {
        eq = 'FeCl3 + 3NaOH -> Fe(OH)3 + 3NaCl';
        dsc = 'راسب بني محمر من هيدروكسيد الحديد الثلاثي.';
        liqMat.color.setHex(0xd97706);
        precMat.color.setHex(0x7c2d12);
        precMat.opacity = 0.92;
        spawnBubbles(10, 0xfde68a);
      } else if (a === 'KI' && b === 'Pb(NO3)2') {
        eq = '2KI + Pb(NO3)2 -> PbI2 + 2KNO3';
        dsc = 'راسب أصفر ذهبي لامع من يوديد الرصاص (مطر الذهب).';
        liqMat.color.setHex(0xfacc15);
        precMat.color.setHex(0xeab308);
        precMat.opacity = 0.95;
        spawnBubbles(14, 0xfef08a);
      } else if ((a === 'HCl' && b === 'NaOH') || (a === 'NaOH' && b === 'HCl')) {
        eq = 'HCl + NaOH -> NaCl + H2O';
        dsc = 'تفاعل تعادل ينتج محلولاً ملحياً صافياً مع دفء خفيف.';
        liqMat.color.setHex(0x38bdf8);
        precMat.opacity = 0;
        spawnBubbles(15, 0xe0f2fe);
      } else if (a === 'HCl' && b === 'Na') {
        eq = '2Na + 2HCl -> 2NaCl + H2↑';
        dsc = 'تفاعل سريع وتصاعد كثيف لغاز الهيدروجين.';
        liqMat.color.setHex(0x67e8f9);
        precMat.opacity = 0;
        spawnBubbles(40, 0xffffff);
      } else {"""

assert old_mix in h, "old_mix not found"
h = h.replace(old_mix, new_mix)

# ربط زر التسخين بتفعيل الشعلة وتوليد الفقاعات
heat_logic = """document.getElementById('heat').onclick = () => {
  heating = !heating;
  flame.material.opacity = heating ? 0.85 : 0;
  document.getElementById('eq').textContent = heating ? 'الموقد: قيد التسخين' : 'الموقد: متوقف';
  if (heating) spawnBubbles(20, 0xfef9c3);
};
"""
h = h.replace("document.getElementById('clear').onclick", heat_logic + "\ndocument.getElementById('clear').onclick")

# إضافة حركة خفيفة للهب عند التسخين
h = h.replace("  renderer.render(scene, camera);", "  if (heating) { flame.scale.y = 0.85 + Math.sin(performance.now() * 0.02) * 0.25; }\n  renderer.render(scene, camera);")

with open("index.html", "w", encoding="utf-8") as f:
    f.write(h)
print("تم إضافة التفاعلات الجديدة والموقد بنجاح")
