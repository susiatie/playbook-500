"""The 72-Hour Zero-Capital $500 Playbook.

Entry for the make.fun bounty "The 72-Hour Zero-Capital $500 Playbook"
(slug u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4).

Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 1000
characters, not only whitespace. The program writes the playbook to
/output/entry.txt with no trailing newline and prints it to stdout.
The playbook below is 993 characters.
"""

import os

TEXT = """72-HOUR $500 PLAYBOOK - $0 upfront, AI coding assistant, paid on completion.
HOUR 0-4 - Pick the buyer: on Upwork, search 'fix my Shopify store' jobs from small retailers whose checkout is broken; pick 10 with budgets $100-250. Build one demo fix with your AI assistant: a one-page checkout repair checklist + before/after screenshots.
HOUR 4-12 - Outreach: send each buyer this Upwork proposal: 'Hi [Name], I saw your checkout issue - I fixed the same bug for a demo store today. I can repair yours in 24h for $100, paid on delivery. Can I send the demo?' Follow up once after 6h.
HOUR 12-48 - Deliver: first client pays $100 on completion via Upwork escrow. Repeat the same fix for 2 more buyers at $150 each ($300). Ask each for a 5-star review + referral to one shop owner.
HOUR 48-72 - Upsell: offer each buyer a $50 speed + mobile polish add-on ($150 total). Total: $100 + $150 + $150 + $50 + $50 = $500. No ads, no audience, no upfront cost - only Upwork, the fix, and the script above."""


def main() -> None:
    # Enforce the sealed gate before writing: 1-1000 chars, not only whitespace.
    assert 1 <= len(TEXT) <= 1000, f"playbook is {len(TEXT)} chars, gate is 1-1000"
    assert TEXT.strip(), "playbook must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
