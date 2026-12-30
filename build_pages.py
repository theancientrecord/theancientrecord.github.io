from pathlib import Path
from html import escape
from credit_records import records
from datetime import date
# Generates relative links for root, archive and permanent record pages.
root=Path(__file__).parent
title="The Birth of Jesus: The Christmas Story That Changed History"
def shell(prefix, page_title, desc, body, js=False):
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{escape(desc)}"><meta name="theme-color" content="#102637"><title>{escape(page_title)} | The Ancient Record</title><link rel="icon" href="{prefix}assets/crest.png" type="image/png"><link rel="stylesheet" href="{prefix}assets/style.css"></head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="mast"><div class="wrap"><a class="brand" href="{prefix}index.html"><img src="{prefix}assets/crest.png" alt="" width="50" height="50">The Ancient Record</a><nav aria-label="Main navigation"><a href="{prefix}credits/index.html#archive">Source archive</a><a href="{prefix}credits/index.html#standards">Editorial standards</a></nav></div></header>
{body}
<footer><div class="wrap"><p>© 2026 The Ancient Record · Third-party works retain their respective rights.</p><p><a href="{prefix}credits/index.html#standards">Credits &amp; corrections</a></p></div></footer>
{f'<script src="{prefix}assets/archive.js" defer></script>' if js else ''}
</body></html>'''
def archive_card(prefix, r):
    d = date.fromisoformat(r['date'])
    qualifier = f" · {r['label']}" if r['label'] != 'Published' else ''
    return f'''<article data-record data-platform="{r['platform'].lower()}" data-search="{escape(r['search'],quote=True)}">
<a class="record-card" href="{prefix}credits/{r.get('year','2026')}/{r['id']}/index.html"><div class="record-meta"><span class="platform">{r['platform']}</span><time class="date" datetime="{r['date']}">{d.strftime('%B %d, %Y')}</time></div><div class="record-title"><h3>{escape(r['title'])}</h3><p>{r['id']} · {escape(r['summary'])}{escape(qualifier)}</p></div><span class="arrow" aria-hidden="true">→</span></a></article>'''
def home(prefix):
    body=f'''<main id="main"><section class="hero"><div class="wrap"><p class="tagline">Discovering the ancient world. Uncovering its stories.</p><h1>Sources &amp;<br>Acknowledgments</h1><p>Explore the historical texts, archaeological evidence, image attributions and reconstruction disclosures behind The Ancient Record.</p><div class="gold-line"></div></div></section>
<div class="wrap"><section class="archive" id="archive" aria-labelledby="archive-title"><div class="section-head"><div><h2 id="archive-title">Publication archive</h2><p>Find sources for published stories and authorized advance credit records.</p></div></div>
<form id="filter" class="filter" role="search"><div class="field"><label for="search">Search titles, production IDs or sources</label><input id="search" name="search" type="search" placeholder="e.g. Bethlehem, AR-1225-YT, Gospel of Luke"></div><div class="field"><label for="platform">Platform</label><select id="platform" name="platform"><option value="all">All platforms</option><option value="youtube">YouTube</option><option value="facebook">Facebook</option><option value="instagram">Instagram</option><option value="tiktok">TikTok</option></select></div></form>
<p class="result-count" id="result-count" role="status" aria-live="polite">{len(records)+1} records</p>
{''.join(archive_card(prefix, r) for r in reversed(records[5:]))}
{archive_card(prefix, records[4])}
{archive_card(prefix, records[0])}
{archive_card(prefix, records[1])}
<article data-record data-platform="youtube" data-search="Christmas nativity Bethlehem Luke 2 USCCB biblical history publication AR-1225-YT">
<a class="record-card" href="{prefix}credits/2026/AR-1225-YT/index.html"><div class="record-meta"><span class="platform">YouTube</span><time class="date" datetime="2026-12-25">December 25, 2026</time></div><div class="record-title"><h3>{title}</h3><p>AR-1225-YT · Gospel of Luke · Visual reconstruction disclosure</p></div><span class="arrow" aria-hidden="true">→</span></a></article>
{archive_card(prefix, records[2])}
{archive_card(prefix, records[3])}
<div id="empty" class="empty" hidden><p>No matching records.</p><button type="button" id="clear">Clear filters</button></div><noscript><p>All available source records are listed above; search requires JavaScript.</p></noscript></section>
<section class="policy" id="standards" aria-labelledby="standards-title"><h2 id="standards-title">Editorial standards</h2><div><p>We distinguish documented historical evidence from interpretation. When visual reconstructions are used, we identify them as illustrations rather than authenticated depictions.</p><p>Photo and archival credits identify the creator, source, applicable license and changes where relevant. Each third-party work retains its original rights; a reference on this website does not grant additional permission.</p><p>Records are added when publication credits are verified or an advance source record is explicitly authorized. Advance credit records do not mean a video has been published. Corrections and updated credits are preserved in versioned records. To report an issue, please contact The Ancient Record through the original publication’s platform.</p></div></section></div></main>'''
    return shell(prefix,'Sources & Acknowledgments','Historical references, image credits and provenance for The Ancient Record.',body,True)
def record(prefix,rev=False):
    body=f'''<main id="main"><section class="record-hero"><div class="wrap"><a class="back" href="{prefix}credits/index.html">← Publication archive</a><h1>{title}</h1><div class="meta"><span>YouTube</span><time datetime="2026-12-25">December 25, 2026</time><span>AR-1225-YT</span></div></div></section>
