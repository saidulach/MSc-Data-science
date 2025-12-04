"""
Enhanced script to extract content from PDF files and generate 
topic-organized notes and flashcards
"""
import pdfplumber
import os
import re
from pathlib import Path
from collections import defaultdict

# Define the topic structure for each module
MODULE_TOPICS = {
    'M1': {
        'title': 'Python Basics',
        'topics': ['syntax', 'data types', 'operators', 'loops', 'functions', 'variables', 'control flow', 'input', 'output']
    },
    'M2': {
        'title': 'Object-Oriented Programming (OOP)',
        'topics': ['classes', 'objects', 'inheritance', 'polymorphism', 'encapsulation', 'exceptions', 'file handling', 'methods', 'attributes']
    },
    'M3': {
        'title': 'Advanced Python',
        'topics': ['strings', 'data structures', 'time complexity', 'searching', 'sorting', 'recursion', 'list comprehension', 'lambda', 'map', 'filter']
    },
    'M4': {
        'title': 'NumPy & Pandas',
        'topics': ['numpy', 'arrays', 'pandas', 'dataframe', 'series', 'data manipulation', 'grouping', 'pivot', 'time series', 'indexing']
    },
    'M5': {
        'title': 'Data Visualization',
        'topics': ['matplotlib', 'seaborn', 'scatter plot', 'box plot', 'histogram', 'subplots', 'plotting', 'visualization', 'charts']
    }
}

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

def extract_key_concepts(text):
    """Extract key concepts, definitions, and important points from text"""
    concepts = []
    lines = text.split('\n')
    
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        
        # Skip empty or very short lines
        if len(line) < 15:
            i += 1
            continue
        
        # Pattern 1: Lines with colons (definitions)
        if ':' in line and not line.startswith('http'):
            parts = line.split(':', 1)
            if 5 < len(parts[0]) < 100 and len(parts[1].strip()) > 5:
                concepts.append({
                    'type': 'definition',
                    'term': parts[0].strip(),
                    'definition': parts[1].strip(),
                    'full_text': line
                })
        
        # Pattern 2: Sentences with "is", "are", "means"
        elif any(word in line.lower() for word in [' is ', ' are ', ' means ', ' refers to ', ' defined as ']):
            if 20 < len(line) < 300:
                concepts.append({
                    'type': 'statement',
                    'text': line
                })
        
        # Pattern 3: Examples or code snippets
        elif re.match(r'^[Ee]xample|^[Ss]yntax|^[Cc]ode', line):
            example_text = [line]
            j = i + 1
            while j < len(lines) and j < i + 10:
                if lines[j].strip():
                    example_text.append(lines[j].strip())
                else:
                    break
                j += 1
            concepts.append({
                'type': 'example',
                'text': '\n'.join(example_text)
            })
            i = j
            continue
        
        # Pattern 4: Key points or features
        elif re.match(r'^\d+\.|\-|\*|\•|^[A-Z][a-z]+ features?|^[A-Z][a-z]+ advantages?|^[A-Z][a-z]+ characteristics?', line):
            if 15 < len(line) < 250:
                clean_text = re.sub(r'^\d+\.|\-|\*|\•', '', line).strip()
                concepts.append({
                    'type': 'point',
                    'text': clean_text
                })
        
        i += 1
    
    return concepts

def create_enhanced_notes(content_dict, output_path):
    """Create well-organized notes with topic sections"""
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("# Python Programming - Comprehensive Study Notes\n")
        f.write(f"*Generated on: December 4, 2025*\n\n")
        f.write("---\n\n")
        f.write("## Table of Contents\n\n")
        
        for module_num in sorted(MODULE_TOPICS.keys()):
            module_info = MODULE_TOPICS[module_num]
            f.write(f"{module_num[-1]}. **{module_info['title']}**\n")
        
        f.write("\n---\n\n")
        
        # Process each module
        for pdf_name in sorted(content_dict.keys()):
            module_num = pdf_name.replace('.pdf', '').upper()
            content = content_dict[pdf_name]
            
            if module_num in MODULE_TOPICS:
                module_info = MODULE_TOPICS[module_num]
                
                f.write(f"# {module_num}: {module_info['title']}\n\n")
                f.write(f"## Key Topics\n")
                for topic in module_info['topics']:
                    f.write(f"- {topic.title()}\n")
                f.write("\n")
                
                f.write("## Complete Content\n\n")
                f.write(content)
                f.write("\n\n")
                f.write("---\n\n")
    
    print(f"Enhanced notes saved to: {output_path}")

