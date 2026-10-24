from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
import os, sys, unittest
ROOT=Path(__file__).resolve().parents[1]/'skills/music-part-transcriber'
sys.path[:0]=[str(ROOT/'scripts'),str(ROOT/'vendor')]
from verify_xml import verify
from smoke_test import importer_command
from ly_to_musicxml.lilypond import resolve_lilypond_binary, _resolve_xml_export_path, LilyPondError

class PortableChecks(unittest.TestCase):
    def test_binary_and_helper_paths_with_spaces(self):
        with TemporaryDirectory(prefix='music spaces ') as tmp:
            binary=Path(tmp)/'lilypond.exe';binary.touch()
            helper=Path(tmp)/'xml-export.ily';helper.touch()
            with patch.dict(os.environ,{'LY_TO_MUSICXML_LILYPOND_BIN':str(binary),'LY_TO_MUSICXML_XML_EXPORT':str(helper)}):
                self.assertEqual(resolve_lilypond_binary(),binary.resolve())
                self.assertEqual(_resolve_xml_export_path(Path(tmp)),helper.resolve())
    def test_windows_importer_uses_paired_python_without_path_change(self):
        with TemporaryDirectory(prefix='windows tool spaces ') as tmp:
            folder=Path(tmp)
            for name in ('lilypond.exe','python.exe','musicxml2ly.py'):
                (folder/name).touch()
            original=os.environ.get('PATH')
            self.assertEqual(importer_command(folder/'lilypond.exe'),
                             [str(folder/'python.exe'),str(folder/'musicxml2ly.py')])
            self.assertEqual(os.environ.get('PATH'),original)

    def test_missing_explicit_helper_fails(self):
        with patch.dict(os.environ,{'LY_TO_MUSICXML_XML_EXPORT':'does-not-exist.ily'}):
            with self.assertRaises(LilyPondError):_resolve_xml_export_path(Path.cwd())
    def test_validator_rejects_bad_duration_and_polyphony(self):
        template='<score-partwise><part id="p"><measure number="1"><attributes><divisions>1</divisions><time><beats>6</beats><beat-type>8</beat-type></time></attributes>{}</measure></part></score-partwise>'
        with TemporaryDirectory() as tmp:
            path=Path(tmp)/'x.musicxml'
            for body in ['<note><rest/><duration>2</duration></note>','<backup><duration>1</duration></backup><note><rest/><duration>3</duration></note>']:
                path.write_text(template.format(body))
                with self.assertRaises(ValueError):verify(path)
            path.write_text(template.format('<note><rest/><duration>3</duration></note>'))
            self.assertEqual(verify(path,1)['measures'],1)
    def test_orphan_tie_rejected(self):
        with TemporaryDirectory() as tmp:
            path=Path(tmp)/'tie.musicxml'
            path.write_text('<score-partwise><part><measure number="1"><attributes><divisions>1</divisions><time><beats>1</beats><beat-type>4</beat-type></time></attributes><note><pitch><step>C</step><octave>4</octave></pitch><duration>1</duration><tie type="stop"/></note></measure></part></score-partwise>')
            with self.assertRaisesRegex(ValueError,'orphan tie'):verify(path)
if __name__=='__main__':unittest.main()
