import os

BASE_URL = "https://micro-qr-tools.kdh8055.workers.dev"

PRESETS = [
    ("wifi-guest-sign-svg", "Wi-Fi Guest Network Sign SVG Generator", "wifi", "rounded", "GUEST WI-FI", "Guest_WiFi_5G", "Welcome123", 120, 160, "Generate scannable Wi-Fi network signs with auto-connect QR codes for guest tables."),
    ("scan-to-pay-qr-sign-svg", "Scan to Pay QR Sign SVG Generator", "pay", "rounded", "SCAN TO PAY", "Coffee House #1", "https://venmo.com/coffeehouse", 120, 160, "Free scan-to-pay QR code plaque SVG generator for Venmo, PayPal, and CashApp."),
    ("table-tent-menu-qr-sign", "Table Tent Menu QR Sign Generator", "table", "arch", "TABLE 07", "SCAN FOR MENU", "https://menu.cafe.com/07", 100, 150, "Laser cut table tent and arch QR menu signs for restaurants and cafes."),
    ("airbnb-wifi-welcome-sign-svg", "Airbnb Wi-Fi Welcome Sign SVG Generator", "wifi", "arch", "WELCOME GUESTS", "Airbnb_WiFi", "EnjoyYourStay!", 130, 180, "Custom Airbnb Wi-Fi welcome sign SVG blueprint generator."),
    ("venmo-qr-code-sign-svg", "Venmo QR Code Sign SVG Maker", "pay", "rounded", "VENMO ACCEPTED", "Tip Jar / Checkout", "https://venmo.com/tips", 100, 140, "Create Venmo scan-to-pay counter sign SVGs with stand slot."),
    ("instagram-follow-qr-sign", "Instagram Follow QR Code Sign SVG", "minimal", "rounded", "FOLLOW US", "@coffee_house", "https://instagram.com/coffee_house", 100, 140, "Generate Instagram social follow QR code plaque SVGs."),
    ("restaurant-qr-order-sign-svg", "Restaurant QR Order Sign SVG Maker", "table", "rounded", "SCAN TO ORDER", "TABLE 12", "https://order.cafe.com/12", 100, 140, "Tabletop scan-to-order QR code sign blueprint for restaurant dining."),
    ("wifi-password-wood-sign-svg", "Wi-Fi Password Wood Sign SVG Pattern", "wifi", "rounded", "OUR WI-FI", "HomeNetwork", "FamilyPass!", 140, 140, "Generate square/rounded wooden Wi-Fi password sign SVG templates."),
    ("acrylic-qr-sign-stand-svg", "Acrylic QR Sign Stand SVG Generator", "pay", "arch", "SCAN TO PAY", "Checkout Stand", "https://pay.merchant.com", 110, 170, "Arch acrylic QR stand SVG file with 3.2mm base slot."),
    ("hotel-guest-wifi-sign-svg", "Hotel Guest Wi-Fi Sign SVG Generator", "wifi", "badge", "HOTEL WI-FI", "Hotel_Guest_Free", "RoomKeyPass", 100, 150, "Hanging badge style hotel guest Wi-Fi sign SVG generator."),
    ("cafe-wifi-sign-svg-free", "Cafe Wi-Fi Table Sign SVG Maker", "wifi", "rounded", "CAFE WI-FI", "Cafe_Free_WiFi", "FreshCoffee", 110, 150, "Free cafe table Wi-Fi plaque SVG maker with network and password."),
    ("minimalist-qr-code-plaque-svg", "Minimalist QR Code Plaque SVG Generator", "minimal", "rounded", "SCAN ME", "Website / Info", "https://example.com", 80, 100, "Clean, compact minimalist QR plaque SVG templates for retail counter."),
    ("wedding-wifi-sign-svg-free", "Wedding Wi-Fi & Photo Share Sign SVG", "wifi", "arch", "SHARE THE LOVE", "Wedding_WiFi", "Love2026", 130, 190, "Create arch wedding Wi-Fi and photo share QR signs."),
    ("tip-jar-qr-code-sign-svg", "Tip Jar QR Code Sign SVG Maker", "pay", "rounded", "TIPS APPRECIATED", "Server Tips", "https://paypal.me/tips", 90, 120, "Countertop tip jar QR plaque SVG generator for laser cutting."),
    ("bar-menu-qr-sign-svg", "Bar Menu QR Code Sign SVG Generator", "table", "rounded", "BAR MENU", "SCAN FOR DRINKS", "https://bar.menu.com", 100, 150, "Nightclub and bar QR menu plaque vector file generator."),
    ("wifi-qr-sign-laser-cut-free", "Wi-Fi QR Sign Laser Cut File SVG", "wifi", "rounded", "SCAN FOR WI-FI", "Office_Guest", "ConnectNow!", 120, 160, "Laser cut wood or acrylic Wi-Fi sign SVG blueprint generator."),
    ("checkout-qr-sign-svg-maker", "Checkout Counter QR Sign SVG Maker", "pay", "rounded", "SCAN HERE", "Payment & Review", "https://pay.store.com", 110, 150, "Retail checkout counter QR sign SVG blueprint with stand."),
    ("office-guest-wifi-sign-svg", "Office Guest Wi-Fi Sign SVG Maker", "wifi", "rounded", "GUEST WI-FI", "HQ_Guest_Net", "HQPass2026", 120, 150, "Corporate office guest Wi-Fi network plaque SVG generator."),
    ("custom-wi-fi-sign-svg-free", "Custom Wi-Fi Sign SVG Template Maker", "wifi", "rounded", "CONNECT WI-FI", "Home_Base", "Password123", 120, 160, "Free custom Wi-Fi sign template SVG creator for laser cut and print."),
    ("cashless-payment-qr-sign-svg", "Cashless Payment QR Sign SVG", "pay", "arch", "CASHLESS PAY", "Scan to Checkout", "https://pay.shop.com", 120, 170, "Generate cashless payment table stand QR plaques in SVG format."),
]

