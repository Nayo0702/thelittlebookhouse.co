# The Little Book House

Website for **The Little Book House** ([thelittlebookhouse.co](https://thelittlebookhouse.co)), a children's book brand making colouring books and picture books for curious kids.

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

It's a plain static site: HTML and CSS with a little JavaScript, and no build step or dependencies. Fonts (Fredoka, Nunito, Baloo 2) load from Google Fonts.

## Run it locally

Open `index.html` in any browser by double-clicking it. Keep the `img/` folder next to the HTML files.

You can also serve it locally:

```bash
python3 -m http.server 8000
# then open http://localhost:8000
```

## Deploy (Cloudflare Pages)

**From GitHub (recommended):**
1. Push this repo to GitHub.
2. In the Cloudflare dashboard, go to **Workers & Pages → Create → Pages → Connect to Git** and pick this repo.
3. Use these build settings:

   | Setting | Value |
   |---|---|
   | Production branch | `main` |
   | Framework preset | None |
   | Build command | `exit 0` (or leave blank) |
   | Build output directory | leave blank (the repo root) |

4. Select **Save and Deploy**. The site goes live at `<project-name>.pages.dev`.
5. Every push to `main` redeploys the site automatically, and pull requests get their own preview links.

**Without GitHub:** in **Workers & Pages → Create → Pages**, choose **Upload assets** and drag in this folder.

**Custom domain:** open the Pages project, go to **Custom domains → Set up a custom domain** and enter `thelittlebookhouse.co`.
- If the domain's DNS is already on Cloudflare, the record is added for you.
- If not, either move the domain's nameservers to Cloudflare (recommended) or add the CNAME record Cloudflare shows at your domain registrar.

HTTPS is set up automatically. Add `www.thelittlebookhouse.co` the same way if you want both addresses to work.

## Turn on payments (Razorpay)

Until a payment link is added, the **Buy & download** buttons show a "checkout opens soon" message.

1. Create a Razorpay Payment Page for *Future Kids – Printable PDF* at ₹299.
2. In **both** `index.html` and `future-kids.html`, find this line near the bottom:
   ```js
   const PAY_LINK = "";
   ```
3. Paste the Payment Page link between the quotes, for example:
   ```js
   const PAY_LINK = "https://pages.razorpay.com/your-page";
   ```
4. Commit and push. All buy buttons now go to Razorpay checkout.

PDF delivery after payment is handled outside this site, by an automation (for example Pabbly Connect) that emails the buyer a download link once Razorpay confirms the payment.

## Updating content

| To change… | Edit |
|---|---|
| Price | Search for `₹299` / `&#8377;299` in `index.html` and `future-kids.html` |
| Amazon link | Search for `amazon.com` in all `.html` files |
| Contact email | Search for `nayverse23@gmail.com` in all `.html` files |
| Instagram | Search for `instagram.com/thelittlebookhouse.co` |
| Images | Replace files in `img/` with the same file names |
| Policies | Edit the matching policy page and update its **Last updated** date |

The header and footer are repeated on every page, so a change to the menu or footer must be made in each `.html` file.

## Brand

- **Colours:** navy `#1D2B64`, coral `#C8452A`, sunny yellow `#FFC23D`, cream `#FFF7EA`
- **Fonts:** Fredoka (headings), Nunito (body), Baloo 2 (Hindi text)
- **Instagram:** [@thelittlebookhouse.co](https://www.instagram.com/thelittlebookhouse.co)
- **Contact:** nayverse23@gmail.com

## Copyright

© 2026 Nayonika Nathan. All rights reserved.

All book content, artwork, images and the logo are the property of the author. They may not be copied, reused or redistributed without permission. The website code is provided for running this site only.
