import re
AMAZON = "https://www.amazon.com/Future-Kids-Color-World-Tomorrow/dp/B0HQ4GHS59"
INSTA = "https://www.instagram.com/thelittlebookhouse.co"
EMAIL = "contact@nayonika.co"
MARK = re.sub(r'role="img" aria-label="[^"]*"', 'aria-hidden="true"', open('img/logo.svg').read().strip())
MARK = MARK.replace('width="100%" height="100%"', 'width="100%" height="100%" focusable="false"')

def head(title, desc, search):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{search}">
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="img/share.jpg">
<link rel="icon" href="img/logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Nunito:wght@500;600;700;800&family=Baloo+2:wght@600;700&display=swap" rel="stylesheet">
<style>
[hidden]{{display:none!important}}
/* VOICE: warm, playful, trustworthy children's bookshop for Indian families
   IDEA: a little house full of books; each section is a room you walk through
   PICTURE: the real Future Kids cover and pages; real verse artwork for upcoming books
   COLOUR and TYPE: cream ground, navy ink, coral action, sunny yellow; Fredoka headings, Nunito body
   LAYOUT: sticky top bar, full-width bands, cards that wrap to one column on phones */
:root{{color-scheme:light;--bg:#FFF7EA;--alt:#FDEEDB;--ink:#1D2B64;--soft:#4A5170;--coral:#C8452A;--sun:#FFC23D;--teal:#1B8A7E;--purple:#6A4BD8;--line:#EADCC6;--white:#fff}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 'Nunito',system-ui,sans-serif;overflow-x:clip}}
h1,h2,h3{{font-family:'Fredoka',system-ui,sans-serif;line-height:1.08;margin:0;text-wrap:balance}}
h1{{font-size:clamp(2.4rem,5.6vw,4.4rem)}}h2{{font-size:clamp(2rem,3.8vw,3rem)}}h3{{font-size:1.45rem}}
p{{margin:0}}a{{color:var(--ink)}}a:hover{{color:var(--coral)}}
img{{max-width:100%;height:auto;display:block}}
.wrap{{max-width:1200px;margin:0 auto}}.band{{padding:clamp(56px,7vw,96px) max(5vw,18px)}}
.btn{{display:inline-flex;align-items:center;gap:10px;min-height:48px;padding:12px 26px;border-radius:999px;font:600 1.08rem 'Fredoka',sans-serif;text-decoration:none;border:2px solid transparent;cursor:pointer}}
.btn:focus-visible,a:focus-visible,button:focus-visible{{outline:3px solid var(--sun);outline-offset:3px}}
.primary{{background:var(--coral);color:#fff}}.primary:hover{{background:#A9381F;color:#fff}}
.ghost{{background:#fff;color:var(--ink);border-color:var(--ink)}}.ghost:hover{{background:var(--ink);color:#fff}}
.amazon{{background:#FF9900;color:#111}}.amazon:hover{{background:#E88B00;color:#111}}
.tag{{display:inline-block;font:600 .9rem 'Fredoka',sans-serif;letter-spacing:.04em;padding:6px 16px;border-radius:999px;background:var(--sun);color:var(--ink)}}
.muted{{color:var(--soft)}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}
</style>
</head>
<body>
'''

def nav(active=''):
    links = [('index.html#books','Books'),('index.html#inside','Inside the books'),('index.html#about','About'),('contact.html','Contact')]
    items = ''.join(f'<a href="{h}"{" aria-current=page" if l==active else ""}>{l}</a>' for h,l in links)
    return f'''<style>
.top{{position:sticky;top:0;z-index:10;background:rgba(255,247,234,.96);backdrop-filter:blur(6px);border-bottom:1px solid var(--line)}}
.top .wrap{{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px 20px;padding:10px max(5vw,18px)}}
.brand{{display:flex;align-items:center;gap:10px;text-decoration:none;font:700 1.35rem 'Fredoka',sans-serif;white-space:nowrap}}
.brand span{{color:var(--coral)}}.brand i{{width:46px;height:46px;display:block}}
.links{{display:flex;flex-wrap:wrap;align-items:center;gap:4px 22px;font:500 1.02rem 'Fredoka',sans-serif}}
.links a{{text-decoration:none;padding:8px 0}}.links .btn{{padding:10px 22px;min-height:44px}}
@media(max-width:760px){{.links a:not(.btn){{display:none}}}}
</style>
<header class="top"><div class="wrap">
<a class="brand" href="index.html"><i>{MARK}</i><b><span>The Little</span> Book House</b></a>
<nav class="links" aria-label="Main">{items}<a class="btn primary" href="future-kids.html">Shop</a></nav>
</div></header>
'''

def footer():
    return f'''<style>
.foot{{background:var(--ink);color:#E6E9F8;padding:56px max(5vw,18px) 36px}}
.foot .wrap{{display:flex;flex-wrap:wrap;justify-content:space-between;gap:32px}}
.foot a{{color:#fff;text-decoration:none}}.foot a:hover{{color:var(--sun)}}
.foot .brand{{color:#fff}}.foot .brand span{{color:var(--sun)}}
.fcol{{display:flex;flex-direction:column;gap:8px}}.fcol h3{{font-size:1.05rem;color:var(--sun);margin-bottom:4px}}
.legal{{max-width:1200px;margin:36px auto 0;padding-top:20px;border-top:1px solid rgba(255,255,255,.2);font-size:.95rem;color:#C9D0EE}}
</style>
<footer class="foot"><div class="wrap">
<div class="fcol" style="max-width:340px"><a class="brand" href="index.html"><i>{MARK}</i><b><span>The Little</span> Book House</b></a>
<p>Books to colour, to learn from and to grow with. Made in India for curious kids.</p></div>
<div class="fcol"><h3>Shop</h3><a href="future-kids.html">Future Kids printable PDF</a><a href="{AMAZON}">Future Kids paperback (Amazon)</a><a href="bajrangbalis-lovely-lessons.html">Bajrangbali&rsquo;s Lovely Lessons PDF</a></div>
<div class="fcol"><h3>Help</h3><a href="contact.html">Contact us</a><a href="delivery.html">Delivery policy</a><a href="refunds.html">Refunds &amp; cancellations</a><a href="terms.html">Terms &amp; conditions</a><a href="privacy.html">Privacy policy</a></div>
<div class="fcol"><h3>Follow</h3><a href="{INSTA}">Instagram @thelittlebookhouse.co</a><span>{EMAIL}</span></div>
</div>
<p class="legal">&copy; 2026 Nayonika Nathan. All rights reserved. The Little Book House &middot; thelittlebookhouse.nayonika.co</p>
</footer>
'''

PAYSCRIPT = '''<div class="toast" id="toast" role="status" aria-live="polite" hidden></div>
<div class="ck" id="ck" hidden><div class="ck-box" role="dialog" aria-modal="true" aria-labelledby="ckT">
<button class="ck-x" type="button" aria-label="Close" data-ck-close>&times;</button>
<div id="ckForm"><h3 id="ckT">Get your PDF</h3><p class="ck-p" id="ckP"></p>
<form id="ckF" novalidate>
<label>Your name<input name="name" autocomplete="name" required></label>
<label>Email <small>(we send your download here)</small><input name="email" type="email" autocomplete="email" required></label>
<label>Phone <small>(optional)</small><input name="phone" type="tel" autocomplete="tel" inputmode="tel"></label>
<p class="ck-err" id="ckE" hidden></p>
<button class="btn primary" type="submit" id="ckB">Pay securely</button>
<p class="ck-s">UPI, cards &amp; netbanking via Razorpay. Instant download after payment.</p>
</form></div>
<div id="ckDone" hidden><h3>Thank you! &#127881;</h3><p class="ck-p">Your payment went through. Your PDF is ready:</p>
<a class="btn primary" id="ckDl" href="#">Download your PDF</a>
<p class="ck-s" id="ckMail"></p></div>
</div></div>
<style>.toast{position:fixed;left:50%;bottom:24px;transform:translateX(-50%);max-width:min(520px,92vw);background:var(--ink);color:#fff;padding:14px 20px;border-radius:16px;font-weight:700;box-shadow:0 12px 30px rgba(0,0,0,.25);z-index:40}
.ck{position:fixed;inset:0;background:rgba(29,43,100,.55);display:flex;align-items:center;justify-content:center;padding:18px;z-index:30}
.ck[hidden]{display:none}
.ck-box{position:relative;background:#fff;border-radius:24px;padding:30px 26px 24px;width:min(440px,100%);box-shadow:0 24px 60px rgba(0,0,0,.3)}
.ck-box h3{margin:0 0 6px;font:600 1.6rem 'Fredoka',sans-serif}
.ck-p{color:var(--soft);margin-bottom:16px}
.ck-x{position:absolute;top:10px;right:14px;border:0;background:none;font-size:2rem;line-height:1;cursor:pointer;color:var(--ink)}
.ck-box label{display:block;font-weight:700;margin-bottom:12px}
.ck-box label small{font-weight:400;color:var(--soft)}
.ck-box input{display:block;width:100%;box-sizing:border-box;margin-top:6px;padding:12px 14px;border:2px solid var(--line);border-radius:14px;font:inherit}
.ck-box input:focus{outline:none;border-color:var(--ink)}
.ck-box .btn{width:100%;justify-content:center;margin-top:6px}
.ck-err{color:var(--coral);font-weight:700;margin:4px 0 8px}
.ck-s{font-size:.9rem;color:var(--soft);text-align:center;margin-top:12px}</style>
<script>
{
  const $ = id => document.getElementById(id);
  const toast = $('toast'), ck = $('ck'), form = $('ckF'), err = $('ckE'), btn = $('ckB');
  let current = null;
  function say(msg) { toast.textContent = msg; toast.hidden = false; clearTimeout(toast._t); toast._t = setTimeout(() => toast.hidden = true, 6000); }
  function fail(msg) { err.textContent = msg; err.hidden = false; btn.disabled = false; btn.textContent = 'Pay securely'; }
  function open(b) {
    current = { product: b.dataset.pay, price: b.dataset.price || '', title: b.dataset.title || 'your PDF' };
    $('ckP').textContent = current.title + (current.price ? ' \\u00b7 \\u20b9' + current.price : '');
    $('ckForm').hidden = false; $('ckDone').hidden = true; err.hidden = true; btn.disabled = false; btn.textContent = 'Pay securely';
    ck.hidden = false; setTimeout(() => form.name.focus(), 50);
  }
  function close() { ck.hidden = true; }
  document.querySelectorAll('[data-ck-close]').forEach(x => x.addEventListener('click', close));
  ck.addEventListener('click', e => { if (e.target === ck) close(); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && !ck.hidden) close(); });
  document.querySelectorAll('[data-pay]').forEach(b => b.addEventListener('click', e => { e.preventDefault(); open(b); }));
  function loadRzp() {
    return window.Razorpay ? Promise.resolve() : new Promise((ok, no) => {
      const s = document.createElement('script'); s.src = 'https://checkout.razorpay.com/v1/checkout.js';
      s.onload = ok; s.onerror = no; document.head.appendChild(s);
    });
  }
  form.addEventListener('submit', async e => {
    e.preventDefault(); err.hidden = true;
    const data = { product: current.product, name: form.name.value.trim(), email: form.email.value.trim(), phone: form.phone.value.trim() };
    if (!data.name) return fail('Please enter your name.');
    if (!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(data.email)) return fail('Please enter a valid email, so we can send your PDF.');
    btn.disabled = true; btn.textContent = 'Opening payment\\u2026';
    let o;
    try {
      const r = await fetch('/api/create-order', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(data) });
      o = await r.json();
      if (r.status === 503) { close(); return say('Online checkout opens very soon! Meanwhile, the paperback is on Amazon, or message us on Instagram.'); }
      if (!r.ok) return fail(o.error === 'bad_email' ? 'Please check your email address.' : 'Sorry, something went wrong. Please try again.');
      await loadRzp();
    } catch (_) { return fail('Could not connect. Please check your internet and try again.'); }
    const rzp = new Razorpay({
      key: o.key, order_id: o.orderId, amount: o.amount, currency: 'INR',
      name: 'The Little Book House', description: o.name,
      image: location.origin + '/img/logo.svg', prefill: o.prefill, theme: { color: '#1D2B64' },
      modal: { ondismiss: () => { btn.disabled = false; btn.textContent = 'Pay securely'; } },
      handler: async resp => {
        btn.textContent = 'Getting your PDF\\u2026';
        try {
          const r = await fetch('/api/verify', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(resp) });
          const v = await r.json();
          $('ckForm').hidden = true; $('ckDone').hidden = false;
          if (r.ok && v.url) {
            $('ckDl').href = v.url; $('ckDl').hidden = false;
            $('ckMail').textContent = v.emailed ? 'We have also emailed the link to ' + v.email + '. It works for 7 days.' : 'Save your PDF now. Our email to ' + v.email + ' may take a little longer; if it does not arrive, write to contact@nayonika.co with Payment ID ' + resp.razorpay_payment_id + '.';
          } else {
            $('ckDl').hidden = true;
            $('ckMail').textContent = 'Your download link is on its way to ' + data.email + ' (check spam too). Payment ID: ' + resp.razorpay_payment_id;
          }
        } catch (_) {
          $('ckForm').hidden = true; $('ckDone').hidden = false; $('ckDl').hidden = true;
          $('ckMail').textContent = 'Your download link is on its way to ' + data.email + '. Payment ID: ' + resp.razorpay_payment_id;
        }
      }
    });
    rzp.on('payment.failed', r => fail('Payment did not go through: ' + (r.error && r.error.description || 'please try again') + '. If any money was deducted, your bank will refund it automatically.'));
    rzp.open();
  });
}
</script>
'''

def page(fname, title, desc, search, body, script='', active=''):
    html = head(title, desc, search) + nav(active) + '<main>\n' + body + '\n</main>\n' + footer() + PAYSCRIPT + script + '</body>\n</html>\n'
    open(fname, 'w').write(html)

DL = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12M7 10l5 5 5-5M4 21h16"/></svg>'
def ic(path, size=30, col='var(--ink)'):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{col}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg>'
I = dict(
 crayon='<path d="M4 20l3-1 11-11-2-2L5 17z"/><path d="M14 6l2-2 4 4-2 2"/>',
 book='<path d="M2 5c3-1 6-1 10 1v14c-4-2-7-2-10-1z"/><path d="M22 5c-3-1-6-1-10 1v14c4-2 7-2 10-1z"/>',
 sprout='<path d="M12 21v-9"/><path d="M12 12c0-4-3-6-7-6 0 4 3 6 7 6z"/><path d="M12 10c0-3 2-5 6-5 0 3-2 5-6 5z"/>',
 noscreen='<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M3 3l18 18"/>',
 heart='<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/>',
 spark='<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5L18 18M6 18l2.5-2.5M15.5 8.5L18 6"/>',
 bulb='<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-4 10.5c.8.8 1 1.5 1 2.5h6c0-1 .2-1.7 1-2.5A6 6 0 0 0 12 3z"/>',
 story='<path d="M4 4h12a4 4 0 0 1 4 4v12H8a4 4 0 0 1-4-4z"/><path d="M8 8h8M8 12h6"/>',
 puzzle='<path d="M4 8h4a2 2 0 1 1 4 0h4v4a2 2 0 1 1 0 4v4h-4a2 2 0 1 0-4 0H4v-4a2 2 0 1 0 0-4z"/>',
 gift='<rect x="3" y="9" width="18" height="12" rx="2"/><path d="M3 13h18M12 9v12"/>',
 insta='<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1"/>',
 print='<path d="M6 9V3h12v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M7 14h10v7H7z"/>',
 lock='<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
 mail='<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
)

# ---------------- HOME ----------------
home = f'''<style>
.hero{{background:var(--bg)}}
.hero .wrap{{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:48px;align-items:center}}
.hero p.lead{{font-size:1.25rem;font-weight:600;color:var(--soft);margin:20px 0 28px;max-width:34em}}
.cta{{display:flex;flex-wrap:wrap;gap:12px}}
.stage{{position:relative;aspect-ratio:1/1.02}}
.stage .sun{{position:absolute;inset:8% 2% 0 6%;border-radius:44px;background:var(--sun)}}
.stage .pg{{position:absolute;right:4%;top:12%;width:54%;border:10px solid #fff;border-radius:14px;transform:rotate(6deg);box-shadow:0 18px 40px rgba(60,40,0,.22)}}
.stage .cv{{position:absolute;left:4%;top:2%;width:60%;border-radius:12px;transform:rotate(-4deg);box-shadow:0 26px 50px rgba(29,43,100,.35);animation:float 6s ease-in-out infinite}}
@keyframes float{{50%{{transform:rotate(-4deg) translateY(-8px)}}}}
.stage .badge{{position:absolute;left:0;bottom:6%;background:var(--coral);color:#fff;font:700 1.05rem 'Fredoka',sans-serif;padding:12px 20px;border-radius:999px;transform:rotate(-3deg)}}
@media(max-width:820px){{.hero .wrap{{grid-template-columns:1fr}}.stage{{max-width:460px;width:100%;margin:0 auto}}}}
</style>
<section class="hero band"><div class="wrap">
<div>
<span class="tag">Books for curious kids</span>
<h1 style="margin-top:18px">Books that help little minds grow</h1>
<p class="lead">Printable colouring books you can download today, including our new colouring book Bajrangbali&rsquo;s Lovely Lessons, and a Gita book coming soon. Made to bring imagination, values and calm, screen-free time back into little days.</p>
<div class="cta"><a class="btn primary" href="future-kids.html">{DL} Get the printable PDF &middot; &#8377;299</a><a class="btn ghost" href="{AMAZON}">Paperback on Amazon</a></div>
</div>
<div class="stage" aria-hidden="false">
<div class="sun"></div>
<img class="pg" src="img/future-kids-page-51.jpg" alt="A black-and-white page from Future Kids: a girl exploring with binoculars" width="600" height="788">
<img class="cv" src="img/future-kids-cover.jpg" alt="Future Kids: Colour the World of Tomorrow, book cover" width="800" height="1038">
<span class="badge">Ages 4&ndash;10</span>
</div>
</div></section>

<style>
.about{{background:var(--alt)}}
.cols3{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;margin-top:40px}}
.story{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:28px;margin-top:22px;font-size:1.15rem;font-weight:600;color:var(--soft)}}
.kick{{font:600 1.05rem 'Fredoka',sans-serif;color:var(--coral);margin:4px 0 6px}}
.promise{{margin-top:32px;background:#fff;border:2px dashed var(--coral);border-radius:22px;padding:18px 24px;font-size:1.12rem;font-weight:600;text-align:center}}
@media(max-width:820px){{.story{{grid-template-columns:1fr}}}}
.card{{background:#fff;border-radius:28px;padding:28px}}
.ico{{width:60px;height:60px;border-radius:18px;display:grid;place-items:center;margin-bottom:14px}}
@media(max-width:820px){{.cols3{{grid-template-columns:1fr}}}}
</style>
<section class="about band" id="about"><div class="wrap">
<span class="tag" style="background:var(--ink);color:#fff">Welcome to our little house</span>
<h2 style="margin-top:14px;max-width:15em">A home where little imaginations move in.</h2>
<div class="story">
<p>Every great adventure starts with a blank page and a curious mind. At The Little Book House, we make books kids can&rsquo;t wait to open: pages to colour, verses to understand, and stories that stay with them long after the book is closed.</p>
<p>Screen time can wait. Wonder can&rsquo;t. So we fill every book with robots and rockets, gods and heroes, big questions and little lessons, simple enough for small hands and deep enough for growing hearts.</p>
</div>
<div class="cols3">
<div class="card"><div class="ico" style="background:var(--sun)">{ic(I['crayon'])}</div><h3>Colour</h3><p class="kick">Crayons out, imagination on.</p><p class="muted">Detailed pages that turn quiet afternoons into little masterpieces.</p></div>
<div class="card"><div class="ico" style="background:#8FE3D6">{ic(I['book'])}</div><h3>Learn</h3><p class="kick">Big ideas, little words.</p><p class="muted">Sacred verses and timeless lessons, explained the way kids actually understand them.</p></div>
<div class="card"><div class="ico" style="background:#F7A38F">{ic(I['sprout'])}</div><h3>Grow</h3><p class="kick">Values that stay.</p><p class="muted">Kindness, courage and curiosity, one page at a time.</p></div>
</div>
<p class="promise"><b>Our promise:</b> no ads, no screens, no pressure. Just a child, a book and a whole world to discover.</p>
</div></section>

<style>
.books .grid{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:26px;margin-top:40px}}
.bk{{background:#fff;border-radius:30px;overflow:hidden;display:flex;flex-direction:column;box-shadow:0 14px 34px rgba(29,43,100,.10)}}
.bk .im{{position:relative;height:290px;background:#F3E9DA}}.bk .im img{{width:100%;height:100%!important;object-fit:cover}}
.bk .im .tag{{position:absolute;left:14px;top:14px}}
.bk .tx{{padding:26px;display:flex;flex-direction:column;gap:10px;flex:1}}
.bk .tx p{{flex:1}}.bk .row{{display:flex;flex-wrap:wrap;gap:10px 16px;align-items:center}}
.now{{background:#1B7F4B!important;color:#fff!important}}
@media(max-width:980px){{.books .grid{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
@media(max-width:640px){{.books .grid{{grid-template-columns:1fr}}}}
</style>
<section class="books band" id="books"><div class="wrap">
<span class="tag">Our books</span>
<h2 style="margin-top:14px">Something for every little reader</h2>
<div class="grid">
<article class="bk"><div class="im"><img src="img/future-kids-cover.jpg" alt="Future Kids colouring book cover" style="object-position:center 22%" loading="lazy"><span class="tag now">Available now</span></div>
<div class="tx"><h3>Future Kids</h3><p class="muted"><b>Ages 4&ndash;10.</b> A colouring book full of robots, rockets and kind young inventors. Download the printable PDF and print your favourite pages as many times as you like.</p>
<div class="row"><a class="btn primary" href="future-kids.html">{DL} PDF &middot; &#8377;299</a><a href="{AMAZON}" style="font-weight:800">Paperback on Amazon</a></div></div></article>
<article class="bk"><div class="im"><img src="img/bajrangbali-cover.jpg" alt="Bajrangbali's Lovely Lessons colouring book cover: Hanuman ji reads with a little boy" style="object-position:70% 30%" loading="lazy"><span class="tag now">New</span></div>
<div class="tx"><h3>Bajrangbali&rsquo;s Lovely Lessons</h3><p class="muted"><b>Ages 4&ndash;12.</b> A devotional colouring book: 43 big colouring pages, one for every verse of Tulsidas ji&rsquo;s prayer to Hanuman ji, with the verse in easy Hinglish to say aloud.</p>
<div class="row"><a class="btn primary" href="bajrangbalis-lovely-lessons.html">{DL} PDF &middot; &#8377;299</a><span style="font-weight:800;color:var(--soft)">Paperback coming soon</span></div></div></article>
<article class="bk"><div class="im"><img src="img/gita.jpg" alt="Krishna teaching Arjuna on the chariot at Kurukshetra" style="object-position:center 30%" loading="lazy"><span class="tag">Coming soon</span></div>
<div class="tx"><h3>Teachings of the Gita for Kids</h3><p class="muted"><b>For kids up to 15.</b> Timeless lessons from the Bhagavad Gita, told through pictures and simple words to read together.</p>
<div class="row"><a class="btn ghost" href="{INSTA}">Follow for launch</a></div></div></article>
</div>
</div></section>

<style>
.inside{{background:var(--ink);color:#fff}}
.inside .wrap{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:48px;align-items:center}}
.inside .ph{{border-radius:30px;overflow:hidden;box-shadow:0 24px 60px rgba(0,0,0,.35)}}
.inside .dev{{font:700 clamp(1.6rem,3vw,2.1rem)/1.35 'Baloo 2',sans-serif;margin-top:18px}}
.inside .tr{{font-style:italic;font-weight:700;color:#F3E7D3;font-size:1.2rem}}
.inside .lbl{{font:600 .95rem 'Fredoka',sans-serif;color:var(--sun);margin-top:14px;display:block}}
.inside .mean{{font-weight:700;font-size:1.25rem}}
@media(max-width:820px){{.inside .wrap{{grid-template-columns:1fr}}}}
</style>
<section class="inside band" id="inside"><div class="wrap">
<div class="ph" style="background:#fff"><img src="img/bajrangbali-page-01.jpg" alt="Colouring page: a boy bows to his guru while Hanuman ji folds his hands in blessing" loading="lazy"></div>
<div>
<span class="tag">A peek inside</span>
<h2 style="margin-top:14px;color:#fff">Colour a picture. Say a verse.</h2>
<p style="margin-top:12px;font-size:1.15rem;font-weight:600;color:#E6E9F8">In <b>Bajrangbali&rsquo;s Lovely Lessons</b>, every verse of Tulsidas ji&rsquo;s prayer to Hanuman ji gets its own big colouring page, with the verse beside it in easy Hinglish.</p>
<span class="lbl">Opening Doha 1</span>
<p class="dev" style="font-size:clamp(1.4rem,2.6vw,1.8rem)">Shri Guru charan saroj raj,<br>nij manu mukuru sudhari.</p>
<p style="margin-top:18px"><a class="btn primary" href="bajrangbalis-lovely-lessons.html">See the book</a></p>
</div>
</div></section>

<style>
.why{{background:var(--alt)}}
.cols4{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;margin-top:36px}}
.why .card{{display:flex;gap:18px;align-items:flex-start}}.why .ico{{flex:none;margin:0}}
@media(max-width:700px){{.cols4{{grid-template-columns:1fr}}}}
</style>
<section class="why band"><div class="wrap">
<span class="tag" style="background:var(--ink);color:#fff">Why parents love it</span>
<h2 style="margin-top:14px">More than just books</h2>
<div class="cols4">
<div class="card"><div class="ico" style="background:var(--sun)">{ic(I['noscreen'])}</div><div><h3>Screen-free fun</h3><p class="muted">Hours of calm, creative play away from screens.</p></div></div>
<div class="card"><div class="ico" style="background:#F7A38F">{ic(I['spark'])}</div><div><h3>Builds imagination</h3><p class="muted">Every page is a new little adventure.</p></div></div>
<div class="card"><div class="ico" style="background:#8FE3D6">{ic(I['heart'])}</div><div><h3>Rooted in our values</h3><p class="muted">Stories and wisdom from our culture.</p></div></div>
<div class="card"><div class="ico" style="background:#C9BCF7">{ic(I['bulb'])}</div><div><h3>Learning made simple</h3><p class="muted">Big ideas in little words.</p></div></div>
</div>
</div></section>

<style>
.more{{background:var(--purple);color:#fff}}
.more .grid{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;margin-top:34px}}
.more .t{{border:2px dashed rgba(255,255,255,.6);background:rgba(255,255,255,.1);border-radius:24px;padding:24px}}
.more .t .ico{{margin-bottom:12px}}.more .t p{{color:#EDE8FF}}
@media(max-width:980px){{.more .grid{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
@media(max-width:520px){{.more .grid{{grid-template-columns:1fr}}}}
</style>
<section class="more band"><div class="wrap">
<span class="tag">And there&rsquo;s more</span>
<h2 style="margin-top:14px;color:#fff">More concepts coming soon</h2>
<p style="margin-top:10px;font-size:1.15rem;font-weight:600;color:#EDE8FF;max-width:38em">We&rsquo;re just getting started. New ideas are being sketched, written and coloured right now.</p>
<div class="grid">
<div class="t"><div class="ico" style="background:var(--sun)">{ic(I['crayon'],28)}</div><h3>More colouring books</h3><p>New worlds to colour in</p></div>
<div class="t"><div class="ico" style="background:#F7A38F">{ic(I['story'],28)}</div><h3>Stories from our culture</h3><p>Told simply, with pictures</p></div>
<div class="t"><div class="ico" style="background:#8FE3D6">{ic(I['puzzle'],28)}</div><h3>Activity &amp; learning books</h3><p>Play, think and learn</p></div>
<div class="t"><div class="ico" style="background:#FFE08A">{ic(I['gift'],28)}</div><h3>Little surprises</h3><p>Follow along to find out</p></div>
</div>
</div></section>

<style>
.follow .box{{background:#fff;border-radius:36px;padding:clamp(28px,5vw,56px);display:flex;flex-wrap:wrap;gap:28px;align-items:center;justify-content:space-between;box-shadow:0 18px 44px rgba(29,43,100,.10)}}
</style>
<section class="follow band"><div class="wrap"><div class="box">
<div style="max-width:36em"><h2>Be the first to know</h2><p class="muted" style="font-size:1.15rem;font-weight:600;margin-top:10px">New books, free colouring pages and launch offers are shared first on our Instagram.</p></div>
<a class="btn primary" href="{INSTA}">{ic(I['insta'],22,'#fff')} Follow @thelittlebookhouse.co</a>
</div></div></section>
'''
page('index.html', 'The Little Book House', 'Printable colouring books for curious kids: Future Kids and Bajrangbali&#39;s Lovely Lessons, a devotional colouring book. A Gita book is coming soon.',
     'Home page of The Little Book House, a children&#39;s book brand. Visitors see the Future Kids colouring book with a buy button for the printable PDF and an Amazon paperback link, the Bajrangbali&#39;s Lovely Lessons colouring book, an upcoming Gita books for kids, a sample verse with its meaning, and reasons parents like the books. Warm cream, navy, coral and yellow design with rounded playful type; a bookshop landing page.',
     home)

# ---------------- PRODUCT ----------------
prod = f'''<style>
.prod .wrap{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:52px;align-items:start}}
.crumbs{{font-weight:700;color:var(--soft);margin-bottom:22px}}
.gal .main{{background:var(--sun);border-radius:34px;padding:36px;display:grid;place-items:center}}
.gal .main img{{max-height:560px;width:auto;border-radius:12px;box-shadow:0 22px 46px rgba(29,43,100,.3)}}
.thumbs{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:14px}}
.thumbs button{{padding:0;border:3px solid #fff;border-radius:14px;overflow:hidden;cursor:pointer;background:#fff;box-shadow:0 6px 16px rgba(29,43,100,.12)}}
.thumbs button[aria-pressed=true]{{border-color:var(--coral)}}
.thumbs img{{width:100%;aspect-ratio:3/4;object-fit:cover;height:auto}}
.info{{display:flex;flex-direction:column;gap:18px}}
.price{{font:700 2.4rem 'Fredoka',sans-serif}}.price small{{font-size:1rem;color:var(--soft);font-weight:500;margin-left:8px}}
.fmt{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}}
.fmt button{{display:flex;gap:12px;align-items:center;text-align:left;padding:16px 18px;border-radius:20px;border:3px solid var(--line);background:#fff;cursor:pointer;font:inherit;color:inherit;min-height:44px}}
.fmt button[aria-pressed=true]{{border-color:var(--coral);box-shadow:0 0 0 4px rgba(200,69,42,.15)}}
.fmt b{{font:600 1.1rem 'Fredoka',sans-serif;display:block}}.fmt span{{font-size:.95rem;color:var(--soft);font-weight:600}}
.panel{{background:#fff;border-radius:24px;padding:24px;display:flex;flex-direction:column;gap:14px}}
.feat{{display:flex;gap:14px;align-items:flex-start}}.feat .ico{{width:46px;height:46px;flex:none;border-radius:14px;background:var(--alt);display:grid;place-items:center}}
.feat h3{{font-size:1.1rem}}.feat p{{color:var(--soft);font-weight:600;font-size:1rem}}
.pay{{display:flex;flex-wrap:wrap;gap:8px;align-items:center;font-weight:700;color:var(--soft)}}.pay span{{background:#fff;border:1.5px solid var(--line);border-radius:10px;padding:4px 12px;color:var(--ink)}}
@media(max-width:860px){{.prod .wrap{{grid-template-columns:1fr}}.fmt{{grid-template-columns:1fr}}}}
</style>
<section class="prod band" style="padding-top:36px"><div class="wrap">
<div>
<p class="crumbs"><a href="index.html">Home</a> &rsaquo; <a href="index.html#books">Books</a> &rsaquo; Future Kids</p>
<div class="gal">
<div class="main"><img id="mainImg" src="img/future-kids-cover.jpg" alt="Future Kids colouring book cover" width="800" height="1038"></div>
<div class="thumbs">
<button type="button" aria-pressed="true" data-src="img/future-kids-cover.jpg" data-alt="Future Kids colouring book cover"><img src="img/future-kids-cover.jpg" alt="Show the cover"></button>
<button type="button" aria-pressed="false" data-src="img/future-kids-page-51.jpg" data-alt="Inside page: a girl exploring with binoculars"><img src="img/future-kids-page-51.jpg" alt="Show inside page with a girl and binoculars"></button>
<button type="button" aria-pressed="false" data-src="img/future-kids-page-27.jpg" data-alt="Inside page from Future Kids"><img src="img/future-kids-page-27.jpg" alt="Show another inside page"></button>
</div></div>
</div>
<div class="info">
<span class="tag" style="align-self:flex-start">Printable colouring book &middot; Ages 4&ndash;10</span>
<h1>Future Kids</h1>
<p style="font:500 1.35rem 'Fredoka',sans-serif;color:var(--coral);margin-top:-8px">Colour the World of Tomorrow</p>
<p class="muted" style="font-size:1.12rem;font-weight:600">Robots, rockets, kind young inventors and cities of the future: 41 detailed colouring pages plus a &ldquo;This book belongs to&rdquo; page, in an A4 PDF ready to print at home.</p>
<div class="price" id="price">&#8377;299 <small>one-time download</small></div>
<div class="fmt" role="group" aria-label="Choose a format">
<button type="button" id="fPdf" aria-pressed="true">{ic(I['print'],28)}<span><b>Printable PDF</b><span>Instant download, print unlimited</span></span></button>
<button type="button" id="fPaper" aria-pressed="false">{ic(I['book'],28)}<span><b>Paperback</b><span>Sold &amp; shipped by Amazon</span></span></button>
</div>
<div id="pdfBox" style="display:flex;flex-direction:column;gap:16px">
<a class="btn primary" style="align-self:flex-start" href="#" data-pay="future-kids" data-price="299" data-title="Future Kids · Printable PDF">{DL} Buy &amp; download &middot; &#8377;299</a>
<div class="pay">Pay with <span>UPI</span><span>Cards</span><span>Netbanking</span><span>Wallets</span></div>
<div class="panel">
<h2 style="font-size:1.4rem">Why parents love the printable PDF</h2>
<div class="feat"><div class="ico">{ic(I['spark'],24)}</div><div><h3>Print as many times as you like</h3><p>Redo favourite pages, give each sibling a copy, and never worry about mistakes.</p></div></div>
<div class="feat"><div class="ico">{ic(I['mail'],24)}</div><div><h3>Instant, no waiting</h3><p>Your download link arrives by email right after payment. No delivery charges.</p></div></div>
<div class="feat"><div class="ico">{ic(I['crayon'],24)}</div><div><h3>Print just the pages you want</h3><p>Use thicker paper for paints and markers, at home or any local print shop.</p></div></div>
<div class="feat"><div class="ico">{ic(I['heart'],24)}</div><div><h3>Great for classes and parties</h3><p>Teachers and party hosts: <a href="contact.html">ask us about a classroom licence</a>.</p></div></div>
</div>
</div>
<div id="paperBox" class="panel" style="display:none">
<p style="font-weight:600;font-size:1.1rem" class="muted">The Future Kids paperback is printed and delivered by Amazon.</p>
<a class="btn amazon" style="align-self:flex-start" href="{AMAZON}">Buy the paperback on Amazon &rarr;</a>
</div>
</div>
</div></section>

<style>
.faq{{background:var(--alt)}}.faq details{{background:#fff;border-radius:20px;padding:18px 22px;margin-top:12px}}
.faq summary{{font:600 1.15rem 'Fredoka',sans-serif;cursor:pointer;min-height:32px}}.faq details p{{margin-top:10px;color:var(--soft);font-weight:600}}
</style>
<section class="faq band"><div class="wrap" style="max-width:860px">
<h2>Questions parents ask</h2>
<details open><summary>How do I get my PDF?</summary><p>Right after you pay, you&rsquo;ll get a download link on screen and by email. Save the file to your phone or computer and print whenever you like.</p></details>
<details><summary>Can I print pages more than once?</summary><p>Yes! That&rsquo;s the best part. Print favourite pages again and again for your own family.</p></details>
<details><summary>What paper size is it?</summary><p>A4, the standard size for home printers and print shops in India. Black-and-white printing is all you need.</p></details>
<details><summary>Which age is it for?</summary><p>Ages 4 to 10. Younger kids enjoy the big shapes; older kids love filling in the details.</p></details>
<details><summary>I didn&rsquo;t receive my file. What now?</summary><p>Check your spam folder first. Still nothing? <a href="contact.html">Contact us</a> with your payment details and we&rsquo;ll send it again. See our <a href="refunds.html">refund policy</a>.</p></details>
</div></section>
'''
prod_script = '''<script>
{
  const main = document.getElementById('mainImg');
  document.querySelectorAll('.thumbs button').forEach(b => b.addEventListener('click', () => {
    document.querySelectorAll('.thumbs button').forEach(x => x.setAttribute('aria-pressed', x === b));
    main.src = b.dataset.src; main.alt = b.dataset.alt;
  }));
  const fPdf = document.getElementById('fPdf'), fPaper = document.getElementById('fPaper');
  const pdfBox = document.getElementById('pdfBox'), paperBox = document.getElementById('paperBox'), price = document.getElementById('price');
  const pick = pdf => {
    fPdf.setAttribute('aria-pressed', pdf); fPaper.setAttribute('aria-pressed', !pdf);
    pdfBox.style.display = pdf ? "flex" : "none"; paperBox.style.display = pdf ? "none" : "flex";
    price.innerHTML = pdf ? '&#8377;299 <small>one-time download</small>' : 'Paperback <small>price on Amazon</small>';
  };
  fPdf.addEventListener('click', () => pick(true)); fPaper.addEventListener('click', () => pick(false));
}
</script>
'''
page('future-kids.html', 'Future Kids printable PDF', 'Future Kids: Colour the World of Tomorrow. 41 printable A4 colouring pages for ages 4 to 10, ₹299 instant download.',
     'Product page for the Future Kids colouring book. Shoppers browse the cover and sample pages, choose between a printable PDF download for 299 rupees and the paperback on Amazon, and read answers to common questions. Same warm cream and coral bookshop design.',
     prod, prod_script)

# ---------------- HANUMAN CHALISA COLOURING BOOK ----------------
hc = prod
def hrep(old, new):
    global hc
    assert old in hc, old[:70]
    hc = hc.replace(old, new)
hrep('&rsaquo; Future Kids</p>', '&rsaquo; Bajrangbali&rsquo;s Lovely Lessons</p>')
hrep('<div class="main"><img id="mainImg" src="img/future-kids-cover.jpg" alt="Future Kids colouring book cover" width="800" height="1038"></div>',
     '<div class="main"><img id="mainImg" src="img/bajrangbali-cover.jpg" alt="Bajrangbali&rsquo;s Lovely Lessons book cover: Hanuman ji reads a glowing book with a little boy" width="1100" height="865"></div>')
hrep(hc[hc.index('<div class="thumbs">'):hc.index('</div></div>', hc.index('<div class="thumbs">'))],
     '<div class="thumbs hc">'
     '<button type="button" aria-pressed="true" data-src="img/bajrangbali-cover.jpg" data-alt="Bajrangbali&rsquo;s Lovely Lessons book cover"><img src="img/bajrangbali-cover.jpg" alt="Show the cover"></button>'
     '<button type="button" aria-pressed="false" data-src="img/bajrangbali-page-20.jpg" data-alt="Colouring page: little Hanuman leaps towards the sun"><img src="img/bajrangbali-page-20.jpg" alt="Show the colouring page of little Hanuman and the sun"></button>'
     '<button type="button" aria-pressed="false" data-src="img/bajrangbali-page-43.jpg" data-alt="Colouring page: Shri Ram, Lakshman and Sita ji with Hanuman ji inside a heart"><img src="img/bajrangbali-page-43.jpg" alt="Show the closing colouring page"></button>')
hrep('Printable colouring book &middot; Ages 4&ndash;10', 'Devotional colouring book &middot; Ages 4&ndash;12')
hrep('<h1>Future Kids</h1>', '<h1>Bajrangbali&rsquo;s Lovely Lessons</h1>')
hrep('Colour the World of Tomorrow</p>', 'A Colouring Book for Kids</p>')
hrep('Robots, rockets, kind young inventors and cities of the future: 41 detailed colouring pages plus a &ldquo;This book belongs to&rdquo; page, in an A4 PDF ready to print at home.',
     'All 43 verses of Goswami Tulsidas ji&rsquo;s beloved prayer to Hanuman ji, each with its own big colouring page and the verse beside it in easy Hinglish, so kids can colour, read it aloud and learn it one page at a time. Includes a &ldquo;This book belongs to&rdquo; page. A printable PDF ready for your home printer.')
hrep('data-pay="future-kids" data-price="299" data-title="Future Kids · Printable PDF"', 'data-pay="hanuman-chalisa" data-price="299" data-title="Bajrangbali’s Lovely Lessons · Printable PDF"')
hrep('<h3>Print as many times as you like</h3><p>Redo favourite pages, give each sibling a copy, and never worry about mistakes.</p>',
     '<h3>One page a day, one verse a day</h3><p>Print a page, colour it together and say its verse aloud. A gentle daily habit.</p>')
hrep('<h3>Print just the pages you want</h3><p>Use thicker paper for paints and markers, at home or any local print shop.</p>',
     '<h3>Clear, detailed outlines</h3><p>Plenty to colour for young artists. Print favourite pages again and again.</p>')
hrep(f'<p style="font-weight:600;font-size:1.1rem" class="muted">The Future Kids paperback is printed and delivered by Amazon.</p>\n<a class="btn amazon" style="align-self:flex-start" href="{AMAZON}">Buy the paperback on Amazon &rarr;</a>',
     f'<p style="font-weight:600;font-size:1.1rem" class="muted">The paperback is coming soon on Amazon. Follow us on Instagram to hear the day it launches.</p>\n<a class="btn ghost" style="align-self:flex-start" href="{INSTA}">Follow @thelittlebookhouse.co</a>')
hrep('Sold &amp; shipped by Amazon</span>', 'Coming soon on Amazon</span>')
hrep('<details><summary>What paper size is it?</summary><p>A4, the standard size for home printers and print shops in India. Black-and-white printing is all you need.</p></details>',
     '<details><summary>What paper size is it?</summary><p>Landscape pages that print on A4 at home or at any print shop (choose &ldquo;Fit to page&rdquo;). Black-and-white printing is all you need for the colouring pages.</p></details>')
hrep('<details><summary>Which age is it for?</summary><p>Ages 4 to 10. Younger kids enjoy the big shapes; older kids love filling in the details.</p></details>',
     '<details><summary>Which age is it for?</summary><p>Ages 4 to 12. Younger kids colour the pictures while a grown-up reads the verse with them; older kids can read the Hinglish verse on their own.</p></details>'
     '<details><summary>Does it include meanings of the verses?</summary><p>This is a colouring book, so each spread has a picture to colour and the verse in easy Hinglish to say aloud. The pictures show what each verse is about.</p></details>')
hc = hc.replace('<style>', '<style>\n.thumbs.hc img{{aspect-ratio:4/3}}', 1) if False else hc.replace('.thumbs img{aspect-ratio:3/4;', '.thumbs img{aspect-ratio:3/4;', 1)
hc = hc.replace('</style>', '.thumbs.hc img{aspect-ratio:4/3;object-fit:contain;background:#fff}\n</style>', 1)
page('bajrangbalis-lovely-lessons.html', 'Bajrangbali’s Lovely Lessons: a colouring book for kids', 'Bajrangbali’s Lovely Lessons: a devotional colouring book for ages 4 to 12. 43 colouring pages with every verse in easy Hinglish. Printable PDF, ₹299 instant download.',
     'Product page for Bajrangbali&#39;s Lovely Lessons, a devotional colouring book for ages 4 to 12. Shoppers browse the cover and sample colouring pages, buy the printable PDF for 299 rupees, see that the paperback is coming soon, and read answers to common questions.',
     hc, prod_script.replace('Paperback <small>price on Amazon</small>', 'Paperback <small>coming soon</small>'))

# ---------------- POLICY PAGES ----------------
def policy(fname, title, intro, sections, search):
    body = f'''<style>.pol .wrap{{max-width:820px}}.pol h2{{font-size:1.5rem;margin-top:34px}}.pol p,.pol li{{color:var(--soft);font-weight:600;margin-top:10px}}.pol ul{{padding-left:22px}}</style>
<section class="pol band"><div class="wrap">
<h1 style="font-size:clamp(2.2rem,4.5vw,3.2rem)">{title}</h1>
<p style="margin-top:14px">{intro}</p>
<p style="font-size:.95rem">Last updated: 10 December 2026</p>
''' + ''.join(f'<h2>{h}</h2>' + ''.join(f'<p>{x}</p>' if not x.startswith('<ul') else x for x in ps) for h, ps in sections) + '\n</div></section>'
    page(fname, title + ' | The Little Book House', title + ' for The Little Book House.', search, body)

OWNER = 'The Little Book House is run by Nayonika Nathan, India'
policy('contact.html', 'Contact us', 'We&rsquo;d love to hear from you, whether it&rsquo;s a question about an order, a classroom licence or a photo of your child&rsquo;s finished page.', [
 ('Get in touch', [f'Email: <b>{EMAIL}</b>', f'Instagram: <a href="{INSTA}">@thelittlebookhouse.co</a> (send us a direct message)', 'We reply within 1&ndash;2 working days.']),
 ('Who we are', [OWNER + '. Operating from India.']),
], 'Contact page for The Little Book House with an email address and Instagram handle for order questions and classroom licences.')

policy('delivery.html', 'Delivery policy', 'How you receive what you buy from The Little Book House.', [
 ('Printable PDFs (digital downloads)', ['PDFs are delivered instantly. After a successful payment you get a download link on screen and by email to the address you entered at checkout.',
   'No physical product is shipped and there are no delivery charges.',
   f'If you don&rsquo;t receive your link within 30 minutes, check your spam folder, then email {EMAIL} with your payment ID and we&rsquo;ll resend it within 24 hours.']),
 ('Paperbacks', ['Paperback books are sold, printed and shipped by Amazon. Amazon&rsquo;s own delivery terms and timelines apply to those orders.']),
], 'Delivery policy for The Little Book House explaining instant email delivery of PDF downloads and that paperbacks ship through Amazon.')

policy('refunds.html', 'Refunds & cancellations', 'Because our PDFs are digital and delivered instantly, here is how refunds work.', [
 ('Digital downloads', ['Orders for digital PDFs can&rsquo;t be cancelled once payment is complete, because the file is delivered immediately.',
   'We don&rsquo;t offer refunds for a change of mind after the file has been delivered.']),
 ('When we will refund or replace', ['<ul><li>You were charged twice for the same order.</li><li>The file is damaged or won&rsquo;t open, and we can&rsquo;t fix it with a replacement.</li><li>You paid but never received the file and we can&rsquo;t deliver it.</li></ul>',
   f'Email {EMAIL} within 7 days of purchase with your payment ID. Approved refunds go back to your original payment method within 5&ndash;7 working days.']),
 ('Paperbacks', ['Paperbacks bought on Amazon follow Amazon&rsquo;s return and refund policy.']),
], 'Refund and cancellation policy for The Little Book House digital PDF downloads, with cases where refunds or replacements are given.')

policy('terms.html', 'Terms & conditions', 'By using thelittlebookhouse.nayonika.co or buying from us, you agree to these terms.', [
 ('About us', [OWNER + '. All books and artwork are &copy; Nayonika Nathan.']),
 ('Your licence for PDFs', ['When you buy a PDF you get a personal licence to download it and print copies for use within your own home and family.',
   'You may not share, upload, resell, redistribute or claim the files or artwork as your own. Classroom and group use needs a separate licence.']),
 ('Prices and payment', ['Prices are shown in Indian rupees (&#8377;) and include applicable taxes. Payments are processed securely by our payment partner; we never see or store your card details.']),
 ('Changes', ['We may update these terms from time to time. The version on this page applies to your purchase.']),
 ('Governing law', ['These terms are governed by the laws of India.']),
], 'Terms and conditions for The Little Book House covering the personal-use licence for printable PDFs, payments and governing law.')

policy('privacy.html', 'Privacy policy', 'We keep the information we collect to a minimum and never sell it.', [
 ('What we collect', ['When you buy, we receive your name, email address and phone number so we can deliver your file and help with your order. Payment details are handled by our payment partner, not by us.']),
 ('How we use it', ['<ul><li>To deliver your download and send your receipt.</li><li>To answer your questions.</li><li>To tell you about new books, only if you choose to hear from us.</li></ul>']),
 ('Sharing', ['We share information only with the services that run our shop (payment and email delivery), and only as much as they need.']),
 ('Your choices', [f'You can ask us to see, correct or delete your information at any time by emailing {EMAIL}.']),
], 'Privacy policy for The Little Book House describing what customer information is collected for orders and how it is used.')
print('ok')
