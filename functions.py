from database import *  # database connection and cursor
from email.message import EmailMessage  # build the email
from prompt_toolkit import PromptSession  # multiline text input
from prompt_toolkit.key_binding import KeyBindings  # Ctrl+D submit shortcut
from rich.console import Console  # print styled console output
from rich.table import Table as RichTable  # draw data tables
import bcrypt  # hash and check passwords
import questionary  # dropdown and checkbox menus
import sql  # shared database select helpers
import smtplib  # send email over SMTP
import ssl  # secure the SMTP connection
import random  # generate a random staff id, student_id
import os
import csv
from datetime import datetime
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Table, TableStyle,
    Paragraph, KeepTogether, Spacer
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.graphics.barcode import createBarcodeDrawing

current_date = datetime.now().date
console = Console()


#==========================#
#= Ask for input in the chosen data type
#==========================#
def inputs(text, types):
    try:
        if types == "int":
            return int(input(f"Insert {text}:" + " "))
        elif types == "float":
            return float(input(f"Insert {text}:" + " "))
        elif types == "str":
            return input(f"Insert {text}:" + " ")
        elif types == "multiline":

            bindings = KeyBindings()

            #==========================#
            #= Submit multiline input with Ctrl+D
            #==========================#
            @bindings.add("c-d")
            def submit(event):
                event.app.exit(result=event.app.current_buffer.text)

            session = PromptSession()

            return session.prompt(
                f"Insert {text} (Use Ctrl + D to Submmit):\n",
                multiline=True,
                key_bindings=bindings
            )
    except ValueError:
        print("\nYou insert incorrect data!")
    except:
        print("\nSomething Went Wrong!")


#==========================#
#= Show a single-choice dropdown menu
#==========================#
def dropdown(text, options):
    ask = questionary.select(f"Select {text}", choices=options).ask()
    return ask

#==========================#
#= Show a multi-select checkbox menu
#==========================#
def checkbox(text, options):
    ask = questionary.checkbox(f"Select {text}", choices=options).ask()

    return ask

#==========================#
#= Return the invalid choice message
#==========================#
def invalid():
    return "Invalid Choice"

#==========================#
#= Return a message when nothing is found
#==========================#
def not_found(text):
    return f"\nThere is no {text} found!"

#==========================#
#= Trim text and capitalize each word
#==========================#
def text_corrector(text):
    return text.strip().title()

#==========================#
#= Hash a password before it is stored
#==========================#
def hash_password(password):
     hashed_password = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
     hashed_password.decode("utf-8")

     return hashed_password

#==========================#
#= Check a password against the stored hash
#==========================#
def check_password(input_password, db_password):
    return bcrypt.checkpw(
        input_password.encode("utf-8"),
        db_password.encode("utf-8")
    )


#==========================#
#= Print rows in a formatted table
#==========================#
def table_view(title, datas, headers):
    table = RichTable(
        title=title,
        header_style="bold white on red",
        show_lines=True,
        caption=f"Total: {len(datas)} {title}.",
        padding=(0, 2),
        expand=False
    )

    for header in headers:
        table.add_column(header, justify="center", no_wrap=True)

    for data in datas:
        table.add_row(*map(str, data))

    console.print(table)


#==========================#
#= Select a branch, class, and section
#==========================#
def filters():
    branchs = sql.select_all("branch")                                                                          
    branch = {}      

    if branchs:                                                                                                 
        for bra in branchs:                                                                                     
            branch[bra["branch_name"]] = bra["id"]

        branch_name = dropdown("Branch", branch)                                                             
        branch_id = branch[branch_name]                                                                         
        classs = sql.select_by_branch(table="class", branch_id=branch_id)                                                                    
        class_id = {}

        if classs:
            if type(classs) == type([]):                                                                                              
                for cla in classs:                                                                                  
                    class_id[cla["class_name"]] = cla["id"]
            else:
                class_id[classs["class_name"]] = classs["id"]
                
            class_name = dropdown("Class", class_id)                                                         
            class_id = class_id[class_name]                                                                     
            sections = sql.select_section(class_id)  

            if sections:                                                                                        
                section_name = dropdown("Section", sections)                                                 
                section_id = sections[section_name]                                                                             
                return branch_id, class_id, section_id
            else:                                                                                               
                print(not_found("Section In This Class!"))                                                   
        else:                                                                                                   
            print(not_found("Class"))                                                                        
    else:                                                                                                       
        print(not_found("Branch"))


