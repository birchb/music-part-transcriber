"""Bounded single-part, sequential monophonic MusicXML validation."""
from fractions import Fraction
from pathlib import Path
import argparse, json
from xml.etree import ElementTree as E

def verify(path, measures=None):
    root=E.parse(path).getroot(); parts=root.findall('part')
    if root.tag != 'score-partwise' or len(parts) != 1:
        raise ValueError('Expected one score-partwise part')
    bars=parts[0].findall('measure'); division=None; meter=None; slurs=set(); ties=set()
    if measures is not None and len(bars) != measures: raise ValueError('Unexpected measure count')
    for bar in bars:
        label=bar.get('number')
        if bar.find('backup') is not None or bar.find('forward') is not None: raise ValueError(f'{label}: non-sequential voice structure')
        attrs=bar.find('attributes')
        if attrs is not None:
            if attrs.find('divisions') is not None: division=int(attrs.findtext('divisions'))
            if attrs.find('time') is not None:
                time=attrs.find('time'); meter=Fraction(sum(map(int,time.findtext('beats').split('+')))*4,int(time.findtext('beat-type')))
        if not division or meter is None: raise ValueError(f'{label}: missing divisions or meter')
        length=Fraction()
        voices=set()
        for note in bar.findall('note'):
            if note.find('chord') is not None: raise ValueError(f'{label}: chords outside validator scope')
            voices.add(note.findtext('voice','1'))
            grace=note.find('grace') is not None
            if not grace:
                if note.find('duration') is None: raise ValueError(f'{label}: missing duration')
                length += Fraction(int(note.findtext('duration')),division)
            pitch=note.find('pitch')
            key=None if pitch is None else tuple(pitch.findtext(k,'0') for k in ['step','alter','octave'])
            for tie in note.findall('tie'):
                if tie.get('type')=='stop':
                    if key not in ties: raise ValueError(f'{label}: orphan tie stop')
                    ties.remove(key)
            for tie in note.findall('tie'):
                if tie.get('type')=='start':
                    if key is None or key in ties: raise ValueError(f'{label}: invalid tie start')
                    ties.add(key)
            for slur in note.findall('notations/slur'):
                k=slur.get('number','1'); typ=slur.get('type')
                if not k.isdigit() or not 1<=int(k)<=16: raise ValueError(f'{label}: slur level outside 1..16')
                if typ=='stop':
                    if k not in slurs: raise ValueError(f'{label}: orphan slur stop')
                    slurs.remove(k)
                elif typ=='start':
                    if k in slurs: raise ValueError(f'{label}: duplicate slur start')
                    slurs.add(k)
        if len(voices)>1: raise ValueError(f'{label}: multiple voices outside validator scope')
        pickup=bar.get('implicit')=='yes'
        if length != meter and not (pickup and 0 < length <= meter):
            raise ValueError(f'{label}: duration {length}, expected {meter} quarter units')
    if ties or slurs: raise ValueError('Unclosed ties or slurs')
    return {'measures':len(bars),'mechanical_checks':'pass','source_fidelity':'requires visual proof'}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('xml',type=Path);p.add_argument('--measures',type=int);a=p.parse_args()
    print(json.dumps(verify(a.xml,a.measures),indent=2))
