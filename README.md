# The Little Book House

Website for **The Little Book House** ([thelittlebookhouse.nayonika.co](https://thelittlebookhouse.nayonika.co)), a children's book brand making colouring books and picture books for curious kids.

Books to colour, to learn from and to grow with.

---

## What's on the site

| Page | File | What it does |
|---|---|---|
| Home | `index.html` | Brand intro, About, book cards, a sample verse from the upcoming Hanuman Chalisa book, why parents love it, upcoming concepts, Instagram follow |
| Future Kids | `future-kids.html` | Product page: image gallery, Printable PDF (₹299) or Paperback (Amazon), buy button, FAQ |
| Contact | `contact.html` | Email and Instagram contact details |
| Delivery policy | `delivery.html` | How digital PDFs are delivered; paperbacks ship via Amazon |
| Refunds & cancellations | `refunds.html` | Refund rules for digital downloads |
| Terms & conditions | `terms.html` | Personal-use licence, payments, governing law (India) |
| Privacy policy | `privacy.html` | What customer data is collected and how it's used |

The policy pages are required by Razorpay before it approves a payment account.

## Books

- **Future Kids: Colour the World of Tomorrow.** Colouring book, ages 4–10. Available now as a printable A4 PDF (₹299, sold on this site) and as a paperback on [Amazon](https://www.amazon.com/Future-Kids-Color-World-Tomorrow/dp/B0HQ4GHS59).
- **Hanuman Chalisa for Kids.** Coming soon. Every verse with a picture, an English-letter reading and a simple meaning. For kids up to 15.
- **Teachings of the Gita for Kids.** Coming soon. For kids up to 15.

## Folder structure

```
.
├── index.html
├── future-kids.html
├── contact.html
├── delivery.html
├── refunds.html
├── terms.html
├── privacy.html
├── worker.js                  # Sends /api/* and /download/* to the code below; everything else is the static site
├── wrangler.jsonc             # Cloudflare Worker settings
├── .assetsignore              # Keeps code files out of the public website
├── functions/                 # Checkout and download code
│   ├── api/
│   │   ├── create-order.js    # Starts a Razorpay order for the right price
│   │   ├── verify.js          # Confirms payment, emails + returns the download link
│   │   └── razorpay-webhook.js# Backup delivery if the buyer closes the page
│   └── download/
│       └── [token].js         # Serves the PDF from private storage (link lasts 7 days)
├── lib/
│   └── shop.js                # Products, prices, signatures, download email
├── img/
│   ├── logo.svg               # Logo mark (also used as the favicon)
│   ├── future-kids-cover.jpg
│   ├── future-kids-page-27.jpg
│   ├── future-kids-page-51.jpg
│   ├── hanuman-chalisa.jpg
│   ├── gita.jpg
│   └── share.jpg              # Preview image for links shared on WhatsApp / social
└── README.md
```

It's a static site (HTML, CSS, a little JavaScript) plus a small Cloudflare Worker (`worker.js`) for checkout and downloads. There's no build step and nothing to install. Fonts (Fredoka, Nunito, Baloo 2) load from Google Fonts.

## Run it locally

Open `index.html` in any browser by double-clicking it. Keep the `img/` folder next to the HTML files.

You can also serve it locally:

```bash
python3 -m http.server 8000
# then open http://localhost:8000
```

## Deploy (Cloudflare Workers)

The site runs as a Cloudflare Worker called `thelittlebookhouse-co`, connected to this GitHub repo. Every push to `main` builds and deploys automatically (**Workers & Pages → thelittlebookhouse-co → Deployments** shows progress).

`wrangler.jsonc` tells Cloudflare to serve the HTML and images as the website and run `worker.js` for checkout and downloads. `.assetsignore` keeps the code files and README out of the public site.

**Custom domain:** open the Worker, go to **Settings → Domains & Routes → Add → Custom domain** and enter `thelittlebookhouse.nayonika.co`. The domain's DNS must be on Cloudflare for this.

## Payments and instant PDF delivery

How a sale works:

1. The buyer taps **Buy & download**, enters their name and email, and pays with UPI, card or netbanking in the Razorpay popup.
2. The site checks the payment with Razorpay, then shows a **Download your PDF** button straight away and emails the same link (via Resend).
3. If the buyer closes the page before step 2 finishes, Razorpay's webhook still triggers the email.
4. The link opens `/download/...`, which sends the PDF from a private Cloudflare R2 bucket. Links expire after 7 days and can't be guessed or edited.
5. Razorpay pays the money into your bank account: normally 2 working days later, or within minutes with **Instant Settlements** switched on.

Until the settings below are added, the buy buttons show a friendly "checkout opens very soon" message, so nothing breaks.

### One-time setup

**1. Razorpay** ([dashboard.razorpay.com](https://dashboard.razorpay.com))
- Finish KYC (individual or sole proprietor is fine) and link your bank account.
- **Account & Settings → API Keys → Generate Key.** Copy the **Key ID** and **Key Secret**. Start in **Test mode** first, then repeat in **Live mode**.
- **Account & Settings → Webhooks → Add New Webhook:**
  - URL: `https://thelittlebookhouse.nayonika.co/api/razorpay-webhook`
  - Secret: make up a long password and copy it
  - Active event: **order.paid** only
- Optional: switch on **Instant Settlements** (small extra fee per payment) to get money within minutes.

**2. Cloudflare R2** (private storage for the PDFs)
- In Cloudflare, open **R2 Object Storage**. Cloudflare asks for a payment method to switch R2 on, but a few PDFs stay well inside the free allowance.
- **Create bucket** named `lbh-books`. Leave public access **off**.
- Upload the PDFs with exactly these names:
  - `future-kids-printable.pdf`
  - `hanuman-chalisa-for-kids.pdf` (when the book is ready)

**3. Resend** ([resend.com](https://resend.com), sends the download emails)
- Sign up, then **Domains → Add Domain** → `thelittlebookhouse.nayonika.co`. Add the DNS records it shows (if your domain's DNS is on Cloudflare, Resend can add them for you).
- **API Keys → Create API Key** and copy it.

**4. Connect everything in your Worker**

*R2 bucket:* in `wrangler.jsonc`, remove the `//` in front of the `r2_buckets` line (and add a comma after the `assets` block), then commit and push.

In Cloudflare: **Workers & Pages → thelittlebookhouse-co → Settings**.

*Variables and Secrets → Add* (type **Secret** for the private ones):

| Name | Value |
|---|---|
| `RAZORPAY_KEY_ID` | Razorpay Key ID (starts with `rzp_test_` or `rzp_live_`) |
| `RAZORPAY_KEY_SECRET` | Razorpay Key Secret (Secret) |
| `RAZORPAY_WEBHOOK_SECRET` | The webhook secret you made up (Secret) |
| `RESEND_API_KEY` | Resend API key (Secret) |
| `DOWNLOAD_SECRET` | Another long random password, used to sign download links (Secret) |
| `FROM_EMAIL` | `The Little Book House <books@nayonika.co>` |
| `SITE_URL` | `https://thelittlebookhouse.nayonika.co` |

Click **Deploy** after adding them so the settings take effect.

### Test before going live

1. Use the **Test mode** keys and a Test mode webhook.
2. Buy on your site with a test card or UPI ID from [Razorpay's test details page](https://razorpay.com/docs/payments/payments/test-card-details/).
3. Check: the download button appears, the email arrives, the PDF downloads.
4. Swap in the **Live** keys and Live webhook secret, redeploy, and make one real ₹299 purchase yourself to confirm.

### Prices and products

Prices, file names and which books are on sale live in `lib/shop.js`:

```js
"future-kids":     { amount: 29900, file: "future-kids-printable.pdf", live: true }
"hanuman-chalisa": { amount: 39900, file: "hanuman-chalisa-for-kids.pdf", live: false }
```

Amounts are in paise (₹299 = `29900`). To launch the Hanuman Chalisa PDF: upload the file to R2, set `live: true`, and add a button anywhere on the site:

```html
<a class="btn primary" href="#" data-pay="hanuman-chalisa" data-price="399" data-title="Hanuman Chalisa for Kids · PDF">Buy &amp; download · ₹399</a>
```

## Updating content

| To change… | Edit |
|---|---|
| Price | Change `amount` in `lib/shop.js`, then the shown price (`₹299` / `&#8377;299`) in `index.html` and `future-kids.html` |
| Amazon link | Search for `amazon.com` in all `.html` files |
| Contact email | Search for `contact@nayonika.co` in all `.html` files |
| Instagram | Search for `instagram.com/thelittlebookhouse.co` |
| Images | Replace files in `img/` with the same file names |
| Policies | Edit the matching policy page and update its **Last updated** date |

The header and footer are repeated on every page, so a change to the menu or footer must be made in each `.html` file.

## Brand

- **Colours:** navy `#1D2B64`, coral `#C8452A`, sunny yellow `#FFC23D`, cream `#FFF7EA`
- **Fonts:** Fredoka (headings), Nunito (body), Baloo 2 (Hindi text)
- **Instagram:** [@thelittlebookhouse.co](https://www.instagram.com/thelittlebookhouse.co)
- **Contact:** contact@nayonika.co

## Copyright

© 2026 Nayonika Nathan. All rights reserved.

All book content, artwork, images and the logo are the property of the author. They may not be copied, reused or redistributed without permission. The website code is provided for running this site only.


----