#==========================#
#= Let the user choose a branch
#==========================#
def branch_select():
    branchs = sql.select_all("branch")                                                                          
    branch = {}      

    if branchs:                                                                                                 
        for bra in branchs:                                                                                     
            branch[bra["branch_name"]] = bra["id"]

        branch_name = dropdown("Branch", branch)                                                             
        branch_id = branch[branch_name]
        return branch_id, branch_name                                                 
    else:                                                                                                       
        print(not_found("Branch"))


#==========================#
#= Let the user choose a role
#==========================#
def role_select():
    roles = sql.select_all("role")                                                                          
    role = {}      

    if roles:                                                                                                 
        for ro in roles:
            if ro["prifix"] != "superadmin" and ro["prifix"] != "student":                                                                                     
                role[ro["role_name"]] = ro["id"]
        if role:
            role_name = dropdown("Role", role)                                                             
            role_id = role[role_name]
            return role_id, role_name 
        else:
            print(not_found("Role"))                                                
    else:                                                                                                       
        print(not_found("Role"))


#==========================#
#= Select a branch and its academic year
#==========================#
def get_academic_year():                                                                  
    branch = branch_select()                                                           
                                                                                          
    if branch:                                                                            
        branch_id, branch_name = branch                                                   
        academic_years = sql.select_by_branch(table="academic_year", branch_id=branch_id) 
        academic_year = {}                                                                
        academic_status = {}

        if academic_years:
            if type(academic_years) == type([]):                                                           
                for year in academic_years:                                                       
                    academic_year[year["academic_year"]] = year["id"]                             
                    academic_status[year["id"]] = year["status"]
            else:
                academic_year[academic_years["academic_year"]] = academic_years["id"]
                academic_status[academic_years["id"]] = academic_years["status"]


            academic_year_name = dropdown("Acdemic Year", academic_year)                   
            academic_year_id = academic_year[academic_year_name] 

            return branch_id, academic_year_id, academic_year_name
        else:
            print(not_found("Academic Year In This Branch!"))                           
    else:                                                                                 
        print(not_found("Branch"))


#==========================#                                                                  
#= its academic year                                                      
#==========================#                                                                  
def get_academic_year_by_branch(branch_id): 
        cursor.execute("SELECT * FROM `academic_year` WHERE `branch_id` = %s and `status` = %s", (branch_id, "default"))                                                     
        academic_years = cursor.fetchone()   
        academic_year = {}                                                                 
                                                                                              
                                                                                              
        if academic_years:                                                       
            academic_year[academic_years["academic_year"]] = academic_years["id"]                                 
                                                                                              
                                                                                              
            academic_year_name = dropdown("Acdemic Year", academic_year)                      
            academic_year_id = academic_year[academic_year_name]                              
                                                                                              
                                                                                              
            return academic_year_id, academic_year_name                            
        else:                                                                                 
            print(not_found("Academic Year In This Branch!"))                                                                                         


#==========================#
#= Send an email with the branch SMTP settings
#==========================#
def send_emails(branch_id, receiver_email, subject, body):

    try:
        cursor.execute("""
            SELECT `email`, `smtp_host`, `smtp_user`, `smtp_pass`,
                   `smtp_port`, `smtp_auth`
            FROM `email_settings`
            WHERE `branch_id` = %s
        """, (branch_id,))

        settings = cursor.fetchone()

        if not settings:
            return None

        sender_email = settings["email"]
        smtp_host = settings["smtp_host"]
        smtp_user = settings["smtp_user"]
        smtp_pass = settings["smtp_pass"]
        smtp_port = int(settings["smtp_port"])
        smtp_auth = settings["smtp_auth"]

        msg = EmailMessage()
        msg["From"] = sender_email
        msg["To"] = receiver_email
        msg["Subject"] = subject
        msg.set_content(body)

        context = ssl.create_default_context()

        with smtplib.SMTP_SSL(
            smtp_host,
            smtp_port,
            context=context,
            timeout=30
        ) as server:

            if smtp_auth == "enable":
                server.login(smtp_user, smtp_pass)

            server.send_message(msg)

        return True

    except (smtplib.SMTPException, OSError, ValueError) as e:
        print(f"Email Error: {e}")
        return False