<div class="wrap record"><section><h2>Historical sources</h2><p>The documentary presents the Nativity and the visit of the shepherds as recounted in the Gospel of Luke, rather than as archaeologically verified details of a specific event.</p><div class="source"><a href="https://bible.usccb.org/bible/luke/2" rel="noopener noreferrer">Gospel of Luke, chapter 2, verses 1–20</a><p>Primary textual reference. Read the passage at the United States Conference of Catholic Bishops’ online Bible.</p></div></section>
<section><h2>Visual credits &amp; provenance</h2><p>Original AI-generated historical illustrations produced for The Ancient Record. Production records identify the visuals as original generated scenes rather than third-party archival photographs.</p><p>Digitally cropped and framed for the documentary. Reconstructed settings, clothing and figures are artistic interpretations, not authenticated historical depictions or archaeological evidence.</p></section>
<section><h2>Sound &amp; narration</h2><p>Original generated documentary audio, including synthesized narration, instrumental underscore and environmental sound design. The production record does not identify an imported third-party recording.</p></section>
<section><h2>Record information</h2><p class="note">Public source record revision 1.0 · Publication title and source details reconciled against the December 25 production documentation.</p><p class="note">A direct video link has not yet been catalogued. No claim of endorsement by the linked institution is implied.</p><p class="permalink">{'Permanent revision: 1.0. <a href="../index.html">Current record</a>.' if rev else '<a href="v1-0/index.html">View permanent revision 1.0</a>.'}</p></section></div></main>'''
    return shell(prefix,title,'Sources and visual reconstruction disclosure for The Ancient Record Christmas documentary.',body)
def new_record(prefix, r, rev=False):
    d = date.fromisoformat(r['date'])
    source_cards = ''.join(
        f'<div class="source"><a href="{escape(url,quote=True)}" rel="noopener noreferrer">{escape(name)}</a><p>{escape(note)}</p></div>'
        for name,url,note in r['sources'])
    credit_cards = ''.join(
        f'<div class="source"><a href="{escape(source,quote=True)}" rel="noopener noreferrer">{escape(name)}</a><p>{escape(creator)} · <a href="{escape(license_url,quote=True)}" rel="noopener noreferrer">{escape(license)}</a></p><p>{escape(note)}</p></div>'
        for name,creator,license,license_url,source,note in r['credits'])
    if r['id']=='AR-1229-YT':
        credit_cards = credit_cards.replace('Alena Belova / Exhibo (https://exhibo.art)','Alena Belova / <a href="https://exhibo.art" rel="noopener noreferrer">Exhibo</a>')
    meta = f'{d.strftime("%B %d, %Y")} · {r["label"]}'
    body=f'''<main id="main"><section class="record-hero"><div class="wrap"><a class="back" href="{prefix}credits/index.html">← Publication archive</a><h1>{escape(r['title'])}</h1><div class="meta"><span>{r['platform']}</span><time datetime="{r['date']}">{escape(meta)}</time><span>{r['id']}</span></div></div></section>
<div class="wrap record"><section><h2>Historical sources</h2><p>{escape(r['intro'])}</p>{source_cards}</section>
<section><h2>Visual credits &amp; provenance</h2>{credit_cards}<p>{escape(r['visual'])}</p></section>
<section><h2>Sound &amp; narration</h2><p>{escape(r['sound'])}</p></section>
<section><h2>Record information</h2><p class="note">Public source record revision 1.0.</p><p class="note">{escape(r['note'])} No endorsement by the source institutions or creators is implied.</p><p class="permalink">{'Permanent revision: 1.0. <a href="../index.html">Current record</a>.' if rev else '<a href="v1-0/index.html">View permanent revision 1.0</a>.'}</p></section></div></main>'''
    return shell(prefix,r['title'],r['summary'],body)
(root/'index.html').write_text(home(''),encoding='utf-8')
(root/'credits/index.html').write_text(home('../'),encoding='utf-8')
(root/'credits/2026/AR-1225-YT/index.html').write_text(record('../../../'),encoding='utf-8')
(root/'credits/2026/AR-1225-YT/v1-0/index.html').write_text(record('../../../../',True),encoding='utf-8')

for r in records:
    path=root/'credits'/r.get('year','2026')/r['id']
    (path/'v1-0').mkdir(parents=True,exist_ok=True)
    if not (path/'index.html').exists():
        (path/'index.html').write_text(new_record('../../../',r),encoding='utf-8')
    if not (path/'v1-0'/'index.html').exists():
        (path/'v1-0'/'index.html').write_text(new_record('../../../../',r,True),encoding='utf-8')