os.makedirs("templates", exist_ok=True)
with open("index.html", "r", encoding="utf-8") as f:
    base_html = f.read()

urls = [f"{BASE_URL}/"]

for slug, title, style, shape, header, f1, f2, w, h, desc in PRESETS:
    page = base_html
    page = page.replace("<title>Free QR Code &amp; Wi-Fi Sign SVG Generator (Laser Cut &amp; Print)</title>", f"<title>Free {title}</title>")
    page = page.replace('content="Generate scannable Wi-Fi guest signs, scan-to-pay QR plaques, and table tent signs in mm or inches. Download laser-ready SVG and PNG files instantly in your browser."', f'content="{desc}"')
    page = page.replace("<h1>QR Code &amp; Wi-Fi Sign SVG Generator</h1>", f"<h1>{title}</h1>")
    page = page.replace(f'<option value="{style}">', f'<option value="{style}" selected>')
    page = page.replace(f'<option value="{shape}">', f'<option value="{shape}" selected>')
    page = page.replace('id="titleText" type="text" value="GUEST WI-FI"', f'id="titleText" type="text" value="{header}"')
    page = page.replace('id="field1" type="text" value="Guest_WiFi_5G"', f'id="field1" type="text" value="{f1}"')
    page = page.replace('id="field2" type="text" value="Welcome123"', f'id="field2" type="text" value="{f2}"')
    page = page.replace('id="width" type="number" step="any" value="120"', f'id="width" type="number" step="any" value="{w}"')
    page = page.replace('id="height" type="number" step="any" value="160"', f'id="height" type="number" step="any" value="{h}"')

    links_html = '<div style="margin-top:24px;font-size:12px;line-height:1.8;color:#9aa3b2;"><strong>More QR &amp; Wi-Fi Signs:</strong> '
    links_html += " · ".join([f'<a href="/templates/{s}.html" style="color:#38bdf8;text-decoration:none;">{t.replace("Free ","").replace(" Generator","")}</a>' for s, t, *_ in PRESETS])
    links_html += '</div>'
    page = page.replace("<!-- Future AdSense / Gumroad slot -->", links_html + "\n    <!-- Future AdSense / Gumroad slot -->")

    with open(f"templates/{slug}.html", "w", encoding="utf-8") as out:
        out.write(page)
    urls.append(f"{BASE_URL}/templates/{slug}.html")

sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in urls:
    sitemap += f"  <url><loc>{u}</loc></url>\n"
sitemap += "</urlset>\n"

with open("sitemap.xml", "w", encoding="utf-8") as f:
    f.write(sitemap)
print(f"Generated {len(PRESETS)} QR Sign SEO pages.")
