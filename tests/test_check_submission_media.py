import hashlib
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'skills/rokid-aiui-agent/scripts/check_submission_media.py'
PNG = b'\x89PNG\r\n\x1a\n' + b'test-image'
JPEG = b'\xff\xd8\xff\xe0' + b'test-image'
MP4 = b'\x00\x00\x00\x20ftypisom' + b'\x00' * 20


class SubmissionMediaTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.exports = self.root / 'exports'
        self.exports.mkdir()
        self.probe_data = self.root / 'probe-data.json'
        self.probe_data.write_text('{}')
        self.probe = self.root / 'ffprobe'
        self.probe.write_text(
            '#!' + sys.executable + '\n'
            'import json,sys\nfrom pathlib import Path\n'
            'if "-version" in sys.argv:\n'
            ' print("ffprobe version test-fixture");sys.exit(0)\n'
            'path=Path(sys.argv[-1])\n'
            'data=json.loads((Path(__file__).parent/"probe-data.json").read_text())\n'
            'item=data.get(path.name)\n'
            'if path.name not in data:\n'
            ' codec="h264" if path.suffix.lower()==".mp4" else ("png" if path.suffix.lower()==".png" else "mjpeg")\n'
            ' item={"streams":[{"codec_type":"video","codec_name":codec,"width":480,"height":480,"disposition":{"attached_pic":0}}],"format":{"format_name":"mov,mp4,m4a,3gp,3g2,mj2","duration":"30","tags":{"major_brand":"isom"}}}\n'
            'if isinstance(item,dict) and "exit" in item: sys.exit(item["exit"])\n'
            'if isinstance(item,dict) and not any("stream_disposition=attached_pic" in arg for arg in sys.argv):\n'
            ' for stream in item.get("streams",[]):\n'
            '  if isinstance(stream,dict): stream.pop("disposition",None)\n'
            'print(json.dumps(item))\n'
        )
        self.probe.chmod(0o755)
        (self.exports / '01.png').write_bytes(PNG)
        (self.exports / '02.jpg').write_bytes(JPEG)
        (self.exports / '03.mp4').write_bytes(MP4)

    def run_check(self, *, directory=None, probe=None):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), str(directory or self.exports), '--json',
             '--ffprobe', str(probe or self.probe)], capture_output=True, text=True,
        )
        self.assertTrue(result.stdout.strip(), result.stderr)
        return result.returncode, json.loads(result.stdout)

    def override(self, filename, value):
        data = json.loads(self.probe_data.read_text())
        data[filename] = value
        self.probe_data.write_text(json.dumps(data))

    def media(self, *, duration='30', width=480, height=480, codec='h264'):
        return {'streams': [{'codec_type': 'video', 'codec_name': codec,
                             'width': width, 'height': height,
                             'disposition': {'attached_pic': 0}}],
                'format': {'format_name': 'mov,mp4,m4a,3gp,3g2,mj2',
                           'duration': duration, 'tags': {'major_brand': 'isom'}}}

    def codes(self, report):
        return {item['code'] for item in report['diagnostics']}

    def test_valid_exports_pass_without_mutating_files_or_claiming_release(self):
        before = {p.name: p.read_bytes() for p in self.exports.iterdir()}
        code, report = self.run_check()
        self.assertEqual(0, code, report)
        self.assertEqual('PASS', report['status'])
        self.assertEqual('submission-media-technical', report['scope'])
        self.assertFalse(report['releaseReady'])
        self.assertEqual('NOT_PERFORMED', report['platformSubmission'])
        self.assertEqual('ffprobe version test-fixture', report['ffprobe']['version'])
        self.assertEqual(before, {p.name: p.read_bytes() for p in self.exports.iterdir()})
        self.assertEqual(3, len(report['files']))
        for item in report['files']:
            self.assertEqual(hashlib.sha256(before[item['path']]).hexdigest(), item['sha256'])
            self.assertEqual(len(before[item['path']]), item['bytes'])
            self.assertEqual(480, item['width'])

    def test_count_and_required_media_types_are_hard_limits(self):
        (self.exports / '03.mp4').unlink()
        code, report = self.run_check()
        self.assertEqual(1, code)
        self.assertIn('FILE_COUNT', self.codes(report))
        self.assertIn('VIDEO_REQUIRED', self.codes(report))
        (self.exports / '01.png').unlink()
        (self.exports / '02.jpg').unlink()
        for i in range(6):
            (self.exports / f'{i}.mp4').write_bytes(MP4)
        code, report = self.run_check()
        self.assertEqual(1, code)
        self.assertIn('FILE_COUNT', self.codes(report))
        self.assertIn('IMAGE_REQUIRED', self.codes(report))

    def test_recommendations_warn_without_failing(self):
        self.override('03.mp4', self.media(duration='50', width=1280, height=720))
        code, report = self.run_check()
        self.assertEqual(0, code, report)
        self.assertTrue({'ASPECT_RECOMMENDATION', 'DURATION_RECOMMENDATION'} <= self.codes(report))
        self.assertTrue(all(d['severity'] == 'WARNING' for d in report['diagnostics']))

    def test_large_file_is_warning_not_hard_limit(self):
        with (self.exports / '03.mp4').open('ab') as stream:
            stream.truncate(50_000_001)
        code, report = self.run_check()
        self.assertEqual(0, code, report)
        self.assertIn('SIZE_RECOMMENDATION', self.codes(report))

    def test_duration_rejects_over_limit_nonfinite_zero_and_missing(self):
        for duration in ['60.001', 'NaN', 'Infinity', '0', '-1', None, {}, []]:
            with self.subTest(duration=duration):
                self.override('03.mp4', self.media(duration=duration))
                code, report = self.run_check()
                self.assertEqual(1, code, report)
                self.assertIn('VIDEO_DURATION', self.codes(report))
        self.override('03.mp4', self.media(duration='60'))
        self.assertEqual(0, self.run_check()[0])
        metadata = self.media(duration='30')
        metadata['streams'][0]['duration'] = '61'
        self.override('03.mp4', metadata)
        self.assertEqual(1, self.run_check()[0])

    def test_format_must_match_extension_and_inspected_codec(self):
        (self.exports / '01.png').write_bytes(JPEG)
        code, report = self.run_check()
        self.assertEqual(1, code)
        self.assertIn('FORMAT_MISMATCH', self.codes(report))
        (self.exports / '01.png').write_bytes(PNG)
        self.override('01.png', self.media(codec='mjpeg'))
        self.assertEqual(1, self.run_check()[0])
        self.override('03.mp4', {**self.media(), 'format': {'format_name': 'matroska,webm', 'duration': '30'}})
        self.assertEqual(1, self.run_check()[0])

    def test_renamed_quicktime_and_audio_only_mp4_are_rejected(self):
        item = self.media()
        item['format']['tags']['major_brand'] = 'qt  '
        self.override('03.mp4', item)
        self.assertEqual(1, self.run_check()[0])
        item = self.media()
        item['streams'] = [{'codec_type': 'audio', 'codec_name': 'aac'}]
        self.override('03.mp4', item)
        self.assertEqual(1, self.run_check()[0])

    def test_audio_with_attached_cover_is_not_a_workflow_video(self):
        item = self.media(codec='mjpeg')
        item['format']['tags']['major_brand'] = 'M4A '
        item['streams'][0]['disposition']['attached_pic'] = 1
        item['streams'].append({'codec_type': 'audio', 'codec_name': 'aac'})
        self.override('03.mp4', item)
        code, report = self.run_check()
        self.assertEqual(1, code, report)
        self.assertIn('VISUAL_STREAM', self.codes(report))

    def test_real_video_with_optional_attached_cover_is_valid(self):
        item = self.media()
        cover = self.media(codec='mjpeg')['streams'][0]
        cover['disposition']['attached_pic'] = 1
        item['streams'].append(cover)
        self.override('03.mp4', item)
        code, report = self.run_check()
        self.assertEqual(0, code, report)
        video = next(file for file in report['files'] if file['kind'] == 'video')
        self.assertEqual('h264', video['codec'])

    def test_missing_or_malformed_video_disposition_is_not_silently_accepted(self):
        for disposition in [None, {}, {'attached_pic': '0'}, {'attached_pic': False}, {'attached_pic': 2}]:
            with self.subTest(disposition=disposition):
                item = self.media()
                item['streams'][0]['disposition'] = disposition
                self.override('03.mp4', item)
                self.assertEqual(1, self.run_check()[0])

    def test_corrupt_probe_failure_and_malformed_metadata_fail_cleanly(self):
        for item in [{'exit': 1}, [], None, {'streams': []}, {'streams': [None]},
                     self.media(width='480'), self.media(width=True), self.media(height=0),
                     self.media(codec=float('nan')), self.media(codec=float('inf'))]:
            with self.subTest(item=item):
                self.override('03.mp4', item)
                code, report = self.run_check()
                self.assertEqual(1, code, report)
                self.assertEqual('FAIL', report['status'])

    def test_missing_ffprobe_is_blocked(self):
        code, report = self.run_check(probe=self.root / 'missing-ffprobe')
        self.assertEqual(2, code)
        self.assertEqual('BLOCKED', report['status'])
        self.assertIn('FFPROBE_UNAVAILABLE', self.codes(report))

    def test_invalid_directories_and_extra_entries_fail_cleanly(self):
        for directory in [self.root / 'missing', self.exports / '01.png']:
            code, report = self.run_check(directory=directory)
            self.assertEqual(1, code, report)
        for name in ['notes.txt', 'nested', 'linked.png']:
            p = self.exports / name
            if name == 'nested':
                p.mkdir()
            elif name == 'linked.png':
                p.symlink_to(self.root / 'missing')
            else:
                p.write_text('not a selected export')
            code, report = self.run_check()
            self.assertEqual(1, code, report)
            if p.is_dir():
                p.rmdir()
            else:
                p.unlink()

    def test_probe_timeout_has_bounded_failure(self):
        spec = importlib.util.spec_from_file_location('submission_media_checker', SCRIPT)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        with mock.patch.object(module.subprocess, 'run', side_effect=subprocess.TimeoutExpired('ffprobe', 30)):
            report, code = module.check_directory(self.exports, str(self.probe))
        self.assertEqual(2, code)
        self.assertEqual('BLOCKED', report['status'])


if __name__ == '__main__':
    unittest.main()
