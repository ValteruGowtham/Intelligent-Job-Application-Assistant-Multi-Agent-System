"""
Text to PDF Converter Utility
Converts text files to clean, professional PDF documents.
"""
from fpdf import FPDF
import os


class TextToPDF:
    """Utility class to convert text content to PDF"""
    
    def __init__(self, font_size=11, line_height=6):
        """
        Initialize PDF converter
        
        Args:
            font_size: Size of the font (default: 11)
            line_height: Height between lines (default: 6)
        """
        self.font_size = font_size
        self.line_height = line_height
    
    def convert_text_to_pdf(self, text_content, output_path, title="Document"):
        """
        Convert text content to a PDF file
        
        Args:
            text_content: String content to convert
            output_path: Path where PDF should be saved
            title: Title for the PDF document (default: "Document")
        
        Returns:
            str: Path to the created PDF file
        """
        # Create PDF object
        pdf = FPDF()
        pdf.add_page()
        pdf.set_auto_page_break(auto=True, margin=15)
        
        # Set title
        pdf.set_font("Arial", 'B', 16)
        pdf.cell(0, 10, title, ln=True, align='C')
        pdf.ln(5)
        
        # Set body font
        pdf.set_font("Arial", size=self.font_size)
        
        # Process text line by line
        lines = text_content.split('\n')
        for line in lines:
            # Handle empty lines
            if not line.strip():
                pdf.ln(self.line_height / 2)
                continue
            
            # Check if line is a header (all caps or starts with #)
            if line.strip().isupper() or line.strip().startswith('#'):
                pdf.set_font("Arial", 'B', self.font_size + 1)
                # Remove # if present
                clean_line = line.strip().replace('#', '').strip()
                pdf.multi_cell(0, self.line_height, clean_line)
                pdf.set_font("Arial", size=self.font_size)
            # Check if line is a bullet point
            elif line.strip().startswith(('•', '-', '*')):
                # Clean bullet and add proper formatting
                clean_line = '  • ' + line.strip()[1:].strip()
                pdf.multi_cell(0, self.line_height, clean_line)
            else:
                # Regular text
                pdf.multi_cell(0, self.line_height, line)
        
        # Save PDF
        pdf.output(output_path)
        return output_path
    
    def convert_file_to_pdf(self, text_file_path, output_path=None, title=None):
        """
        Convert a text file to PDF
        
        Args:
            text_file_path: Path to the text file
            output_path: Path for output PDF (default: same as text file with .pdf extension)
            title: Title for the PDF (default: filename without extension)
        
        Returns:
            str: Path to the created PDF file
        """
        # Read text file
        with open(text_file_path, 'r', encoding='utf-8') as f:
            text_content = f.read()
        
        # Set default output path if not provided
        if output_path is None:
            output_path = os.path.splitext(text_file_path)[0] + '.pdf'
        
        # Set default title if not provided
        if title is None:
            title = os.path.splitext(os.path.basename(text_file_path))[0].replace('_', ' ').title()
        
        # Convert to PDF
        return self.convert_text_to_pdf(text_content, output_path, title)


def convert_resume_to_pdf(text_file_path, output_path=None):
    """
    Helper function to convert resume text file to PDF
    
    Args:
        text_file_path: Path to the resume text file
        output_path: Path for output PDF (optional)
    
    Returns:
        str: Path to the created PDF file
    """
    converter = TextToPDF(font_size=11, line_height=5.5)
    return converter.convert_file_to_pdf(text_file_path, output_path, title="Resume")
