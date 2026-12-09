import os

TEXT = """72-HOUR $0-TO-$500 PLAYBOOK: five $100 same-day fixes, paid on delivery via Stripe link.
H0-3: Fiverr gig "I will fix your broken WordPress site in 24 hours - $100". Buyer: small-business owner whose checkout broke after an update and loses orders hourly. Deliverable: working site + 1-page fix note. AI: paste the error log into your AI assistant, apply its patch, test checkout.
H3-12 HUNT: X search "WordPress help" + "site down"; Reddit r/smallbusiness "website broken"; Fiverr Buyer Requests. Send 30 DMs: "Hi [Name], your [site] checkout shows a 500 error - I fix it today for $100, pay only when it works. Want a free 2-min Loom of the bug?"
H12-36 JOBS 1-2: fix 2 sites, $200. Stripe link only after the buyer confirms the fix on video.
H36-60 JOBS 3-4: same DM to Shopify owners with a dead Add to cart button; deliverable: working cart + fix note, $100 each.
H60-72 JOB 5: last fix, $100. Total $500. Rule: only broken sites that already lose money - no blog, no audience, no new build."""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