#==========================#
#= Email a new staff member their login details
#==========================#
def email_register_staff(branch_id, branch_name, receiver_email, receiver_name,
                   receiver_role, username, password):
    subject = "Registration Info"
    body = f"Hi {receiver_name} \n\nwelcome to {branch_name}! \n\n\nYour staff registration has been completed successfully. \n\nRegistration Details: \n\nBranch Name:     {branch_name}, \n\nFull Name:     {receiver_name}, \n\nRole:     {receiver_role}, \n\nUsername:     {username}, \n\nPassword:     {password}. \n\nThank you, \n\nEduaddis School Management System."

    send_emails(branch_id=branch_id, receiver_email=receiver_email, 
                subject=subject, body=body)

    print("\nEmail Sent Successfully!")

#==========================#
#= Email a new student their login details
#==========================#
def email_register_student(branch_id, branch_name, receiver_email, receiver_name,
                           student_id, username, password):
    subject = "Student Registration Info"
    body = f"Hi {receiver_name} \n\nwelcome to {branch_name}! \n\n\nYour student registration has been completed successfully. \n\nRegistration Details: \n\nBranch Name:     {branch_name}, \n\nStudent ID:     {student_id}, \n\nFull Name:     {receiver_name}, \n\nUsername:     {username}, \n\nPassword:     {password}. \n\nThank you, \n\nEduaddis School Management System."

    send_emails(branch_id=branch_id, receiver_email=receiver_email,
                subject=subject, body=body)

    print("\nEmail Sent Successfully!")


#==========================#
#= Create a unique staff ID for a branch
#==========================#
def generate_staff_id(branch_id, prifix, len_digit, start_digit_from=1):
    staffs = sql.select_by_branch(table="staff", branch_id=branch_id)
    staff = []


    if type(staffs) == type([]):
        for sta in staffs:
            staff.append(sta["staff_id"])
    else:
        staff.append(staffs["staff_id"])

    start_digit_from = str(start_digit_from)

    while True:  
        up_to = "9"

        for x in range(1, len_digit):
            start_digit_from += "0"
            up_to += "9"

        start_digit_from = int(start_digit_from)
        up_to = int(up_to)
        id = random.randint(start_digit_from, up_to)
        id = str(id)
        prifix += id

        if prifix not in staff:
            break
    return prifix


#==========================#
#= Create a unique staff ID for a branch
#==========================#
def generate_student_id(branch_id, prifix, len_digit, start_digit_from=1):
    students = sql.select_by_branch(table="student", branch_id=branch_id)
    student = []


    if type(students) == type([]):
        for stu in students:
            student.append(stu["student_id"])
    else:
        student.append(students["student_id"])

    start_digit_from = str(start_digit_from)

    while True:  
        up_to = "9"

        for x in range(1, len_digit):
            start_digit_from += "0"
            up_to += "9"

        start_digit_from = int(start_digit_from)
        up_to = int(up_to)
        id = random.randint(start_digit_from, up_to)
        id = str(id)
        prifix = prifix.upper()
        prifix += id

        if prifix not in student:
            break
    return prifix
            

