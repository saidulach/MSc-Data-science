"""
Script to extract content from PDF files and generate notes and flashcards
"""
import pdfplumber
import os
import re
from pathlib import Path

def extract_text_from_pdf(pdf_path):
    """Extract text from a PDF file using pdfplumber"""
    text = ""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        print(f"Error reading {pdf_path}: {e}")
    return text

def process_all_pdfs(directory):
    """Process all PDF files in the directory"""
    pdf_files = sorted([f for f in os.listdir(directory) if f.endswith('.pdf')])
    all_content = {}
    
    for pdf_file in pdf_files:
        pdf_path = os.path.join(directory, pdf_file)
        print(f"Processing {pdf_file}...")
        content = extract_text_from_pdf(pdf_path)
        all_content[pdf_file] = content
    
    return all_content

def create_notes(content_dict, output_path):
    """Create organized notes from PDF content"""
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("# Python Learning Notes\n")
        f.write(f"Generated on: December 4, 2025\n\n")
        f.write("=" * 80 + "\n\n")
        
        for pdf_name, content in content_dict.items():
            module_name = pdf_name.replace('.pdf', '')
            f.write(f"## {module_name.upper()}\n\n")
            f.write(content)
            f.write("\n\n" + "=" * 80 + "\n\n")
    
    print(f"Notes saved to: {output_path}")

def create_flashcards(content_dict, output_path):
    """Create flashcards from PDF content"""
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("# Python Learning Flashcards\n")
        f.write(f"Generated on: December 4, 2025\n\n")
        f.write("Format: Q: Question | A: Answer\n")
        f.write("=" * 80 + "\n\n")
        
        flashcard_count = 0
        
        for pdf_name, content in content_dict.items():
            module_name = pdf_name.replace('.pdf', '')
            f.write(f"## Flashcards from {module_name.upper()}\n\n")
            
            # Extract key concepts (lines with definitions, important terms, etc.)
            lines = content.split('\n')
            
            # Look for patterns that suggest definitions or important concepts
            for i, line in enumerate(lines):
                line = line.strip()
                
                # Skip empty lines or very short lines
                if len(line) < 10:
                    continue
                
                # Look for definition patterns
                if ':' in line and len(line) < 200:
                    parts = line.split(':', 1)
                    if len(parts) == 2 and len(parts[0]) < 100:
                        flashcard_count += 1
                        f.write(f"**Card {flashcard_count}**\n")
                        f.write(f"Q: What is {parts[0].strip()}?\n")
                        f.write(f"A: {parts[1].strip()}\n\n")
                
                # Look for numbered or bulleted points
                elif re.match(r'^\d+\.|\-|\*|\•', line):
                    if len(line) < 200:
                        flashcard_count += 1
                        f.write(f"**Card {flashcard_count}**\n")
                        # Create a question from the statement
                        clean_line = re.sub(r'^\d+\.|\-|\*|\•', '', line).strip()
                        f.write(f"Q: Explain: {clean_line[:100]}...\n" if len(clean_line) > 100 else f"Q: {clean_line}\n")
                        f.write(f"A: {clean_line}\n\n")
                
                # Look for sentences with "is", "are", "means" (definition indicators)
                elif any(word in line.lower() for word in [' is ', ' are ', ' means ', ' refers to ']):
                    if 20 < len(line) < 200 and '.' in line:
                        sentences = line.split('.')
                        for sentence in sentences:
                            sentence = sentence.strip()
                            if any(word in sentence.lower() for word in [' is ', ' are ', ' means ', ' refers to ']) and len(sentence) > 20:
                                flashcard_count += 1
                                f.write(f"**Card {flashcard_count}**\n")
                                # Extract the subject
                                for word in [' is ', ' are ', ' means ', ' refers to ']:
                                    if word in sentence.lower():
                                        parts = sentence.split(word, 1)
                                        if len(parts) == 2:
                                            f.write(f"Q: What {word.strip()}{parts[0].strip()}?\n")
                                            f.write(f"A: {parts[1].strip()}\n\n")
                                            break
                                break
            
            f.write("\n" + "-" * 80 + "\n\n")
        
        f.write(f"\n**Total Flashcards Generated: {flashcard_count}**\n")
    
    print(f"Flashcards saved to: {output_path}")
    print(f"Total flashcards created: {flashcard_count}")

def main():
    # Set the directory containing PDFs
    directory = Path(__file__).parent
    
    print("Starting PDF processing...")
    print("=" * 80)
    
    # Extract content from all PDFs
    content_dict = process_all_pdfs(directory)
    
    print("\n" + "=" * 80)
    print(f"Processed {len(content_dict)} PDF files")
    
    # Create notes
    notes_path = directory / "Python_Learning_Notes.md"
    create_notes(content_dict, notes_path)
    
    # Create flashcards
    flashcards_path = directory / "Python_Learning_Flashcards.md"
    create_flashcards(content_dict, flashcards_path)
    
    print("\n" + "=" * 80)
    print("Processing complete!")
    print(f"Notes file: {notes_path}")
    print(f"Flashcards file: {flashcards_path}")

if __name__ == "__main__":
    main()
