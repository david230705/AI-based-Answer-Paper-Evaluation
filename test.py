"""
Debug script to see raw OCR output from student PDF
Run this to understand what Tesseract is extracting
"""

from preprocessing.text_extraction import extract_text

# Extract from student PDF (use raw string r"..." or forward slashes)
student_pdf = r"C:\Users\davii\Downloads\student answer latest.pdf"
# OR use forward slashes: "C:/Users/davii/Downloads/student answer latest.pdf"

raw_text = extract_text(student_pdf, handwritten=True)

print("="*80)
print("RAW OCR OUTPUT (First 1000 characters):")
print("="*80)
print(raw_text[:1000])
print("="*80)
print(f"\nTotal length: {len(raw_text)} characters")
print(f"Total words: {len(raw_text.split())}")
print("="*80)

# Check for question markers
import re
q_markers = re.findall(r'\[?[Qq]\s*\d+\]?', raw_text)
print(f"\nFound {len(q_markers)} potential question markers:")
print(q_markers[:20])  # Show first 20

# Check for alternative patterns
alt_patterns = re.findall(r'[Qq]uestion\s*\d+|[Qq]\d+[\.\)]', raw_text)
print(f"\nFound {len(alt_patterns)} alternative question patterns:")
print(alt_patterns[:20])

print("\n" + "="*80)
print("FULL RAW TEXT:")
print("="*80)
print(raw_text)