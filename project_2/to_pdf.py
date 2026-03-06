# pip install fpdf2
from fpdf import FPDF

def text_to_pdf(input_file, output_file):
    # 1. Create a PDF object
    pdf = FPDF()
    pdf.add_page()
    
    # 3. Open and read your text file
    try:
        with open(input_file, "r", encoding="utf-8") as f:
            content = f.read()
        
        # 4. Use multi_cell to wrap the text within page margins
        # w=0 means use the full width of the page
        # h=10 is the height of each line
        pdf.set_font(family='Times', style='B', size=24)
        pdf.cell(w=0, h=20, txt="Easiest way to make your kids or grandkids billionaires", align='C', ln=1)

        # 2. Set the font (Standard Helvetica is safe and clean)
        pdf.set_font("helvetica", size=12)
        pdf.multi_cell(w=0, h=6, text=content, align='L')
        
        # 5. Save the result
        pdf.output(output_file)
        print(f"Successfully converted {input_file} to {output_file}")
        
    except FileNotFoundError:
        print("Error: The text file was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Example Usage:
# Replace 'transcription.txt' with the name of your text file
text_to_pdf("easiest-way-to-make-your-kids-or-grandkids-billionaires.wav.txt", "billonaires.pdf")