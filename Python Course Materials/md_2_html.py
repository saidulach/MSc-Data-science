
import os
import sys
import markdown

def md_to_html(md_content: str, title: str = "Document") -> str:
    """
    Convert Markdown text to a complete HTML document with styling.
    """
    if not isinstance(md_content, str):
        raise TypeError("Markdown content must be a string.")
    
    # Convert markdown to HTML body content
    body_content = markdown.markdown(
        md_content, 
        extensions=['extra', 'codehilite', 'toc', 'fenced_code', 'tables']
    )
    
    # Create complete HTML document with styling
    html_template = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            background-color: #f5f5f5;
            padding: 20px;
        }}
        
        .container {{
            max-width: 900px;
            margin: 0 auto;
            background-color: white;
            padding: 40px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            border-radius: 8px;
        }}
        
        h1, h2, h3, h4, h5, h6 {{
            color: #2c3e50;
            margin-top: 24px;
            margin-bottom: 16px;
            font-weight: 600;
        }}
        
        h1 {{
            font-size: 2.5em;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
            margin-top: 0;
        }}
        
        h2 {{
            font-size: 2em;
            border-bottom: 2px solid #95a5a6;
            padding-bottom: 8px;
        }}
        
        h3 {{
            font-size: 1.5em;
            color: #34495e;
        }}
        
        p {{
            margin-bottom: 16px;
            text-align: justify;
        }}
        
        code {{
            background-color: #f4f4f4;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'Consolas', 'Monaco', 'Courier New', monospace;
            font-size: 0.9em;
            color: #e74c3c;
        }}
        
        pre {{
            background-color: #2d2d2d;
            color: #f8f8f2;
            padding: 16px;
            border-radius: 6px;
            overflow-x: auto;
            margin-bottom: 16px;
            border-left: 4px solid #3498db;
        }}
        
        pre code {{
            background-color: transparent;
            color: inherit;
            padding: 0;
            font-size: 0.95em;
        }}
        
        ul, ol {{
            margin-bottom: 16px;
            padding-left: 30px;
        }}
        
        li {{
            margin-bottom: 8px;
        }}
        
        table {{
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 16px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.1);
        }}
        
        th, td {{
            padding: 12px;
            text-align: left;
            border: 1px solid #ddd;
        }}
        
        th {{
            background-color: #3498db;
            color: white;
            font-weight: 600;
        }}
        
        tr:nth-child(even) {{
            background-color: #f9f9f9;
        }}
        
        tr:hover {{
            background-color: #f0f0f0;
        }}
        
        blockquote {{
            border-left: 4px solid #3498db;
            padding-left: 16px;
            margin: 16px 0;
            color: #555;
            font-style: italic;
            background-color: #f9f9f9;
            padding: 12px 16px;
            border-radius: 4px;
        }}
        
        a {{
            color: #3498db;
            text-decoration: none;
            border-bottom: 1px solid transparent;
            transition: border-bottom 0.3s;
        }}
        
        a:hover {{
            border-bottom: 1px solid #3498db;
        }}
        
        img {{
            max-width: 100%;
            height: auto;
            border-radius: 4px;
            margin: 16px 0;
        }}
        
        hr {{
            border: none;
            border-top: 2px solid #e0e0e0;
            margin: 24px 0;
        }}
        
        .toc {{
            background-color: #f8f9fa;
            padding: 20px;
            border-radius: 6px;
            margin-bottom: 30px;
            border-left: 4px solid #3498db;
        }}
        
        .toc ul {{
            list-style-type: none;
            padding-left: 0;
        }}
        
        .toc li {{
            margin-bottom: 8px;
        }}
        
        @media print {{
            body {{
                background-color: white;
                padding: 0;
            }}
            
            .container {{
                box-shadow: none;
                padding: 20px;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        {body_content}
    </div>
</body>
</html>"""
    
    return html_template

def convert_file(md_file_path: str, html_file_path: str):
    """
    Convert a Markdown file to a styled HTML file.
    """
    if not os.path.isfile(md_file_path):
        raise FileNotFoundError(f"Markdown file not found: {md_file_path}")

    try:
        # Read markdown file
        with open(md_file_path, 'r', encoding='utf-8') as md_file:
            md_content = md_file.read()

        # Extract title from filename
        base_name = os.path.basename(md_file_path)
        title = os.path.splitext(base_name)[0].replace('-', ' ').replace('_', ' ').title()

        # Convert to HTML
        html_content = md_to_html(md_content, title)

        # Ensure output directory exists
        os.makedirs(os.path.dirname(html_file_path), exist_ok=True)

        # Write HTML file
        with open(html_file_path, 'w', encoding='utf-8') as html_file:
            html_file.write(html_content)

        print(f"✅ Conversion successful!")
        print(f"   Input:  {md_file_path}")
        print(f"   Output: {html_file_path}")

    except Exception as e:
        print(f"❌ Error during conversion: {e}")
        raise

if __name__ == "__main__":
    # Command-line usage: python script.py input.md output.html
    if len(sys.argv) != 3:
        print("Usage: python script.py <input.md> <output.html>")
        sys.exit(1)

    input_md = sys.argv[1]
    output_html = sys.argv[2]

    try:
        convert_file(input_md, output_html)
    except Exception as err:
        print(f"❌ {err}")


