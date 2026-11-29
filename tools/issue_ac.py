# -*- coding: utf-8 -*-
"""tools/issue_ac.py — Doğrulama bekleyen ölçekler için GitHub Issue oluşturucu.

Kullanım:
  python3 tools/issue_ac.py --dry-run
  python3 tools/issue_ac.py --repo hypothermia15/olcek-puanlama --apply

Not: --apply için ortamda GITHUB_TOKEN değişkeni tanımlı olmalı (issues: write yetkili)
veya `gh` CLI oturumu açık olmalıdır.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

LISTE = Path(__file__).resolve().parent / 'issue_listesi.json'
ETIKETLER = [
    {'name': 'dogrulama-bekliyor', 'color': 'd97706', 'description': 'Türkçe geçerlik-güvenirlik makalesiyle teyit bekliyor'},
    {'name': 'turkce-uyarlama', 'color': '0d6b6e', 'description': 'Türkçe ölçek uyarlama anahtarı / madde dağılımı'},
]


def api_istek(method, url, token, payload=None):
    data = json.dumps(payload).encode('utf-8') if payload is not None else None
    req = urllib.request.Request(
        url,
        data=data,
        method=method,
        headers={
            'Accept': 'application/vnd.github+json',
            'Authorization': f'Bearer {token}',
            'User-Agent': 'olcek-puanlama-issue-ac',
            'Content-Type': 'application/json',
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode('utf-8'))


def main():
    p = argparse.ArgumentParser(description='Doğrulama bekleyen ölçek Issue\'larını açar.')
    p.add_argument('--repo', default='hypothermia15/olcek-puanlama', help='Hedef GitHub reposu (sahip/ad)')
    p.add_argument('--apply', action='store_true', help='Gerçekten Issue oluştur (yoksa yalnızca önizler)')
    args = p.parse_args()

    issues = json.loads(LISTE.read_text(encoding='utf-8'))
    print(f'Toplam {len(issues)} doğrulama Issue taslağı yüklendi ({args.repo}).')

    if not args.apply:
        for it in issues:
            print(f"  [{it['no']:02d}] {it['title']}")
        print('\nÖnizleme tamamlandı. Gerçekten açmak için --apply ekleyin.')
        return

    token = os.environ.get('GITHUB_TOKEN')
    if token:
        base = f'https://api.github.com/repos/{args.repo}'
        for et in ETIKETLER:
            try:
                api_istek('POST', f'{base}/labels', token, et)
            except urllib.error.HTTPError as e:
                if e.code != 422:
                    raise
        for it in issues:
            res = api_istek('POST', f'{base}/issues', token, {
                'title': it['title'],
                'body': it['body'],
                'labels': it['labels'],
            })
            print(f"Açıldı #{res['number']}: {it['title']}")
        return

    if shutil.which('gh'):
        for et in ETIKETLER:
            subprocess.run(
                ['gh', 'label', 'create', et['name'], '--repo', args.repo, '--color', et['color'], '--description', et['description'], '--force'],
                check=False,
            )
        for it in issues:
            subprocess.run(
                ['gh', 'issue', 'create', '--repo', args.repo, '--title', it['title'], '--body', it['body'], '--label', ','.join(it['labels'])],
                check=True,
            )
            print(f"Açıldı: {it['title']}")
        return

    sys.exit('Hata: --apply için GITHUB_TOKEN ortam değişkeni veya kurulu `gh` CLI gerekir.')


if __name__ == '__main__':
    main()
