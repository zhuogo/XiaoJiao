import unittest
import copy
import struct
import xml.etree.ElementTree as ET
from .app import State, svg
from fastapi.testclient import TestClient
from .app import app, CATALOG

class ApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.c=TestClient(app); cls.state=CATALOG['default_state']
    def test_catalog_counts(self):
        x=self.c.get('/api/catalog').json(); self.assertEqual((len(x['expressions']),len(x['decorations']),len(x['palettes'])),(21,17,8))
    def test_compose_xml(self):
        r=self.c.post('/api/compose',json=self.state); self.assertEqual(r.status_code,200); self.assertIn('xmlns="http://www.w3.org/2000/svg"',r.text)
    def test_all_assets(self):
        for e in CATALOG['expressions']:
            for p in CATALOG['palettes']:
                for d in [None]+CATALOG['decorations']:
                    output=svg(State(expression=e['id'],palette=p,decorations=[] if d is None else [d['id']]))
                    self.assertNotIn('{{',output)
                    self.assertTrue(all(n.tag.startswith('{http://www.w3.org/2000/svg}') for n in ET.fromstring(output).iter()))
    def test_geometry(self):
        root=ET.fromstring(svg(State(**self.state)))
        ns={'s':'http://www.w3.org/2000/svg'}
        group=root.find('s:g',ns)
        self.assertEqual(group.attrib['transform'],'translate(90 90)')
        eyes=[n for n in group.findall('s:rect',ns) if n.get('height')=='130']
        self.assertEqual(len(eyes),2)
        self.assertEqual(len(root.findall('s:defs/s:filter',ns)),2)
    def test_png_sizes(self):
        for n in (240,512,1024):
            r=self.c.post(f'/api/export?format=png&size={n}',json=self.state); self.assertEqual(r.status_code,200); self.assertEqual(r.content[:8],b'\x89PNG\r\n\x1a\n')
            self.assertEqual(struct.unpack('>II',r.content[16:24]),(n,round(n*560/780)))
    def test_invalid(self):
        x=dict(self.state); x['expression']='bad'; self.assertEqual(self.c.post('/api/compose',json=x).status_code,422)
        x=dict(self.state); x['palette']=dict(x['palette']); x['palette']['body']='red'; self.assertEqual(self.c.post('/api/compose',json=x).status_code,422)
    def test_random(self):
        for _ in range(100):
            r=self.c.post('/api/random'); self.assertEqual(r.status_code,200); self.assertEqual(self.c.post('/api/validate',json=r.json()).json()['warnings'],[])
            self.assertLessEqual(len(r.json()['decorations']), 2)

    def test_intentional_occlusion_and_conflicts(self):
        state=copy.deepcopy(self.state)
        state['decorations']=['scene-book','deco-scarf']
        warnings=self.c.post('/api/validate',json=state).json()['warnings']
        self.assertTrue(any('重叠' in w for w in warnings))
        self.assertFalse(any('切角' in w for w in warnings))
    def test_avatar_seeded_svg(self):
        url='/api/avatar/svg?seed=xiaojiao&size=256'
        r=self.c.get(url)
        self.assertEqual(r.status_code,200)
        self.assertTrue(r.headers['content-type'].startswith('image/svg+xml'))
        root=ET.fromstring(r.content)
        self.assertEqual((root.get('width'),root.get('height')),('256','184'))
        self.assertEqual(r.content,self.c.get(url).content)
        self.assertNotEqual(r.content,self.c.get('/api/avatar/svg?seed=another').content)
        self.assertEqual(r.headers['cache-control'],'public, max-age=86400')
        self.assertEqual(r.headers['access-control-allow-origin'],'*')

    def test_avatar_random_and_png(self):
        from unittest.mock import patch
        with patch('backend.app.secrets.token_hex', side_effect=['one', 'two']):
            a=self.c.get('/api/avatar/svg')
            b=self.c.get('/api/avatar/svg')
        self.assertEqual(a.headers['cache-control'],'no-store')
        self.assertNotEqual(a.content,b.content)
        r=self.c.get('/api/avatar/png?seed=??&size=128')
        self.assertEqual(r.status_code,200)
        self.assertEqual(r.headers['content-type'],'image/png')
        self.assertEqual(r.content[:8],b'\x89PNG\r\n\x1a\n')
        self.assertEqual(struct.unpack('>II',r.content[16:24]),(128,92))

    def test_avatar_invalid(self):
        for url in ['/api/avatar/jpeg', '/api/avatar/svg?size=0',
                    '/api/avatar/png?size=1025', '/api/avatar/svg?seed='+'a'*257]:
            self.assertEqual(self.c.get(url).status_code,422)
        self.assertEqual(self.c.get('/api/avatar/svg?seed=').status_code,200)

    def test_attachment_conflict(self):
        state=copy.deepcopy(self.state);state['decorations']=['deco-hat-beanie','deco-hat-cap']
        self.assertEqual(self.c.post('/api/compose',json=state).status_code,422)

    def test_each_decoration_is_usable(self):
        for decoration in CATALOG['decorations']:
            state = copy.deepcopy(self.state)
            state['decorations'] = [decoration['id']]
            result = self.c.post('/api/validate', json=state)
            self.assertEqual(result.status_code, 200)
            self.assertEqual(result.json()['warnings'], [], decoration['id'])

if __name__=='__main__': unittest.main()