#==========================#
#= Generate Student ID PDF
#==========================#
def generate_id(persons, role):

    today = datetime.now().strftime("%Y-%m-%d")

    folder = os.path.join("Generated ID", today)
    os.makedirs(folder, exist_ok=True)

    #==========================#
    #= Avoid Overwriting Existing PDF
    #==========================#
    base_name = f"{role}_IDs"
    pdf_path = os.path.join(folder, f"{base_name}.pdf")

    counter = 2
    while os.path.exists(pdf_path):
        pdf_path = os.path.join(folder, f"{base_name}_{counter}.pdf")
        counter += 1

    pdf = SimpleDocTemplate(
        pdf_path,
        pagesize=A4,
        rightMargin=12 * mm,
        leftMargin=12 * mm,
        topMargin=12 * mm,
        bottomMargin=12 * mm
    )

    #==========================#
    #= Palette
    #==========================#
    navy   = colors.HexColor("#0F172A")
    blue   = colors.HexColor("#2563EB")
    sky    = colors.HexColor("#BFDBFE")
    light  = colors.HexColor("#F8FAFC")
    grey   = colors.HexColor("#64748B")
    border = colors.HexColor("#CBD5E1")

    styles = getSampleStyleSheet()

    #==========================#
    #= Styles
    #==========================#
    title_style = ParagraphStyle(
        "TitleStyle", parent=styles["Title"],
        fontSize=19, leading=23, textColor=navy,
        alignment=1, spaceAfter=3 * mm
    )

    subtitle_style = ParagraphStyle(
        "SubtitleStyle", parent=styles["Normal"],
        fontSize=9, textColor=grey, alignment=1
    )

    card_header_style = ParagraphStyle(
        "CardHeader", parent=styles["Normal"],
        fontSize=9, leading=11, textColor=colors.white
    )

    card_header_right = ParagraphStyle(
        "CardHeaderRight", parent=styles["Normal"],
        fontSize=8, leading=11, textColor=sky, alignment=2
    )

    name_style = ParagraphStyle(
        "NameStyle", parent=styles["Normal"],
        fontSize=15, leading=18, textColor=navy,
        fontName="Helvetica-Bold"
    )

    detail_style = ParagraphStyle(
        "DetailStyle", parent=styles["Normal"],
        fontSize=9.5, leading=13, textColor=navy
    )

    badge_style = ParagraphStyle(
        "BadgeStyle", parent=styles["Normal"],
        fontSize=16, leading=18, textColor=colors.white,
        alignment=1, fontName="Helvetica-Bold"
    )

    elements = []

    #==========================#
    #= PDF Header
    #==========================#
    elements.append(Paragraph(
        f"{role.upper()} IDENTIFICATION",
        title_style
    ))

    elements.append(Paragraph(
        f"Generated on {today} &nbsp;|&nbsp; Total {len(persons)} {role}(s)",
        subtitle_style
    ))

    elements.append(Spacer(1, 9 * mm))

    #==========================#
    #= Generate ID Cards
    #==========================#
    for person in persons:

        sid  = str(person["student_id"])
        name = str(person["full_name"])
        cls  = str(person["Class"])
        sec  = str(person["Section"])

        initials = "".join(w[0] for w in name.split()[:2]).upper() or "?"

        #------------------------------------------------
        # Card header bar
        #------------------------------------------------
        header = Table(
            [[
                Paragraph(
                    f"<b>{role.upper()}</b> &nbsp;•&nbsp; BARCODE ID CARD",
                    card_header_style
                ),
                Paragraph(f"ID: {sid}", card_header_right)
            ]],
            colWidths=[110 * mm, 65 * mm]
        )

        header.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), navy),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (0, 0), 7 * mm),
            ("RIGHTPADDING", (1, 0), (1, 0), 7 * mm),
            ("TOPPADDING", (0, 0), (-1, -1), 3.5 * mm),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5 * mm),
            ("LINEBELOW", (0, 0), (-1, -1), 1.2, blue),
        ]))

        #------------------------------------------------
        # Initials badge
        #------------------------------------------------
        badge = Table(
            [[Paragraph(initials, badge_style)]],
            colWidths=[20 * mm],
            rowHeights=[20 * mm]
        )

        badge.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), blue),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (-1, -1), 0),
            ("RIGHTPADDING", (0, 0), (-1, -1), 0),
            ("TOPPADDING", (0, 0), (-1, -1), 0),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
        ]))

        #------------------------------------------------
        # Person information block
        #------------------------------------------------
        info = [
            Paragraph(name, name_style),
            Spacer(1, 1.5 * mm),
            Paragraph(
                f"<font size='7' color='#64748B'>STUDENT ID</font>"
                f"&nbsp;&nbsp;<b>{sid}</b>",
                detail_style
            ),
            Spacer(1, 1 * mm),
            Paragraph(
                f"<font size='7' color='#64748B'>CLASS</font> <b>{cls}</b>"
                f"&nbsp;&nbsp;&nbsp;&nbsp;"
                f"<font size='7' color='#64748B'>SECTION</font> <b>{sec}</b>",
                detail_style
            ),
        ]

        body = Table(
            [[badge, info]],
            colWidths=[31 * mm, 144 * mm]
        )

        body.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), colors.white),
            ("VALIGN", (0, 0), (0, 0), "MIDDLE"),
            ("VALIGN", (1, 0), (1, 0), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (0, 0), 7 * mm),
            ("RIGHTPADDING", (0, 0), (0, 0), 4 * mm),
            ("LEFTPADDING", (1, 0), (1, 0), 4 * mm),
            ("RIGHTPADDING", (1, 0), (1, 0), 7 * mm),
            ("TOPPADDING", (0, 0), (-1, -1), 5 * mm),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5 * mm),
        ]))

        #------------------------------------------------
        # Barcode (dynamic width + generous quiet zone)
        #------------------------------------------------
        target_pt = 92 * mm                      # desired barcode width
        modules = 11 * len(sid) + 55             # Code128 approx (incl. quiet zones)
        bar_w = max(0.35, min(1.6, target_pt / modules))

        barcode = createBarcodeDrawing(
            "Code128",
            value=sid,
            barHeight=20 * mm,
            barWidth=bar_w,
            quiet=True,
            humanReadable=True,
            fontSize=8,
            textColor=colors.black,
            barColor=colors.black,
        )

        barcode_area = Table(
            [[barcode]],
            colWidths=[175 * mm],
            rowHeights=[34 * mm]
        )

        barcode_area.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), light),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (-1, -1), 7 * mm),
            ("RIGHTPADDING", (0, 0), (-1, -1), 7 * mm),
            ("TOPPADDING", (0, 0), (-1, -1), 4 * mm),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4 * mm),
            ("LINEABOVE", (0, 0), (-1, 0), 0.6, border),
        ]))

        #------------------------------------------------
        # Assemble full card
        #------------------------------------------------
        card = Table(
            [[header], [body], [barcode_area]],
            colWidths=[175 * mm]
        )

        card.setStyle(TableStyle([
            ("BOX", (0, 0), (-1, -1), 1, border),
            ("LEFTPADDING", (0, 0), (-1, -1), 0),
            ("RIGHTPADDING", (0, 0), (-1, -1), 0),
            ("TOPPADDING", (0, 0), (-1, -1), 0),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
        ]))

        elements.append(KeepTogether([
            card,
            Spacer(1, 8 * mm)
        ]))

    #==========================#
    #= Build PDF
    #==========================#
    pdf.build(elements)

    print(f"{role} ID PDF generated successfully!")
    print(f"Location: {pdf_path}")



