with open("src/pages/index.astro", "r") as f:
    text = f.read()

# Fix duplicate html closing tags
# Find the first </html> and truncate the rest
if "</html>" in text:
    parts = text.split("</html>")
    good_text = parts[0] + "</html>\n"
    with open("src/pages/index.astro", "w") as f:
        f.write(good_text)
