"""Build dist/shop-builder.html: one offline file with three.js and jsPDF inside.
Needs the libraries once:  npm install   (reads package.json)
Then:                      python3 build.py
"""
import os
ROOT = os.path.dirname(os.path.abspath(__file__))
src = lambda *p: os.path.join(ROOT, *p)
t = open(src('src', 'template.html')).read()
t = t.replace('__STATE__', open(src('src', 'default-layout.json')).read()).replace('__ALTS__', open(src('src', 'starting-layouts.json')).read())
s = t.replace('__STANDALONE__', 'true')
for ln in ['<link rel="preconnect" href="https://fonts.googleapis.com">\n',
           '<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;700&display=swap" rel="stylesheet">\n']:
    s = s.replace(ln, '')
NM = src('node_modules')
libs = {'https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js': os.path.join(NM, 'jspdf/dist/jspdf.umd.min.js'),
        'https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js': os.path.join(NM, 'three/build/three.min.js'),
        'https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js': os.path.join(NM, 'three/examples/js/controls/OrbitControls.js')}
for url, path in libs.items():
    tag = f'<script src="{url}"></script>'
    assert s.count(tag) == 1, url
    s = s.replace(tag, '<script>\n' + open(path).read() + '\n</script>')
lic = ('<!--\n  Shop builder.\n  Includes three.js r128 (MIT License, Copyright 2010-2021 three.js authors) and\n'
       '  jsPDF 2.5.1 (MIT License, Copyright 2010-2021 James Hall, yWorks GmbH and contributors).\n'
       '  Their full license texts are in LICENSES.txt next to this file.\n-->\n')
s = s.replace('<!DOCTYPE html>\n', '<!DOCTYPE html>\n' + lic, 1)
os.makedirs(src('dist'), exist_ok=True)
open(src('dist', 'shop-builder.html'), 'w').write(s)
open(src('dist', 'LICENSES.txt'), 'w').write('three.js r128\n=============\n' + open(os.path.join(NM, 'three/LICENSE')).read()
    + '\n\njsPDF 2.5.1\n===========\n' + open(os.path.join(NM, 'jspdf/LICENSE')).read())
print('built dist/shop-builder.html', len(s), 'bytes')
