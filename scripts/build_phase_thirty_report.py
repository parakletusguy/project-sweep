"""Build the one-page DCS report and hash-verified learning materials ZIP."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
from xml.sax.saxutils import escape
from zipfile import ZIP_DEFLATED, ZipFile

from pypdf import PdfReader
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, SimpleDocTemplate


ROOT = Path(__file__).resolve().parents[1]
PHASE = ROOT / 'production_courseware/phase_thirty'
MEDIA = PHASE / 'dcs_media_01'


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def package_materials(manifest):
    expected = {row['path']: row['sha256'] for row in manifest}
    assert len(manifest) == len(expected) == 24
    output = ROOT.parent / 'output/academy_phase_thirty'
    output.mkdir(parents=True, exist_ok=True)
    path = output / 'SWEEP_DCS_Phase_30_Learning_Materials.zip'
    staged = path.with_suffix('.tmp')
    with ZipFile(staged, 'w', ZIP_DEFLATED) as bundle:
        for name, checksum in expected.items():
            data = (MEDIA / name).read_bytes()
            assert sha256(data).hexdigest() == checksum
            bundle.writestr(name, data)
        bundle.write(MEDIA / 'README.md', 'README.md')
    with ZipFile(staged) as bundle:
        assert len(bundle.namelist()) == 25 and bundle.testzip() is None
        assert set(bundle.namelist()) == expected.keys() | {'README.md'}
        for name, checksum in expected.items():
            assert sha256(bundle.read(name)).hexdigest() == checksum
    staged.replace(path)
    return path


def report(summary, courses, regular, bold):
    assert len(courses) == 6
    pdfmetrics.registerFont(TTFont('ReportSans', regular))
    pdfmetrics.registerFont(TTFont('ReportSans-Bold', bold))
    pdfmetrics.registerFontFamily('ReportSans', normal='ReportSans', bold='ReportSans-Bold')
    ink = colors.HexColor('#0B2C7A')
    title = ParagraphStyle('Title', fontName='ReportSans-Bold', fontSize=24, leading=29,
                           textColor=ink, spaceAfter=9)
    body = ParagraphStyle('Body', fontName='ReportSans', fontSize=12, leading=16, spaceAfter=11)
    byline = ParagraphStyle('Byline', parent=body, textColor=colors.HexColor('#35506C'), spaceAfter=17)
    heading = ParagraphStyle('Heading', parent=body, fontName='ReportSans-Bold',
                             textColor=ink, spaceBefore=7, spaceAfter=4, keepWithNext=True)
    row = ParagraphStyle('Course', parent=body, spaceAfter=3)
    ci_status = {
        'not_started_account_billing': 'GitHub Actions could not start because of the account billing lock.',
        'passed': 'GitHub Actions passed.',
        'failed': 'GitHub Actions reported a failure.',
        'pending': 'GitHub Actions was pending at the time of reporting.',
        'unverified': 'GitHub Actions status was unavailable.',
    }[summary['github_ci_status']]
    if summary['live_verified']:
        opening = ('The School of Social Work in Disasters and Conflict published six additions. '
                   'The live baseline confirmed that DCS had no courses or CBT bindings to retain.')
        rollout = summary['live_rollout_plan']
        completion = ''
        if (rollout['verified_addition_titles'] == rollout['additions_planned']
                and rollout['schools_at_target'] == rollout['schools_planned']):
            completion = (f"All {rollout['additions_planned']} planned additions are live across "
                          f"{rollout['schools_planned']} schools. ")
        release = (completion + f"Both academy domains served {summary['active_courses']} active courses. "
                   f"The LMS listed {summary['published_resources']} published resources and all "
                   f"{summary['private_hashes_verified']} new file hashes matched. The build was pushed to main. {ci_status}")
    else:
        opening = ('The School of Social Work in Disasters and Conflict prepared six additions. '
                   'The live baseline confirmed that DCS had no courses or CBT bindings to retain.')
        release = summary['publication_note'] + ' ' + ci_status
    path = PHASE / 'SWEEP_Phase_30_Report_Prof_Mina.pdf'
    staged = path.with_suffix('.tmp')
    doc = SimpleDocTemplate(str(staged), pagesize=A4, leftMargin=46, rightMargin=46,
                            topMargin=38, bottomMargin=39, title='SWEEP Academy DCS Phase 30 Report',
                            author='SWEEP Academy')
    doc.build([
        Paragraph('SWEEP Academy DCS Phase 30', title),
        Paragraph(escape(f"To Prof. Mina Ogbanga, Founder | {summary['report_date']}"), byline),
        Paragraph(opening, body),
        Paragraph('Six new courses', heading),
        *[Paragraph(f"<b>{r['code']}</b>  {escape(r['title'])}", row) for r in courses],
        Paragraph('Learning materials', heading),
        Paragraph('The 18 modules and 90 formative questions draw on displacement, mediation and disaster-recovery standards, '
                  'and open research on recovery in conflict settings, dialogue and psychosocial support. Each course has a 12-point guide, '
                  'a three-page worksheet, an editable PowerPoint and a matching slide PDF.', body),
        Paragraph('Release verification', heading),
        Paragraph(escape(f"{summary['isolated_tests']} isolated Django tests passed. {release}"), body),
        Paragraph('Assessment and recognition', heading),
        Paragraph('The 100-mark ParaLearn draft contains 40 unbound multiple-choice slots, six short answers '
                  'and two essays. Written responses require human marking and independent moderation. '
                  'Course badges require verified course completion. The school certificate also requires all six courses, '
                  'a final exam pass and authorised Founder and Head of Learning signatures. School enrolment, '
                  'assessment activation for DCS and credential issuance remain closed.', body),
    ])
    assert len(PdfReader(staged).pages) == 1
    staged.replace(path)
    return path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--font-regular', required=True)
    parser.add_argument('--font-bold', required=True)
    outputs = parser.add_mutually_exclusive_group()
    outputs.add_argument('--bundle-only', action='store_true')
    outputs.add_argument('--report-only', action='store_true')
    args = parser.parse_args()
    if not args.report_only:
        print(package_materials(read_json(MEDIA / 'upload_manifest.json')))
    if not args.bundle_only:
        print(report(read_json(PHASE / 'build_summary.json'),
                     read_json(PHASE / 'dcs_batch_01/review_package.json')['courses'],
                     args.font_regular, args.font_bold))


if __name__ == '__main__':
    main()
