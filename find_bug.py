with open("src/paper.mdx", "r") as f:
    text = f.read()
if "<!--" in text:
    print("WARNING: HTML comments found in MDX!")
if "<TableOfContents" in text:
    print("WARNING: TableOfContents found!")
else:
    print("Clean.")
