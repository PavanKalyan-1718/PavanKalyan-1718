"""Generate original, dependency-free profile cards. STATIC=1 disables motion."""
import os
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]
STYLE = '''text{font-family:Georgia,serif;fill:#edf2ee}.label{font-family:monospace;fill:#cdfc61;font-size:13px}.sub{font-family:monospace;fill:#b8cac4;font-size:14px}.enter{animation:appear .9s ease-out both}@keyframes appear{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:translateY(0)}}@media(prefers-reduced-motion:reduce){.enter{animation:none}}'''

def svg(width, height, title, content):
    style = STYLE if not os.getenv('STATIC') else STYLE + '.enter{animation:none}'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title"><title id="title">{escape(title)}</title><style>{style}</style><rect width="{width}" height="{height}" rx="16" fill="#0d1c23"/><path d="M0 {height-5}H{width}" stroke="#76b900" stroke-width="10"/>{content}</svg>'''

def main():
    target = ROOT / 'cards'
    target.mkdir(exist_ok=True)
    hero = '<g class="enter"><text x="44" y="46" class="label">BACKEND / DATA SYSTEMS / RELIABILITY</text><text x="40" y="122" font-size="64">Pavan Kalyan</text><text x="44" y="165" class="sub">Senior Software Engineer - Backend</text><text x="44" y="211" class="sub">Reliable pipelines. Observable services. Measurable engineering.</text></g>'
    (target / 'hero.svg').write_text(svg(960, 250, 'Pavan Kalyan - Senior Software Engineer, Backend', hero))
    for name, label, title, line1, line2 in [
        ('work', 'DELIVERED WORK', 'Systems in practice', 'Architecture, ownership', 'and delivery case studies'),
        ('pipelines', 'PIPELINE ENGINEERING', 'Trust the data path', 'Airflow quality checks', 'with tests and recovery'),
        ('performance', 'PUBLIC EXPERIMENTS', 'Measure the tradeoff', 'Compression benchmarks', 'and correctness checks')]:
        content = f'<g class="enter"><text x="22" y="38" class="label">{label}</text><text x="22" y="91" font-size="25">{title}</text><text x="22" y="130" class="sub">{line1}</text><text x="22" y="154" class="sub">{line2}</text></g>'
        (target / f'{name}.svg').write_text(svg(310, 190, title, content))

if __name__ == '__main__':
    main()
