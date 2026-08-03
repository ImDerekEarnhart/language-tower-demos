"""Generate methodology.html from the actual sealed ledgers.

The four headline numbers on the landing page were hand-typed once and two of
them were wrong. Numbers that assert auditability must not be produced by hand;
this script reads the ledgers and is the only thing allowed to write them.

Run from the repo root (language-tower/):  python DEMO/gen_methodology.py
"""
import glob
import io
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

ROW = ('    <tr><td>{layer}</td><td>{title}</td><td class="n">{n}</td>'
       '<td class="n p">{p}</td><td class="n r">{r}</td></tr>')

TITLES = {
    "L0": "the machine itself", "L1": "arithmetic", "L2": "memory",
    "L3": "control flow", "L4": "the first words", "L5": "nouns and adjectives",
    "L6": "verbs", "L7": "the definitional core", "L8": "types, parts, causes",
    "L9": "the speakable grammar", "L10": "the definition compiler",
    "L11": "age and function", "L12": "types and tokens",
    "L13": "proper names and reference", "SPACE": "2D space",
    "INVARIANCE": "what it cannot know about itself", "META": "metaphor",
    "META2": "the metaphor family", "IRONY": "sarcasm as involution",
}


def collect():
    layers, P, R = {}, 0, 0
    for f in sorted(glob.glob(os.path.join(ROOT, "*", "THEOREM_STATUS_LEDGER*.json"))):
        layer = os.path.basename(os.path.dirname(f))
        d = json.load(io.open(f, encoding="utf-8"))
        items = d if isinstance(d, list) else next(
            (d[k] for k in ("claims", "theorems", "entries") if k in d), d)
        if isinstance(items, dict):
            items = list(items.values())
        p = sum(1 for c in items if isinstance(c, dict)
                and "PROVED" in str(c.get("status", "")).upper())
        r = sum(1 for c in items if isinstance(c, dict)
                and "RECORD" in str(c.get("status", "")).upper())
        a = layers.setdefault(layer, [0, 0, 0])
        a[0] += len(items); a[1] += p; a[2] += r
        P += p; R += r
    return layers, P, R


def order(k):
    m = re.match(r"L(\d+)$", k)
    return (0, int(m.group(1))) if m else (1, k)


def main():
    layers, P, R = collect()
    releases = len(glob.glob(os.path.join(ROOT, "*", "releases", "*", "")))
    rows = "\n".join(
        ROW.format(layer=k, title=TITLES.get(k, ""), n=v[0], p=v[1], r=v[2])
        for k, v in sorted(layers.items(), key=lambda kv: order(kv[0])))

    html = TEMPLATE.format(rows=rows, P=P, R=R, T=P + R, releases=releases,
                           ledgers=len(layers))
    out = os.path.join(HERE, "methodology.html")
    io.open(out, "w", encoding="utf-8").write(html)
    print(f"wrote {out}\n  releases={releases} proved={P} recorded={R} "
          f"total={P+R} layers={len(layers)}")
    # The landing page must agree with what was just measured.
    idx = os.path.join(HERE, "index.html")
    s = io.open(idx, encoding="utf-8").read()
    for pat, val in ((r'(<b>)\d+(</b><span>sealed releases)', releases),
                     (r'(<b>)\d+(</b><span>proved claims)', P),
                     (r'(<b>)\d+(</b><span>recorded limits)', R)):
        s, n = re.subn(pat, lambda m: m.group(1) + str(val) + m.group(2), s)
        if not n:
            print("  WARNING: landing-page figure not found for", pat)
    io.open(idx, "w", encoding="utf-8").write(s)
    print("  index.html figures synchronised")


TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="What counts as a release, a claim, and a recorded limit in the Language Tower — with the per-layer breakdown behind the headline numbers.">
<title>How the numbers are counted</title>
<style>
  :root{{--paper:#f6f7f5;--panel:#fff;--sunk:#edefed;--ink:#10161a;--soft:#4a565c;
    --faint:#78858b;--rule:#dbe0dd;--proved:#2e7d5b;--rec:#b07d28;
    --serif:'Charter','Bitstream Charter','Iowan Old Style','Palatino Linotype',Palatino,Georgia,serif;
    --mono:'SFMono-Regular','JetBrains Mono','Cascadia Code',Menlo,Consolas,monospace}}
  @media (prefers-color-scheme:dark){{:root{{--paper:#0c1512;--panel:#111e1a;
    --sunk:#0a1210;--ink:#e7ede9;--soft:#9aaba3;--faint:#71827b;--rule:#233129;
    --proved:#5bbd8d;--rec:#d5a34c}}}}
  :root[data-theme="dark"]{{--paper:#0c1512;--panel:#111e1a;--sunk:#0a1210;
    --ink:#e7ede9;--soft:#9aaba3;--faint:#71827b;--rule:#233129;--proved:#5bbd8d;--rec:#d5a34c}}
  :root[data-theme="light"]{{--paper:#f6f7f5;--panel:#fff;--sunk:#edefed;--ink:#10161a;
    --soft:#4a565c;--faint:#78858b;--rule:#dbe0dd;--proved:#2e7d5b;--rec:#b07d28}}
  *{{box-sizing:border-box}}
  body{{margin:0;background:var(--paper);color:var(--ink);font-family:var(--serif);
    font-size:16px;line-height:1.62}}
  .wrap{{max-width:44rem;margin:0 auto;padding:clamp(1.5rem,4vw,3rem) 1.1rem 4rem;
    display:flex;flex-direction:column;gap:1.4rem}}
  .back{{font-family:var(--mono);font-size:.68rem;color:var(--faint);
    text-decoration:none;letter-spacing:.05em}}
  .back:hover{{color:var(--proved)}}
  h1{{margin:.3rem 0 0;font-size:clamp(1.55rem,4.3vw,2.15rem);line-height:1.12;
    font-weight:600;letter-spacing:-.02em;text-wrap:balance}}
  .deck{{margin:0;color:var(--soft);font-size:1.02rem;text-wrap:balance}}
  .card{{background:var(--panel);border:1px solid var(--rule);border-radius:10px;padding:1.05rem}}
  h2{{font-family:var(--mono);font-size:.63rem;letter-spacing:.14em;text-transform:uppercase;
    color:var(--faint);margin:0 0 .8rem;font-weight:600}}
  dl{{margin:0;display:grid;grid-template-columns:9rem 1fr;gap:.7rem 1rem}}
  dt{{font-family:var(--mono);font-size:.76rem;color:var(--proved);font-weight:600}}
  dd{{margin:0;font-size:.94rem;color:var(--soft)}}
  @media (max-width:34rem){{dl{{grid-template-columns:1fr;gap:.2rem}}dd{{margin-bottom:.7rem}}}}
  .scroll{{overflow-x:auto;-webkit-overflow-scrolling:touch}}
  table{{border-collapse:collapse;width:100%;font-size:.88rem;min-width:27rem}}
  th{{font-family:var(--mono);font-size:.58rem;letter-spacing:.1em;text-transform:uppercase;
    color:var(--faint);text-align:left;padding:.4rem .6rem;border-bottom:1px solid var(--rule);font-weight:600}}
  td{{padding:.4rem .6rem;border-bottom:1px solid var(--rule);color:var(--soft)}}
  td:first-child{{font-family:var(--mono);font-size:.8rem;color:var(--ink);font-weight:600}}
  td.n{{text-align:right;font-family:var(--mono);font-variant-numeric:tabular-nums}}
  td.p{{color:var(--proved)}} td.r{{color:var(--rec)}}
  tfoot td{{font-weight:700;color:var(--ink);border-top:2px solid var(--rule);border-bottom:0}}
  p{{margin:0}} .card p + p{{margin-top:.7rem}}
  code{{font-family:var(--mono);font-size:.86em;background:var(--sunk);padding:.1em .35em;border-radius:4px}}
  footer{{font-family:var(--mono);font-size:.65rem;color:var(--faint);line-height:1.8;
    border-top:1px solid var(--rule);padding-top:1rem}}
</style>
</head>
<body>
<div class="wrap">
  <a class="back" href="./">← Language Tower</a>
  <header>
    <h1>How the numbers are counted</h1>
  </header>
  <p class="deck">The landing page shows four figures. Here is what each one
  means and where it comes from, so you can decide whether they are worth
  anything.</p>

  <div class="card">
    <h2>Definitions</h2>
    <dl>
      <dt>release</dt>
      <dd>A sealed, versioned directory. Once sealed its files are frozen and
      hashed; later work supersedes a release rather than editing it.</dd>
      <dt>claim</dt>
      <dd>A statement written down <em>before</em> the verification run, then
      checked by it. Claims are not written after seeing results.</dd>
      <dt>proved</dt>
      <dd>Status <code>PROVED_FINITE</code> — verified by exhausting a finite
      domain, not by sampling it. Finite exhaustion is the only proof standard
      used here, which is exactly why the domains are kept small.</dd>
      <dt>recorded</dt>
      <dd>Status <code>RECORDED</code> — a known limit, a thing the system
      cannot currently do, or a negative result. These are published rather
      than omitted, which is why the count rises over time instead of falling.</dd>
      <dt>open refutation</dt>
      <dd>A claim shown false and not yet resolved. Refuted claims are
      preserved with their counterexample and the specification is corrected;
      the claim is never quietly deleted.</dd>
    </dl>
  </div>

  <div class="card">
    <h2>Per layer, from the ledgers</h2>
    <div class="scroll">
    <table>
      <thead><tr><th>layer</th><th>subject</th><th style="text-align:right">claims</th>
      <th style="text-align:right">proved</th><th style="text-align:right">recorded</th></tr></thead>
      <tbody>
{rows}
      </tbody>
      <tfoot><tr><td>total</td><td>{ledgers} layers</td><td class="n">{T}</td>
      <td class="n">{P}</td><td class="n">{R}</td></tr></tfoot>
    </table>
    </div>
    <p style="margin-top:.9rem;font-size:.88rem">Across {releases} sealed
    releases. Every row is read directly from that layer's status ledger by a
    script; none of these numbers is typed by hand.</p>
  </div>

  <div class="card">
    <h2>Why this page exists</h2>
    <p>The first version of the landing page carried four hand-typed figures.
    Two of them were wrong — the proved and recorded counts were overstated.
    Nobody caught it in review; a reader asked what the numbers meant, and
    checking the question against the ledgers is what exposed the error.</p>
    <p>They are now generated by a script that reads the ledgers and rewrites
    the landing page, so the figures cannot drift from the thing they describe.
    That is a smaller and duller safeguard than the verification system itself,
    and it is the one that was actually missing.</p>
  </div>

  <footer>
    Generated by <code>gen_methodology.py</code> from the sealed status ledgers.
  </footer>
</div>
</body>
</html>
"""

if __name__ == "__main__":
    main()
