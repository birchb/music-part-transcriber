"""Synthetic end-to-end check; never certifies source music accuracy."""
from pathlib import Path
from fractions import Fraction
from xml.etree import ElementTree as E
import os, shutil, subprocess, sys, tempfile
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'vendor'))
from ly_to_musicxml.converter import convert_file
from ly_to_musicxml.lilypond import extract_lily_xml, resolve_lilypond_binary
from verify_xml import verify

def events(node, grace=False):
    if node is None or node.get('name')=='InitialContextMusic':return []
    if node.get('name')=='GraceMusic':
        clone=next((n for n in node.iter('music') if n.get('name')=='InitialContextMusic'),None)
        if clone is not None:return events(clone.find('element/music'),True)
    name=node.get('name');grace=grace or name=='GraceMusic'
    if name=='UnfoldedRepeatedMusic':
        return events(node.find('element/music'),grace)*int(node.findtext("property[@name='repeat-count']/number"))
    if name in ('NoteEvent','RestEvent'):
        pitch=node.find('pitch');moment=node.find("property[@name='length']/moment")
        p=None if pitch is None else ('CDEFGAB'[int(pitch.get('notename'))],Fraction(pitch.get('alteration','0'))*2,int(pitch.get('octave'))+4)
        d=Fraction() if grace else Fraction(int(moment.get('main-numer')),int(moment.get('main-denom')))
        return [(p,d,grace)]
    result=events(node.find('element/music'),grace)
    for child in node.findall('elements/music'):result+=events(child,grace)
    return result

def importer_command(binary):
    # Prefer tools shipped with the selected compiler, keeping its resources paired.
    for name in ('musicxml2ly', 'musicxml2ly.exe'):
        candidate=binary.parent/name
        if candidate.is_file(): return [str(candidate)]
    script=binary.parent/'musicxml2ly.py'
    bundled_python=binary.parent/'python.exe'
    if script.is_file() and bundled_python.is_file():
        return [str(bundled_python),str(script)]
    fallback=shutil.which('musicxml2ly')
    if fallback: return [fallback]
    raise RuntimeError('musicxml2ly unavailable for round-trip test')

def main():
    binary=resolve_lilypond_binary()
    with tempfile.TemporaryDirectory(prefix='music skill spaces ') as tmp:
        d=Path(tmp);source=d/'test part.ly';shutil.copyfile(ROOT/'examples/fixture.ly',source)
        subprocess.run([str(binary),'-o',str(d/'source'),str(source)],check=True,capture_output=True)
        result=convert_file(source,output_path=d/'part.musicxml',lilypond_bin=binary)
        if result.warnings: raise AssertionError(result.warnings)
        xml=d/'part.musicxml';report=verify(xml,24);root=E.parse(xml).getroot()
        expected=events(E.fromstring(extract_lily_xml(source,binary).lily_xml_text).find('book/score/music'))
        actual=[]
        for bar in root.findall('part/measure'):
            # Division value remains in effect across bars.
            if bar.find('attributes/divisions') is not None: active_div=int(bar.findtext('attributes/divisions'))
            for n in bar.findall('note'):
                p=n.find('pitch');pitch=None if p is None else (p.findtext('step'),Fraction(p.findtext('alter','0')),int(p.findtext('octave')))
                g=n.find('grace') is not None
                actual.append((pitch,Fraction() if g else Fraction(int(n.findtext('duration')),active_div*4),g))
        assert actual==expected,(actual,expected)
        assert len(root.findall('.//grace'))==3
        assert root.findtext('.//transpose/chromatic')=='-9'
        assert root.findtext('.//transpose/octave-change')=='-1'
        assert root.findtext('.//rehearsal')=='A'
        assert root.find('.//time-modification') is not None
        assert root.find("part/measure/note[grace]/notations/slur[@type='start']") is not None
        assert root.find('.//accidental') is not None
        assert all(1<=int(s.get('number'))<=16 for s in root.findall('.//slur'))
        assert root.findall('part/measure')[-1].findtext('barline/bar-style')=='light-heavy'
        importer=importer_command(binary)
        subprocess.run([*importer,'-o',str(d/'roundtrip.ly'),str(xml)],check=True,capture_output=True)
        subprocess.run([str(binary),'-o',str(d/'roundtrip'),str(d/'roundtrip.ly')],check=True,capture_output=True)
        print(report);print('Compiler events, markings, space-containing paths, and round-trip compilation: PASS')
if __name__=='__main__':main()
