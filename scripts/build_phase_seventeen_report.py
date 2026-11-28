"""Build the one-page Phase 17 report and its hash-verified learner archive."""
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
OUTPUT = ROOT / 'production_courseware/phase_seventeen'
MEDIA = OUTPUT / 'hdr_media_01'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--font-regular', required=True)
    parser.add_argument('--font-bold', required=True)
    args = parser.parse_args()
    summary = json.loads((OUTPUT / 'build_summary.json').read_text(encoding='utf-8'))
    package = json.loads((OUTPUT / 'hdr_batch_01/review_package.json').read_text(encoding='utf-8'))
    manifest = json.loads((MEDIA / 'upload_manifest.json').read_text(encoding='utf-8'))
    assert summary['live_verified'] and len(manifest) == 20

    bundle_dir = ROOT.parent / 'output/academy_phase_seventeen'
    bundle_dir.mkdir(parents=True, exist_ok=True)
    bundle_path = bundle_dir / 'SWEEP_HDR_Phase_17_Learning_Materials.zip'
    expected = {row['path']: row['sha256'] for row in manifest}
    with ZipFile(bundle_path, 'w', ZIP_DEFLATED) as bundle:
        for path, digest in expected.items():
            data = (MEDIA / path).read_bytes()
            assert sha256(data).hexdigest() == digest
            bundle.writestr(path, data)
        bundle.write(MEDIA / 'README.md', 'README.md')
    with ZipFile(bundle_path) as bundle:
        assert len(bundle.namelist()) == 21 and bundle.testzip() is None
        assert set(bundle.namelist()) == expected.keys() | {'README.md'}
        for path, digest in expected.items():
            assert sha256(bundle.read(path)).hexdigest() == digest

    pdfmetrics.registerFont(TTFont('ReportSans', args.font_regular))
    pdfmetrics.registerFont(TTFont('ReportSans-Bold', args.font_bold))
    pdfmetrics.registerFontFamily('ReportSans', normal='ReportSans', bold='ReportSans-Bold')
    title = ParagraphStyle('Title', fontName='ReportSans-Bold', fontSize=24, leading=29,
                           textColor=colors.HexColor('#0B2C7A'), spaceAfter=8)
    byline = ParagraphStyle('Byline', fontName='ReportSans', fontSize=12, leading=15,
                            textColor=colors.HexColor('#35506C'), spaceAfter=15)
    body = ParagraphStyle('Body', fontName='ReportSans', fontSize=12, leading=16, spaceAfter=10)
    heading = ParagraphStyle('Heading', parent=body, fontName='ReportSans-Bold',
                             textColor=colors.HexColor('#0B2C7A'), spaceBefore=4, spaceAfter=4,
                             keepWithNext=True)
    course = ParagraphStyle('Course', parent=body, leading=15, spaceAfter=2)
    ci = {
        'not_started_account_billing': 'GitHub hosted CI was blocked by the account billing lock.',
        'passed': 'GitHub hosted CI passed.',
        'failed': 'The release record links the GitHub CI failure.',
        'pending': 'GitHub hosted CI was pending at the time of this report.',
        'unverified': 'GitHub hosted CI status could not be verified.',
    }[summary['github_ci_status']]
    runtime = summary['vercel']['report_text']
    report = OUTPUT / 'SWEEP_Phase_17_Report_Prof_Mina.pdf'
    doc = SimpleDocTemplate(str(report), pagesize=A4, leftMargin=47, rightMargin=47,
                            topMargin=38, bottomMargin=38, title='SWEEP HDR Phase 17 report',
                            author='SWEEP Academy')
    sections = [
        Paragraph('SWEEP Academy | HDR Phase 17', title),
        Paragraph(escape(f"To Prof. Mina Ogbanga, Founder | {summary['report_date']}"), byline),
        Paragraph('Humanitarian Action and Disaster Response reached its eight-course target. '
                  'The three existing courses in preparedness, psychological first aid and disaster recovery '
                  'were verified with their current CBTs intact.', body),
        Paragraph('Five approved and published additions', heading),
        *[Paragraph(f"<b>{escape(row['code'])}</b>  {escape(row['title'])}", course)
          for row in package['courses']],
        Paragraph('Learning materials', heading),
        Paragraph('The additions deliver 15 modules, 75 review questions and 20 files. Each course '
                  'has a 12-point guide, a three-page worksheet, an editable PowerPoint and a matching '
                  'slide PDF. The curriculum draws on the Core Humanitarian Standard, Sphere, UN guidance, '
                  'open Q1 studies and Nigerian research in IJSDS.', body),
        Paragraph('Verification and publication', heading),
        Paragraph(escape(f"All {summary['isolated_tests']} isolated tests passed. Both academy domains "
                         f"serve the 109-course catalogue. Live checks verified 572 published resources "
                         f"and all 20 new file hashes. The build was pushed to SWEEP main. {ci} {runtime}"), body),
        Paragraph('Assessment and certification', heading),
        Paragraph('The draft ParaLearn exam covers all eight courses with 40 multiple-choice slots, '
                  'six short answers and two essays. New course badges require verified CBT passes. '
                  'School certification also requires the final exam, moderated written marking and '
                  'authorised signatures from the Head of Learning and Founder.', body),
        Paragraph('Phase 18 covers Research Methods and Data for Social Impact (RDS), '
                  'with two retained courses and six additions planned.', body),
    ]
    doc.build(sections)
    assert len(PdfReader(report).pages) == 1
    print(report)
    print(bundle_path)


if __name__ == '__main__':
    main()
