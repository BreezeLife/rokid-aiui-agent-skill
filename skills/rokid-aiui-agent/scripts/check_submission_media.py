#!/usr/bin/env python3
"""Inspect selected submission exports; this is not a release or authenticity audit.

Requires Python 3 and ffprobe. Reads only immediate exports, prints a report, and
never captures, renders, changes files, or submits to AIUI Studio.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import shutil
import subprocess


PROBE_TIMEOUT = 30
EXTENSIONS = {'.jpg': 'image', '.jpeg': 'image', '.png': 'image', '.mp4': 'video'}


def diagnostic(report, severity, code, message, file=None):
    item = {'severity': severity, 'code': code, 'message': message}
    if file is not None:
        item['file'] = file
    report['diagnostics'].append(item)


def finish(report):
    severities = {item['severity'] for item in report['diagnostics']}
    status, code = ('FAIL', 1) if 'ERROR' in severities else (
        ('BLOCKED', 2) if 'BLOCKED' in severities else ('PASS', 0))
    report['status'] = status
    return report, code


def run_probe(argv):
    return subprocess.run(argv, capture_output=True, text=True,
                          encoding='utf-8', errors='replace', timeout=PROBE_TIMEOUT)


def positive_number(value):
    if isinstance(value, bool) or not isinstance(value, (str, int, float)):
        return None
    try:
        number = float(value)
    except (ValueError, OverflowError):
        return None
    return number if math.isfinite(number) and number > 0 else None


def inspect_file(path, executable, report):
    item = {'path': path.name, 'kind': EXTENSIONS[path.suffix.lower()]}
    report['files'].append(item)
    try:
        digest = hashlib.sha256()
        with path.open('rb') as stream:
            header = stream.read(32)
            digest.update(header)
            for chunk in iter(lambda: stream.read(1024 * 1024), b''):
                digest.update(chunk)
        item.update(bytes=path.stat().st_size, sha256=digest.hexdigest())
    except OSError as error:
        diagnostic(report, 'ERROR', 'FILE_UNREADABLE', str(error), path.name)
        return

    suffix = path.suffix.lower()
    signature_ok = (
        header.startswith(b'\x89PNG\r\n\x1a\n') if suffix == '.png' else
        header.startswith(b'\xff\xd8\xff') if suffix in ('.jpg', '.jpeg') else
        len(header) >= 12 and header[4:8] == b'ftyp'
    )
    if not signature_ok:
        diagnostic(report, 'ERROR', 'FORMAT_MISMATCH',
                   'File signature does not match the selected JPG/PNG/MP4 extension.', path.name)
        return
    if item['bytes'] > 50_000_000:
        diagnostic(report, 'WARNING', 'SIZE_RECOMMENDATION',
                   'Prefer no more than 50 MB per file; confirm the current portal limit.', path.name)

    argv = [executable, '-v', 'error', '-protocol_whitelist', 'file,pipe',
            '-show_entries', 'stream=codec_type,codec_name,width,height,duration:'
            'stream_disposition=attached_pic:format=format_name,duration:format_tags=major_brand',
            '-of', 'json', str(path.resolve())]
    try:
        result = run_probe(argv)
    except (OSError, subprocess.TimeoutExpired) as error:
        diagnostic(report, 'BLOCKED', 'FFPROBE_UNAVAILABLE',
                   'Media inspection could not complete: ' + str(error), path.name)
        return
    if result.returncode or result.stderr.strip():
        diagnostic(report, 'ERROR', 'MEDIA_UNREADABLE',
                   'ffprobe could not read this media without errors.', path.name)
        return
    try:
        metadata = json.loads(result.stdout)
    except (ValueError, TypeError):
        metadata = None
    if not isinstance(metadata, dict) or not isinstance(metadata.get('streams'), list):
        diagnostic(report, 'ERROR', 'PROBE_METADATA', 'Invalid ffprobe metadata.', path.name)
        return
    video_streams = [stream for stream in metadata['streams']
                     if isinstance(stream, dict) and stream.get('codec_type') == 'video']
    if item['kind'] == 'video':
        # ffprobe labels an audio file's cover art as a video stream too.
        for stream in video_streams:
            disposition = stream.get('disposition')
            attached = disposition.get('attached_pic') if isinstance(disposition, dict) else None
            if type(attached) is not int or attached not in (0, 1):
                diagnostic(report, 'ERROR', 'PROBE_METADATA',
                           'Cannot determine whether the visual stream is attached cover art.', path.name)
                return
        video_streams = [stream for stream in video_streams if stream['disposition']['attached_pic'] == 0]
    if len(video_streams) != 1:
        diagnostic(report, 'ERROR', 'VISUAL_STREAM',
                   'Expected exactly one readable image/video stream; attached cover art is not a video.', path.name)
        return
    stream = video_streams[0]
    width, height = stream.get('width'), stream.get('height')
    if type(width) is not int or type(height) is not int or width <= 0 or height <= 0:
        diagnostic(report, 'ERROR', 'MEDIA_DIMENSIONS', 'Missing or invalid dimensions.', path.name)
        return
    codec = stream.get('codec_name')
    if not isinstance(codec, str) or not codec:
        diagnostic(report, 'ERROR', 'PROBE_METADATA', 'Missing or invalid visual codec.', path.name)
        return
    item.update(width=width, height=height, codec=codec)
    if width != height:
        diagnostic(report, 'WARNING', 'ASPECT_RECOMMENDATION',
                   'A square presentation is recommended; preserve the original UI aspect ratio.', path.name)

    if item['kind'] == 'image':
        expected = 'png' if suffix == '.png' else 'mjpeg'
        if stream.get('codec_name') != expected:
            diagnostic(report, 'ERROR', 'FORMAT_MISMATCH',
                       'Inspected image codec does not match its extension.', path.name)
        return

    info = metadata.get('format')
    if not isinstance(info, dict):
        info = {}
    format_name = info.get('format_name')
    tags = info.get('tags')
    brand = tags.get('major_brand', '') if isinstance(tags, dict) else ''
    if (not isinstance(format_name, str) or 'mp4' not in format_name.split(',')
            or not isinstance(brand, str) or brand.strip() == 'qt'
            or brand.startswith(('3gp', '3g2'))):
        diagnostic(report, 'ERROR', 'FORMAT_MISMATCH',
                   'Expected an MP4 video, not a renamed container or audio-only file.', path.name)
    values = [info.get('duration')]
    if stream.get('duration') not in (None, 'N/A'):
        values.append(stream['duration'])
    durations = [positive_number(value) for value in values]
    if any(value is None for value in durations) or max(durations) > 60:
        diagnostic(report, 'ERROR', 'VIDEO_DURATION',
                   'Video duration must be finite, positive and no more than 60 seconds.', path.name)
        return
    duration = max(durations)
    item['durationSeconds'] = duration
    if duration < 15 or duration > 45:
        diagnostic(report, 'WARNING', 'DURATION_RECOMMENDATION',
                   'Prefer a 15–45 second video showing one or two complete workflows.', path.name)


def check_directory(directory, ffprobe='ffprobe'):
    directory = Path(directory).expanduser()
    report = {
        'schemaVersion': 1, 'scope': 'submission-media-technical',
        'releaseReady': False, 'platformSubmission': 'NOT_PERFORMED',
        'directory': str(directory.absolute()),
        'ffprobe': {'executable': ffprobe, 'version': None},
        'files': [], 'diagnostics': [],
        'limitations': 'Checks file structure and metadata only. Visual quality, authenticity, '
                       'capture provenance, full playback, current portal acceptance and '
                       'Studio/device behavior require separate review.',
    }
    try:
        if directory.is_symlink() or not directory.is_dir():
            raise ValueError('Use an existing export directory, not a file or symlink.')
        paths = sorted(directory.iterdir(), key=lambda p: p.name)
    except (OSError, ValueError) as error:
        diagnostic(report, 'ERROR', 'EXPORT_DIRECTORY', str(error))
        return finish(report)
    if not 3 <= len(paths) <= 5:
        diagnostic(report, 'ERROR', 'FILE_COUNT', 'Select 3–5 preview files in the export directory.')
    selected = []
    for path in paths:
        if path.is_symlink() or not path.is_file():
            diagnostic(report, 'ERROR', 'EXPORT_ENTRY',
                       'Exports must be regular files, with no symlinks or subdirectories.', path.name)
        elif path.suffix.lower() not in EXTENSIONS:
            diagnostic(report, 'ERROR', 'EXPORT_FORMAT', 'Only JPG, PNG and MP4 exports are supported.', path.name)
        else:
            selected.append(path)
    kinds = {EXTENSIONS[p.suffix.lower()] for p in selected}
    if 'image' not in kinds:
        diagnostic(report, 'ERROR', 'IMAGE_REQUIRED', 'Include at least one JPG or PNG image.')
    if 'video' not in kinds:
        diagnostic(report, 'ERROR', 'VIDEO_REQUIRED', 'Include at least one MP4 video.')

    executable = shutil.which(ffprobe)
    try:
        if not executable:
            raise OSError('ffprobe is missing or not executable; install FFmpeg or use --ffprobe.')
        version = run_probe([executable, '-version'])
        if version.returncode or not version.stdout.startswith('ffprobe version '):
            raise OSError('The selected executable did not identify itself as ffprobe.')
        report['ffprobe'] = {'executable': executable, 'version': version.stdout.splitlines()[0]}
    except (OSError, subprocess.TimeoutExpired) as error:
        diagnostic(report, 'BLOCKED', 'FFPROBE_UNAVAILABLE', str(error))
        return finish(report)
    for path in selected:
        inspect_file(path, executable, report)
    return finish(report)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('exports_dir', type=Path, help='Directory containing only 3–5 selected preview files.')
    parser.add_argument('--ffprobe', default='ffprobe', help='ffprobe executable name or path.')
    parser.add_argument('--json', action='store_true', help='Print the technical report as JSON.')
    args = parser.parse_args()
    report, code = check_directory(args.exports_dir, args.ffprobe)
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False))
    else:
        print(f"{report['status']}: submission media technical checks only (exit {code}).")
        for item in report['diagnostics']:
            location = f" [{item['file']}]" if 'file' in item else ''
            print(f"{item['severity']} {item['code']}{location}: {item['message']}")
        print(report['limitations'])
    return code


if __name__ == '__main__':
    raise SystemExit(main())
