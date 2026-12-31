from pathlib import Path
from html.parser import HTMLParser
import unittest,xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
class Page(HTMLParser):
 def __init__(self):super().__init__();self.ids=[];self.links=[];self.tags=[];self.attrs=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs);self.tags.append(tag);self.attrs.append((tag,a))
  if 'id' in a:self.ids.append(a['id'])
  if tag=='a':self.links.append(a.get('href',''))
class StaticSite(unittest.TestCase):
 def setUp(self):self.text=(ROOT/'index.html').read_text(encoding='utf-8');self.page=Page();self.page.feed(self.text)
 def test_unique_fragment_targets(self):
  self.assertEqual(len(self.page.ids),len(set(self.page.ids)))
  self.assertTrue(all(x[1:] in self.page.ids for x in self.page.links if x.startswith('#')))
 def test_no_scripts_forms_or_remote_styles(self):
  self.assertFalse(set(self.page.tags)&{'script','iframe','form'})
  self.assertFalse(any(t=='link' and a.get('rel')=='stylesheet' for t,a in self.page.attrs))
 def test_local_assets_exist(self):
  self.assertTrue(any(t=='link' and a.get('href')=='favicon.svg' for t,a in self.page.attrs))
  self.assertEqual(ET.parse(ROOT/'favicon.svg').getroot().tag,'{http://www.w3.org/2000/svg}svg')
 def test_responsive_and_keyboard_structure(self):
  self.assertIn('viewport',self.text);self.assertIn('@media',self.text);self.assertIn('focus-visible',self.text)
  self.assertIn('Skip to research',self.text);self.assertIn('aria-label',self.text)
 def test_identity_and_safe_link_schemes(self):
  self.assertIn('Ahmed Alaqab',self.text)
  self.assertTrue(all(x.startswith(('https://','mailto:','#')) for x in self.page.links))
 def test_four_verified_publication_dois(self):
  dois={x for x in self.page.links if x.startswith('https://doi.org/')}
  self.assertEqual(dois,{'https://doi.org/10.1186/s40360-026-01300-2','https://doi.org/10.1186/s12911-026-03769-7','https://doi.org/10.1186/s12909-026-10145-6','https://doi.org/10.1186/s12872-026-06398-0'})
 def test_research_portfolio_and_privacy(self):
  self.assertEqual(sum(1 for t,a in self.page.attrs if t=='article' and a.get('class')=='project'),7)
  self.assertNotIn('github.com/ahmedalaqab33-source/warfarin-inr-prediction',self.text)
  self.assertIn('Private research materials remain restricted',self.text)
  self.assertNotIn('MIMIC-IV',self.text)
if __name__=='__main__':unittest.main()
