from fpdf import FPDF
import os
from django.conf import settings

#For Future Updates (Cover Page, Logo)
#institution = ''
#logo = 'images/logos.svg'

class PDF(FPDF):
    def upload(self, title='', author='', tasks=''):
        self.title = title
        self.author = author 
        self.tasks = tasks

    
    def header(self):
        self.set_font('helvetica', 'B', 14)
        #Title
        #self.cell(50) #blank cell - for padding (Moving title to the centre)
        self.set_draw_color(200,0,0)
        self.set_fill_color(10, 35, 66)
        self.set_text_color(255, 255, 255)
        self.cell(195, 10, self.title , border=0, align='C', fill=1)
        self.ln(20)
        #logo
        #self.image(logo , 10, 8, 14)

    def footer(self):
        self.set_y(-15)
        self.set_font('helvetica', 'I', 10)
        self.set_text_color(10, 35, 66)
        self.cell(0,10, f'Prepared by: {self.author}', align='L')
        self.cell(0, 10, f"Page {self.page_no()} / {{nb}}", align='R')

    def task_content(self, task):
        self.add_page()
        txt = task.read().decode('utf-8')
        #Title
        self.set_font('helvetica', 'B', 14)
        self.set_text_color(10, 35, 66)
        self.cell(0, 10, f'{task.name}', ln=1)
        #Code - Task Content
        txt = '\n' + txt + '\n' # Adding 1 empty line on top and bottom for - padding
        self.set_fill_color(30, 30, 30)
        self.set_text_color(212, 212, 212)
        self.set_font('courier', '', 10)
        self.multi_cell(0, 5, txt, border=1, fill=1)

def generate_ebook(title='', author='', tasks=''):
    output_path = os.path.join(settings.MEDIA_ROOT,'files', "eBook.pdf")

    pdf = PDF('P', 'mm', 'Letter')
    pdf.upload(title, author, tasks)
    pdf.alias_nb_pages() # for calculating total number of pages

    pdf.set_auto_page_break(auto=1, margin=15)
    try:
        for task in tasks:
            pdf.task_content(task)
    except:
        return

    pdf.output('files/eBook.pdf') 
    return output_path 