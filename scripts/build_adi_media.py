"""Build ADI learner guides, worksheets, editable slides and matching PDFs."""

import argparse
import os
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
RELEASE = 'production_courseware/phase_twenty_four/adi_media_01'
PACKAGE = 'production_courseware/phase_twenty_four/adi_batch_01/review_package.json'
INTRO = 'Use the source notes to verify accessibility obligations, appraise research and apply care and safeguarding guidance within local roles.'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--font-regular', required=True)
    parser.add_argument('--font-bold', required=True)
    parser.add_argument('--node', required=True)
    parser.add_argument('--node-modules', required=True)
    parser.add_argument('--presentation-skill', required=True)
    parser.add_argument('--runtime-python', required=True)
    parser.add_argument('--soffice', required=True)
    parser.add_argument('--pdftoppm', required=True)
    args = parser.parse_args()
    media = ROOT / RELEASE
    if any((media / 'pptx').glob('*.pptx')) or any((media / '.deck-build').glob('*-validation.json')):
        parser.error('Archive existing ADI output before rebuilding. Final decks and validation receipts are immutable.')

    env = dict(
        os.environ, CODEX_PRESENTATIONS_SKILL_DIR=args.presentation_skill,
        CODEX_RUNTIME_NODE_MODULES=args.node_modules, CODEX_RUNTIME_PYTHON=args.runtime_python,
        SWEEP_MATERIAL_RELEASE='approved',
    )
    commands = [
        [sys.executable, 'scripts/build_fsw_media_pdfs.py', '--release', RELEASE, '--package', PACKAGE,
         '--font-regular', args.font_regular, '--font-bold', args.font_bold, '--reference-intro', INTRO,
         '--approved-materials'],
        [args.node, 'scripts/build_fsw_media_decks.mjs', RELEASE, '', PACKAGE],
        [sys.executable, 'scripts/render_fsw_media.py', '--release', RELEASE, '--soffice', args.soffice,
         '--pdftoppm', args.pdftoppm, '--conversion-timeout', '360'],
        [sys.executable, 'scripts/build_fsw_media_manifest.py', '--release', RELEASE, '--package', PACKAGE,
         '--approved-materials'],
        [sys.executable, 'scripts/build_courseware_contact_sheets.py', '--release', RELEASE],
    ]
    for command in commands:
        subprocess.run(command, cwd=ROOT, env=env, check=True)


if __name__ == '__main__':
    main()
