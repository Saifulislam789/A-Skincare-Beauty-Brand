"""
GlowNest Skincare — Phase 1 Digital Marketing Internship Project
Run this script to generate a formatted PDF of the full project.

Requirements:
    pip install reportlab --break-system-packages

Usage:
    python3 generate_glownest_project.py
Output:
    GlowNest_Skincare_Phase1_Internship_Project.pdf (in the same folder)
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, ListFlowable, ListItem, HRFlowable
)

OUTPUT_FILE = "GlowNest_Skincare_Phase1_Internship_Project.pdf"

# ---------- STYLES ----------
styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    "TitleStyle", parent=styles["Title"], fontSize=20, spaceAfter=6
)
subtitle_style = ParagraphStyle(
    "SubtitleStyle", parent=styles["Normal"], fontSize=10, textColor=colors.grey, spaceAfter=14
)
h1_style = ParagraphStyle(
    "H1", parent=styles["Heading1"], fontSize=15, spaceBefore=18, spaceAfter=8, textColor=colors.HexColor("#1a1a1a")
)
h2_style = ParagraphStyle(
    "H2", parent=styles["Heading2"], fontSize=12.5, spaceBefore=12, spaceAfter=6, textColor=colors.HexColor("#333333")
)
body_style = ParagraphStyle(
    "Body", parent=styles["Normal"], fontSize=10.3, leading=15, spaceAfter=8
)
bullet_style = ParagraphStyle(
    "Bullet", parent=body_style, leftIndent=14, spaceAfter=4
)
quote_style = ParagraphStyle(
    "Quote", parent=body_style, fontName="Helvetica-Oblique", leftIndent=14, textColor=colors.HexColor("#444444")
)


def bullets(items):
    return ListFlowable(
        [ListItem(Paragraph(i, bullet_style)) for i in items],
        bulletType="bullet", start="•", leftIndent=18
    )


def rule():
    return HRFlowable(width="100%", thickness=0.7, color=colors.HexColor("#bbbbbb"), spaceBefore=8, spaceAfter=14)


# ---------- BUILD DOCUMENT ----------
doc = SimpleDocTemplate(
    OUTPUT_FILE, pagesize=letter,
    topMargin=0.9 * inch, bottomMargin=0.9 * inch,
    leftMargin=0.9 * inch, rightMargin=0.9 * inch
)

story = []

# Title block
story.append(Paragraph("GlowNest Skincare — Phase 1 Digital Marketing Project", title_style))
story.append(Paragraph(
    "<b>Prepared by:</b> SaifUlIslam &nbsp;|&nbsp; <b>Role:</b> Digital Marketing Intern &nbsp;|&nbsp; "
    "<b>Brand:</b> GlowNest Skincare<br/>"
    "<b>Target Audience:</b> Young women (18–25) confused about skincare routines, "
    "looking for affordable, beginner-friendly products",
    subtitle_style
))
story.append(rule())

# 1. Persona
story.append(Paragraph("1. Customer Persona", h1_style))
story.append(Paragraph(
    "<b>Name:</b> Ayesha Malik &nbsp; <b>Age:</b> 21 &nbsp; "
    "<b>Occupation:</b> University student (final year, Business Administration)<br/>"
    "<b>Location:</b> Lives in a mid-sized city, active mostly on Instagram and TikTok<br/>"
    "<b>Income:</b> Limited monthly budget (allowance / part-time job)", body_style
))

story.append(Paragraph("Background", h2_style))
story.append(Paragraph(
    "Ayesha is a university student juggling classes, assignments, and a part-time job. "
    "She scrolls through Instagram and TikTok daily and constantly sees skincare influencers "
    "talking about \u201c10-step routines,\u201d expensive serums, and complicated ingredient lists. "
    "She wants clear, glowing skin but feels overwhelmed every time she tries to start a routine.",
    body_style
))

story.append(Paragraph("Pain Points", h2_style))
story.append(bullets([
    "Doesn't know where to start with skincare",
    "Feels confused by too much conflicting advice online",
    "Worried about spending money on products that won't work for her skin",
    "Has tried random products before with no visible results",
    "Limited budget as a student",
]))

story.append(Paragraph("Goals", h2_style))
story.append(bullets([
    "Wants a simple, easy-to-follow skincare routine",
    "Wants affordable products that actually work",
    "Wants clear skin without spending hours on research",
    "Wants to feel confident without a heavy makeup routine",
]))

story.append(Paragraph("Behavior", h2_style))
story.append(bullets([
    "Searches Google for terms like \u201cskincare routine for beginners\u201d and \u201cbest skincare for oily skin\u201d",
    "Follows skincare and beauty pages on Instagram",
    "Reads product reviews before buying",
    "Trusts brands that explain things in simple language",
]))

story.append(Paragraph("Persona Quote", h2_style))
story.append(Paragraph(
    "\u201cI just want someone to tell me exactly what to use and in what order — "
    "without making it complicated or expensive.\u201d", quote_style
))
story.append(rule())

# 2. Buyer Journey
story.append(Paragraph("2. Buyer Journey", h1_style))

story.append(Paragraph("Stage 1: Awareness", h2_style))
story.append(Paragraph("<b>Customer mindset:</b> \u201cMy skin doesn't look good. I need to do something, "
                        "but I don't know where to start.\u201d", body_style))
story.append(Paragraph("<b>What she's doing:</b>", body_style))
story.append(bullets([
    "Searching Google/YouTube for beginner skincare tips",
    "Scrolling Instagram/TikTok and noticing skincare ads and reels",
]))
story.append(Paragraph("<b>GlowNest's touchpoints:</b>", body_style))
story.append(bullets([
    "SEO blog posts (e.g., \u201cThe 3-Step Skincare Routine for Beginners\u201d)",
    "Instagram Reels showing simple skincare tips",
    "Educational carousel posts explaining skin types",
]))
story.append(Paragraph("<b>Goal at this stage:</b> Introduce GlowNest as a simple, trustworthy source "
                        "of skincare guidance.", body_style))

story.append(Paragraph("Stage 2: Consideration", h2_style))
story.append(Paragraph("<b>Customer mindset:</b> \u201cOkay, GlowNest seems to explain things simply. "
                        "Are their products actually good and affordable?\u201d", body_style))
story.append(Paragraph("<b>What she's doing:</b>", body_style))
story.append(bullets([
    "Visiting GlowNest's Instagram profile or website",
    "Reading product descriptions and reviews",
    "Comparing GlowNest with other affordable skincare brands",
    "Checking comments and testimonials",
]))
story.append(Paragraph("<b>GlowNest's touchpoints:</b>", body_style))
story.append(bullets([
    "Product pages with clear, simple descriptions",
    "Customer testimonials and before/after photos",
    "Comparison content (\u201cWhy GlowNest works for beginners\u201d)",
    "Email or WhatsApp list offering a free skincare guide",
]))
story.append(Paragraph("<b>Goal at this stage:</b> Build trust and show that GlowNest understands "
                        "beginner needs — no confusing jargon, honest pricing.", body_style))

story.append(Paragraph("Stage 3: Decision", h2_style))
story.append(Paragraph("<b>Customer mindset:</b> \u201cThis feels right for me. I'll try the starter set.\u201d",
                        body_style))
story.append(Paragraph("<b>What she's doing:</b>", body_style))
story.append(bullets([
    "Adding a beginner skincare set to cart",
    "Looking for discounts or first-order offers",
    "Checking return/refund policy for peace of mind",
]))
story.append(Paragraph("<b>GlowNest's touchpoints:</b>", body_style))
story.append(bullets([
    "Limited-time discount for first-time buyers",
    "Clear CTA buttons (\u201cStart Your Skincare Journey Today\u201d)",
    "Simple checkout process",
    "Follow-up email/DM after purchase with usage tips",
]))
story.append(Paragraph("<b>Goal at this stage:</b> Remove final hesitation and convert interest "
                        "into a confident purchase.", body_style))
story.append(rule())

# 3. SEO Blog
story.append(Paragraph("3. SEO Blog Post (350 Words)", h1_style))
story.append(Paragraph("The 3-Step Skincare Routine for Beginners", h2_style))
blog_paragraphs = [
    "Starting a skincare routine can feel overwhelming, especially with so many products and "
    "confusing advice online. The good news? You don't need ten steps or expensive serums to "
    "get healthy, glowing skin. A simple 3-step skincare routine is all a beginner really needs.",

    "<b>Step 1: Cleanse</b><br/>Every skincare routine starts with a clean face. Washing your face "
    "twice a day — once in the morning and once at night — removes dirt, oil, and impurities without "
    "stripping your skin. Choose a gentle, sulfate-free cleanser suited to your skin type, whether "
    "that's oily, dry, or combination. Avoid harsh scrubbing; a soft, circular motion is enough to "
    "keep your skin clean and calm.",

    "<b>Step 2: Moisturize</b><br/>Many beginners skip this step, thinking it will make their skin "
    "oily. In reality, moisturizing is essential for every skin type, including oily skin. A good "
    "moisturizer keeps your skin barrier healthy, prevents dryness, and balances oil production. "
    "Look for a lightweight, non-comedogenic formula that absorbs quickly without leaving a greasy feel.",

    "<b>Step 3: Protect</b><br/>Sunscreen is the most important — and most skipped — step in any "
    "skincare routine. Daily sun exposure causes premature aging, dark spots, and long-term skin "
    "damage. Applying a broad-spectrum SPF every morning protects your skin and keeps your other "
    "skincare efforts from going to waste.",

    "<b>Why Simple Works Better</b><br/>Beginners often make the mistake of trying too many products "
    "at once. This can irritate the skin and make it harder to know what's actually working. Sticking "
    "to a basic cleanse-moisturize-protect routine gives your skin time to adjust and lets you build "
    "good habits before adding extras like serums or exfoliants.",

    "<b>Final Thoughts</b><br/>Skincare doesn't have to be complicated or expensive. With just three "
    "simple steps — cleansing, moisturizing, and protecting — you can build a routine that fits your "
    "budget and your lifestyle. At GlowNest Skincare, we design beginner-friendly products so you can "
    "start your skincare journey with confidence, not confusion.",
]
for p in blog_paragraphs:
    story.append(Paragraph(p, body_style))
story.append(rule())

# 4. Headlines
story.append(Paragraph("4. Marketing Headlines", h1_style))
headline_data = [
    ["Type", "Headline"],
    ["Number List", "5 Skincare Mistakes Every Beginner Makes (And How to Avoid Them)"],
    ["Question", "Confused About Skincare? Here's the Simple Routine You've Been Looking For"],
    ["How-To", "How to Build a Skincare Routine in Just 3 Easy Steps"],
    ["Urgency", "Your Skin Is Waiting — Start Your Glow-Up Before the Season Changes"],
    ["Best Overall", "Simple Skincare, Real Results — Designed for Beginners Like You"],
]
table = Table(headline_data, colWidths=[1.3 * inch, 4.7 * inch])
table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2d2d2d")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("FONTSIZE", (0, 0), (-1, -1), 9.5),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f5f5f5")]),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#cccccc")),
    ("TOPPADDING", (0, 0), (-1, -1), 6),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ("LEFTPADDING", (0, 0), (-1, -1), 8),
]))
story.append(table)
story.append(Spacer(1, 14))
story.append(rule())

# 5. PAS
story.append(Paragraph("5. PAS Sales Paragraph (Problem–Agitate–Solve)", h1_style))
story.append(Paragraph(
    "<b>Problem:</b> Struggling to figure out which skincare products actually work for you? "
    "You're not alone. Most beginners feel lost the moment they open a skincare aisle or scroll "
    "through endless \u201c10-step routine\u201d videos online.", body_style
))
story.append(Paragraph(
    "<b>Agitate:</b> The confusion doesn't just waste your money — it wastes your time and "
    "confidence. You end up with a shelf full of half-used products, still unsure why your skin "
    "isn't improving. Meanwhile, everyone else on your feed seems to have it all figured out.", body_style
))
story.append(Paragraph(
    "<b>Solve:</b> GlowNest Skincare takes the guesswork out of skincare. Our beginner-friendly "
    "starter set includes only what you actually need — a gentle cleanser, a lightweight "
    "moisturizer, and a daily SPF — so you can build a routine that's simple, effective, and easy "
    "on your budget.", body_style
))
story.append(Paragraph(
    "<b>CTA:</b> Stop guessing and start glowing. <b>Shop the GlowNest Beginner Starter Set today</b> "
    "and take the first confident step toward healthier skin.", body_style
))
story.append(rule())

story.append(Paragraph(
    "<i>This project was created as part of a Digital Marketing Internship (Phase 1) to demonstrate "
    "skills in customer research, buyer journey mapping, SEO content writing, and persuasive "
    "copywriting.</i>", quote_style
))

doc.build(story)
print(f"PDF created: {OUTPUT_FILE}")
