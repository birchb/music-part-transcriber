from copy import deepcopy
from xml.etree import ElementTree as E
import unittest
from test_tools import ROOT
from ly_to_musicxml.musicxml_writer import _normalize_slur_levels

class SlurLevels(unittest.TestCase):
    def tree(self, endpoints):
        root=E.Element('score-partwise');part=E.SubElement(root,'part',id='P1');bar=E.SubElement(part,'measure',number='1')
        for items in endpoints:
            note=E.SubElement(bar,'note');E.SubElement(note,'grace')
            n=E.SubElement(note,'notations')
            for typ,number in items:E.SubElement(n,'slur',type=typ,number=str(number))
        return root
    def test_sequential_ids_reuse_levels_preserve_other_xml(self):
        root=self.tree([[(typ,i)] for i in range(1,45) for typ in ['start','stop']]);old=deepcopy(root)
        _normalize_slur_levels(root)
        self.assertEqual({s.get('number') for s in root.iter('slur')},{'1'})
        for tree in [old,root]:
            for s in tree.iter('slur'):s.attrib.pop('number')
        self.assertEqual(E.tostring(old),E.tostring(root))
    def test_overlaps_continue_and_same_note_release(self):
        root=self.tree([[('start',55)],[('start',99)],[('continue',55)],[('start',123),('stop',99)],[('stop',55)],[('stop',123)]])
        _normalize_slur_levels(root)
        self.assertEqual([s.get('number') for s in root.iter('slur')],['1','2','1','2','2','1','2'])
    def test_invalid_pairing_fails(self):
        for endpoints in [[[('stop',1)]],[[('start',1)]],[[('start',1)],[('start',1)]],[[('continue',1)]]]:
            with self.assertRaises(ValueError):_normalize_slur_levels(self.tree(endpoints))
    def test_more_than_16_overlaps_fails(self):
        with self.assertRaisesRegex(ValueError,'16 overlapping'):
            _normalize_slur_levels(self.tree([[('start',n)] for n in range(17)]))
if __name__=='__main__':unittest.main()
