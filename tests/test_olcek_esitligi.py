# -*- coding: utf-8 -*-
"""Ölçek Puanlama otomatik doğrulama testi (sıfır dış Python bağımlılığı).

Kontroller:
1. olcek-puanlama.xlsx içindeki sayfa adları (ENVANTER, DENETİM + 51 ölçek) ile index.html DEFS tutarlılığı.
2. Her ölçeğin tüm çıktı hücrelerinin ilgili Excel sayfasında mevcut olması ve formül içermesi.
3. Her ölçeğin madde kimliklerinde yineleme olmaması ve tüm çıktı bağımlılıklarının (deps) geçerli maddelere işaret etmesi.
4. Node.js kuruluysa index.html içindeki makeEngine motoruyla 51 ölçeğin 344 çıktısının min/orta/maks/eksik uç değerlerde hatasız çalışması.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HTML_PATH = ROOT / 'index.html'
XLSX_PATH = ROOT / 'olcek-puanlama.xlsx'
NS = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}


def xlsx_sayfalari_oku(path: Path):
    """Dış kütüphane olmadan xlsx içindeki sayfa adlarını ve hücre formüllerini okur."""
    with zipfile.ZipFile(path) as z:
        wb = ET.fromstring(z.read('xl/workbook.xml'))
        rels = ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))
        rmap = {r.attrib['Id']: r.attrib['Target'].lstrip('/') for r in rels}
        sayfalar = {}
        for s in wb.findall('.//m:sheet', NS):
            ad = s.attrib['name']
            rid = s.attrib['{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id']
            target = rmap[rid]
            xml_path = target if target.startswith('xl/') else 'xl/' + target
            sr = ET.fromstring(z.read(xml_path))
            hucreler = {}
            for c in sr.findall('.//m:c', NS):
                ref = c.attrib.get('r')
                if not ref:
                    continue
                f_el = c.find('m:f', NS)
                v_el = c.find('m:v', NS)
                hucreler[ref] = {
                    'has_formula': f_el is not None,
                    'formula': (f_el.text or '') if f_el is not None else '',
                    'has_value': v_el is not None,
                }
            sayfalar[ad] = hucreler
        return sayfalar


def test_yapi_ve_xlsx():
    html_text = HTML_PATH.read_text(encoding='utf-8')
    m = re.search(r'^const DEFS=(\[.*?\]);$', html_text, flags=re.M)
    assert m, 'index.html içinde `const DEFS=[...];` bulunamadı'
    defs = json.loads(m.group(1))
    assert len(defs) == 51, f'51 ölçek bekleniyordu, {len(defs)} bulundu'

    sayfalar = xlsx_sayfalari_oku(XLSX_PATH)
    assert 'ENVANTER' in sayfalar, 'Excel içinde ENVANTER sayfası yok'
    assert 'DENETİM' in sayfalar, 'Excel içinde DENETİM sayfası yok'
    olcek_sayfalari = {k for k in sayfalar if k not in ('ENVANTER', 'DENETİM')}
    def_sayfalari = {d['sheet'] for d in defs}

    eksik_xlsx = def_sayfalari - olcek_sayfalari
    eksik_html = olcek_sayfalari - def_sayfalari
    assert not eksik_xlsx, f'index.html içinde olup xlsx dosyasında olmayan sayfalar: {eksik_xlsx}'
    assert not eksik_html, f'xlsx içinde olup index.html içinde olmayan sayfalar: {eksik_html}'

    toplam_cikti = 0
    for d in defs:
        sheet = d['sheet']
        items = d['items']
        assert len(items) == len(set(items)), f'{sheet}: yinelenen madde kimliği var'
        item_set = set(items)
        assert d['outputs'], f'{sheet}: hiç çıktı tanımlı değil'
        hucreler = sayfalar[sheet]
        for o in d['outputs']:
            toplam_cikti += 1
            cell = o['cell']
            assert cell in hucreler, f'{sheet}: çıktı hücresi {cell} ({o["label"]}) Excel sayfasında yok'
            assert hucreler[cell]['has_formula'], f'{sheet}: {cell} ({o["label"]}) Excel hücresinde formül yok'
            bilinmeyen = [dep for dep in o['deps'] if dep not in item_set]
            assert not bilinmeyen, f'{sheet}: {cell} bilinmeyen madde bağımlılıkları: {bilinmeyen}'

    print(f'[OK] Yapı ve Excel eşleşmesi doğrulandı: {len(defs)} ölçek, {toplam_cikti} çıktı hücresi (tümü formüllü).')
    return defs, html_text



def test_akran_iliskileri_xlsx(defs):
    # Kaner (2000), tablo 2, s. 80: madde 4 Bağlılık, madde 5 Sadakat.
    d = next(d for d in defs if d['sheet'] == 'Akran İlişkileri Ölçeği')
    assert next(o for o in d['outputs'] if o['cell'] == 'C4')['deps'] == ['3', '5', '17']
    cells = xlsx_sayfalari_oku(XLSX_PATH)[d['sheet']]
    assert cells['C1']['formula'] == 'A1+A4+A10+A11+A12+A13+A15+A16'
    assert cells['C4']['formula'] == 'A3+A5+A17'
    print('[OK] Akran İlişkileri: Excel formülleri ve web madde eşleşmesi doğrulandı.')

def test_js_motoru(html_text: str):
    if not shutil.which('node'):
        print('[ATLANDI] Node.js bulunamadığı için JS motoru çalışma testi atlandı.')
        return

    # <script> bloğunun yalnızca veri + makeEngine kısmını ayır ({ ... } UI bloğundan öncesi)
    m_sc = re.search(r'<script>\s*(const DEFS=.*?)\n\{\nconst \$=', html_text, flags=re.S)
    assert m_sc, 'index.html içinde makeEngine betik bloğu ayrıştırılamadı'
    engine_src = m_sc.group(1)

    harness = engine_src + r"""