def create_enhanced_flashcards(content_dict, output_path):
    """Create high-quality, topic-organized flashcards"""
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("# Python Programming - Study Flashcards\n")
        f.write(f"*Generated on: December 4, 2025*\n\n")
        f.write("**Format:** Each flashcard has a Question (Q:) and Answer (A:)\n\n")
        f.write("---\n\n")
        
        total_cards = 0
        
        # Process each module
        for pdf_name in sorted(content_dict.keys()):
            module_num = pdf_name.replace('.pdf', '').upper()
            content = content_dict[pdf_name]
            
            if module_num in MODULE_TOPICS:
                module_info = MODULE_TOPICS[module_num]
                module_cards = 0
                
                f.write(f"# {module_num}: {module_info['title']}\n\n")
                
                # Extract concepts
                concepts = extract_key_concepts(content)
                
                # Create flashcards from concepts
                for concept in concepts:
                    if concept['type'] == 'definition':
                        total_cards += 1
                        module_cards += 1
                        f.write(f"### Flashcard {total_cards}\n")
                        f.write(f"**Q:** What is {concept['term']}?\n\n")
                        f.write(f"**A:** {concept['definition']}\n\n")
                        f.write("---\n\n")
                    
                    elif concept['type'] == 'statement':
                        text = concept['text']
                        # Try to create a question from the statement
                        for keyword in [' is ', ' are ', ' means ', ' refers to ']:
                            if keyword in text.lower():
                                parts = re.split(keyword, text, maxsplit=1, flags=re.IGNORECASE)
                                if len(parts) == 2:
                                    total_cards += 1
                                    module_cards += 1
                                    f.write(f"### Flashcard {total_cards}\n")
                                    subject = parts[0].strip()
                                    answer = parts[1].strip().rstrip('.')
                                    f.write(f"**Q:** What {keyword.strip()} {subject}?\n\n")
                                    f.write(f"**A:** {answer}\n\n")
                                    f.write("---\n\n")
                                    break
                    
                    elif concept['type'] == 'point':
                        if len(concept['text']) > 20:
                            total_cards += 1
                            module_cards += 1
                            f.write(f"### Flashcard {total_cards}\n")
                            f.write(f"**Q:** Explain: {concept['text'][:80]}{'...' if len(concept['text']) > 80 else ''}\n\n")
                            f.write(f"**A:** {concept['text']}\n\n")
                            f.write("---\n\n")
                    
                    elif concept['type'] == 'example':
                        if 'example' in concept['text'].lower():
                            total_cards += 1
                            module_cards += 1
                            f.write(f"### Flashcard {total_cards}\n")
                            lines = concept['text'].split('\n')
                            f.write(f"**Q:** Provide an example related to: {lines[0]}\n\n")
                            f.write(f"**A:**\n```python\n{chr(10).join(lines[1:])}\n```\n\n")
                            f.write("---\n\n")
                
                f.write(f"\n*Total flashcards for {module_num}: {module_cards}*\n\n")
                f.write("=" * 80 + "\n\n")
        
        f.write(f"\n# Summary\n\n")
        f.write(f"**Total Flashcards Generated: {total_cards}**\n\n")
        
        # Add study tips
        f.write("## Study Tips\n\n")
        f.write("1. Review flashcards regularly using spaced repetition\n")
        f.write("2. Focus on modules you find challenging\n")
        f.write("3. Try to answer questions before looking at answers\n")
        f.write("4. Create your own examples for each concept\n")
        f.write("5. Practice coding the concepts you learn\n")
    
    print(f"Enhanced flashcards saved to: {output_path}")
    print(f"Total flashcards created: {total_cards}")
    return total_cards

def main():
    directory = Path(__file__).parent
    
    print("=" * 80)
    print("ENHANCED PDF PROCESSING FOR PYTHON LEARNING")
    print("=" * 80)
    print()
    
    # Get all PDF files
    pdf_files = sorted([f for f in os.listdir(directory) if f.endswith('.pdf')])
    content_dict = {}
    
    print("Step 1: Extracting content from PDFs...")
    print("-" * 80)
    for pdf_file in pdf_files:
        pdf_path = os.path.join(directory, pdf_file)
        print(f"  Processing {pdf_file}...")
        content = extract_text_from_pdf(pdf_path)
        content_dict[pdf_file] = content
        print(f"  ✓ Extracted {len(content)} characters")
    
    print()
    print("Step 2: Creating enhanced notes...")
    print("-" * 80)
    notes_path = directory / "Python_Learning_Notes.md"
    create_enhanced_notes(content_dict, notes_path)
    print(f"  ✓ Notes created successfully")
    
    print()
    print("Step 3: Creating enhanced flashcards...")
    print("-" * 80)
    flashcards_path = directory / "Python_Learning_Flashcards.md"
    total_cards = create_enhanced_flashcards(content_dict, flashcards_path)
    print(f"  ✓ Flashcards created successfully")
    
    print()
    print("=" * 80)
    print("PROCESSING COMPLETE!")
    print("=" * 80)
    print(f"📚 Notes: {notes_path.name}")
    print(f"🎴 Flashcards: {flashcards_path.name} ({total_cards} cards)")
    print()
    print("Module Breakdown:")
    for module, info in MODULE_TOPICS.items():
        print(f"  {module}: {info['title']}")
    print("=" * 80)

if __name__ == "__main__":
    main()