#===============================#
# generate pdf
#===============================#
def generate_pdf(title, headers, datas):
    today = datetime.now().strftime("%Y-%m-%d")

    folder = os.path.join("Generated Reports", "PDF", today)
    os.makedirs(folder, exist_ok=True)

    No = 1

    while True:
        file_name = f"{title.replace(' ', '_')}{No}.pdf"
        pdf_path = os.path.join(folder, file_name)

        if not os.path.exists(pdf_path):
            break

        No += 1

    pdf = SimpleDocTemplate(
        pdf_path,
        pagesize=landscape(A4),
        rightMargin=12*mm,
        leftMargin=12*mm,
        topMargin=15*mm,
        bottomMargin=15*mm
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        fontSize=19,
        textColor=colors.HexColor("#172554"),
        alignment=1
    )

    subtitle_style = ParagraphStyle(
        "ReportSubtitle",
        parent=styles["Normal"],
        fontSize=9,
        textColor=colors.grey,
        alignment=1
    )

    elements = [
        Paragraph(title.upper(), title_style),
        Paragraph(
            f"Generated Date: {today} | Total Records: {len(datas)}",
            subtitle_style
        ),
        Spacer(1, 10*mm)
    ]

    table_data = [headers] + datas

    table = Table(table_data, repeatRows=1, hAlign="LEFT")

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#172554")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, colors.HexColor("#F1F5F9")]),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))

    elements.append(table)

    def add_page_number(canvas, document):
        canvas.saveState()
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(colors.grey)
        canvas.drawString(
            12*mm, 8*mm,
            f"{title} | Generated: {today}"
        )
        canvas.drawRightString(
            landscape(A4)[0] - 12*mm,
            8*mm,
            f"Page {document.page}"
        )
        canvas.restoreState()

    pdf.build(
        elements,
        onFirstPage=add_page_number,
        onLaterPages=add_page_number
    )

    print("PDF report generated successfully!")
    print(f"Location: {pdf_path}")


#===============================#
#generate csv
#===============================#
def generate_csv(title, headers, datas):
    today = datetime.now().strftime("%Y-%m-%d")

    folder = os.path.join("Generated Reports", "CSV", today)
    os.makedirs(folder, exist_ok=True)

    No = 1

    while True:
        file_name = f"{title.replace(' ', '_')}{No}.csv"
        csv_path = os.path.join(folder, file_name)

        if not os.path.exists(csv_path):
            break

        No += 1

    try:
        with open(csv_path, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)

            writer.writerow(headers)
            writer.writerows(datas)

        print("CSV report generated successfully!")
        print(f"Location: {csv_path}")

    except Exception as e:
        print(f"Error generating CSV report: {e}")