let totalOutputs = 0;
let errors = [];
for (const d of DEFS) {
  const eng = makeEngine(d);
  const lo = d.range ? d.range[0] : 0;
  const hi = d.range ? d.range[1] : 3;
  const mid = Math.round((lo + hi) / 2);

  // 1) Min, mid, max tam yanıt testleri
  for (const [etiket, val] of [['min', lo], ['mid', mid], ['max', hi]]) {
    const ans = {};
    for (const id of d.items) ans[id] = val;
    const res = eng(ans);
    if (res.length !== d.outputs.length) {
      errors.push(`${d.sheet} (${etiket}): çıktı sayısı uyuşmuyor`);
    }
    for (const r of res) {
      if (etiket === 'mid') totalOutputs++;
      if (r.missing !== 0) errors.push(`${d.sheet} (${etiket}) ${r.cell}: missing=${r.missing}`);
      const okVal = (typeof r.value === 'number' && Number.isFinite(r.value)) || (typeof r.value === 'string' && r.value.length > 0);
      if (!okVal) errors.push(`${d.sheet} (${etiket}) ${r.cell} (${r.label}): geçersiz değer=${JSON.stringify(r.value)}`);
    }
  }

  // 2) Boş yanıt (eksik madde) testi: motor çökmemeli ve missing > 0 raporlamalı
  const emptyRes = eng({});
  for (const r of emptyRes) {
    if (r.missing < 1) errors.push(`${d.sheet} (boş) ${r.cell}: missing 0 döndü`);
  }
}

// Madde 4 ve 5'in etkisini birbirinden ayır; ortak uç değerler hatayı yakalamaz.
const akran = DEFS.find(d => d.sheet === 'Akran İlişkileri Ölçeği');
const akranEngine = makeEngine(akran);
const temel = Object.fromEntries(akran.items.map(id => [id, 1]));
const puan = answers => akranEngine(answers).map(r => [r.value, r.missing]);
for (const [label, answers, expected] of [
  ['temel', temel, [[8, 0], [4, 0], [3, 0], [3, 0]]],
  ['madde 4', {...temel, '4': 2}, [[9, 0], [4, 0], [3, 0], [3, 0]]],
  ['madde 5', {...temel, '5': 2}, [[8, 0], [4, 0], [3, 0], [4, 0]]],
  ['madde 5 eksik', Object.fromEntries(Object.entries(temel).filter(([id]) => id !== '5')),
   [[8, 0], [4, 0], [3, 0], [2, 1]]],
]) {
  if (JSON.stringify(puan(answers)) !== JSON.stringify(expected)) {
    errors.push(`Akran İlişkileri (${label}): ${JSON.stringify(puan(answers))}`);
  }
}
if (errors.length) {
  console.error('JS MOTOR HATALARI:\n' + errors.slice(0, 20).join('\n'));
  process.exit(1);
}
console.log(`[OK] JS hesaplama motoru doğrulandı: ${DEFS.length} ölçek × 4 uç senaryo (${totalOutputs} çıktı × 3 tam + boş).`);
"""
    with tempfile.NamedTemporaryFile('w', suffix='.mjs', encoding='utf-8', delete=False) as tf:
        tf.write(harness)
        tmp_path = Path(tf.name)
    try:
        proc = subprocess.run(['node', str(tmp_path)], capture_output=True, text=True, encoding='utf-8')
        if proc.stdout:
            print(proc.stdout.strip())
        if proc.returncode != 0:
            if proc.stderr:
                print(proc.stderr.strip(), file=sys.stderr)
            sys.exit(proc.returncode)
    finally:
        tmp_path.unlink(missing_ok=True)


if __name__ == '__main__':
    defs, html_text = test_yapi_ve_xlsx()
    test_akran_iliskileri_xlsx(defs)
    test_js_motoru(html_text)
