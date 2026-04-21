from docling.document_converter import DocumentConverter

# Initialize converter
converter = DocumentConverter()

# Convert PDF
result = converter.convert("NVIDIA.pdf")

# Export as Markdown
markdown = result.document.export_to_markdown()

# Save to file
with open("NVIDIA.md", "w", encoding="utf-8") as f:
    f.write(markdown)

print("✅ Converted PDF to Markdown successfully!")