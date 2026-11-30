"""Compile the DCS course package and check against the earlier review banks."""
from pathlib import Path
import subprocess
import sys

from build_ahr_source import PRIOR

ROOT = Path(__file__).resolve().parents[1]
BATCH = 'production_courseware/phase_thirty/dcs_batch_01'
RECENT = ['phase_twenty_one/ahr_batch_01', 'phase_twenty_two/vts_batch_01',
          'phase_twenty_three/yde_batch_01', 'phase_twenty_four/adi_batch_01', 'phase_twenty_five/gps_batch_01', 'phase_twenty_six/sus_batch_01', 'phase_twenty_seven/sdg_batch_01', 'phase_twenty_eight/snc_batch_01', 'phase_twenty_nine/spia_batch_01']


def main():
    args = [sys.executable, 'scripts/build_course_review_batch.py',
            '--authoring', f'{BATCH}/authoring.py', '--output', BATCH]
    for batch in [*PRIOR, *RECENT]:
        args.extend(['--previous-package', f'production_courseware/{batch}/review_package.json'])
    subprocess.run(args, cwd=ROOT, check=True)


if __name__ == '__main__':
    main()
